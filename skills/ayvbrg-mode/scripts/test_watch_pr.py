from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("watch-pr.py")
SPEC = importlib.util.spec_from_file_location("watch_pr", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
watch_pr = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = watch_pr
SPEC.loader.exec_module(watch_pr)


def context(number: int = 1):
    return {
        "owner": "acme",
        "repo": "app",
        "number": number,
        "url": f"https://github.com/acme/app/pull/{number}",
    }


def row(
    *,
    number: int = 1,
    mergeable: str = "MERGEABLE",
    threads=None,
    failed=None,
    pending=None,
    draft=False,
    review="APPROVED",
):
    return {
        "kind": "open",
        "context": context(number),
        "facts": {
            "mergeable": mergeable,
            "mergeStateStatus": "CLEAN",
            "isDraft": draft,
            "reviewDecision": review,
        },
        "threads": threads or [],
        "failed": failed or [],
        "pending": pending or [],
    }


class WatchPrTests(unittest.TestCase):
    def test_parses_pr_url(self):
        result = watch_pr.parse_pr_url("https://github.com/acme/app/pull/42")
        self.assertEqual(
            (result.owner, result.repo, result.number), ("acme", "app", 42)
        )

    def test_conflict_wins_over_other_stack_blockers(self):
        state, detail = watch_pr.classify(
            [
                row(number=1, pending=[{"name": "build"}]),
                row(number=2, mergeable="CONFLICTING"),
            ],
            False,
        )
        self.assertEqual(state, "BLOCKER")
        self.assertEqual(detail["kind"], "merge-conflicts")
        self.assertEqual(detail["pr"]["number"], 2)

    def test_unresolved_thread_blocks_ready(self):
        state, detail = watch_pr.classify([row(threads=[{"id": "thread"}])], False)
        self.assertEqual(state, "BLOCKER")
        self.assertEqual(detail["kind"], "review-threads")

    def test_pending_check_waits(self):
        state, detail = watch_pr.classify([row(pending=[{"name": "build"}])], False)
        self.assertEqual(state, "WAITING")
        self.assertEqual(detail["frontier"]["number"], 1)

    def test_clean_pr_is_ready(self):
        self.assertEqual(watch_pr.classify([row()], False), ("READY", None))

    def test_draft_requires_explicit_allow(self):
        self.assertEqual(watch_pr.classify([row(draft=True)], False)[0], "BLOCKER")
        self.assertEqual(watch_pr.classify([row(draft=True)], True), ("READY", None))

    def test_check_state_maps_failed_pending_and_passed(self):
        self.assertEqual(
            watch_pr.check_state({"name": "a", "conclusion": "FAILURE"})["kind"],
            "failed",
        )
        self.assertEqual(
            watch_pr.check_state({"name": "b", "status": "IN_PROGRESS"})["kind"],
            "pending",
        )
        self.assertEqual(
            watch_pr.check_state({"name": "c", "conclusion": "SUCCESS"})["kind"],
            "passed",
        )

    def test_status_only_reads_a_real_cli_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            fake_gh = pathlib.Path(directory) / "gh"
            fake_gh.write_text(
                """#!/bin/sh
case "$*" in
  *ReviewThreads*) printf '%s\\n' '{"data":{"repository":{"pullRequest":{"reviewThreads":{"nodes":[]}}}}}' ;;
  *PrCheckRollup*) printf '%s\\n' '{"data":{"repository":{"pullRequest":{"commits":{"nodes":[{"commit":{"statusCheckRollup":{"contexts":{"pageInfo":{"hasNextPage":false,"endCursor":null},"nodes":[{"__typename":"CheckRun","name":"build","status":"COMPLETED","conclusion":"SUCCESS","detailsUrl":"https://example.test/build"}]}}}}]}}}}}' ;;
  *pr\\ view*) printf '%s\\n' '{"mergeable":"MERGEABLE","mergeStateStatus":"CLEAN","reviewDecision":"APPROVED","headRefOid":"abc","headRefName":"feature","baseRefName":"main","state":"OPEN","mergedAt":null,"isDraft":false}' ;;
  *) exit 2 ;;
esac
"""
            )
            fake_gh.chmod(0o755)
            env = dict(os.environ)
            env["PATH"] = f"{directory}:{env['PATH']}"
            result = subprocess.run(
                [
                    "uv",
                    "run",
                    "--no-project",
                    str(SCRIPT),
                    "https://github.com/acme/app/pull/42",
                    "--status-only",
                ],
                env=env,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
            value = json.loads(result.stdout)
            self.assertEqual(value["kind"], "STATUS")
            self.assertEqual(value["rows"][0]["checks"][0]["kind"], "passed")

    def test_frozen_stack_list_does_not_require_a_current_pr(self):
        args = watch_pr.parser().parse_args(
            ["--queued-stack", "--stack-prs", "10,11", "--status-only"]
        )
        original = watch_pr.run_json

        def fake_run_json(command, cwd=None):
            self.assertEqual(command[:3], ["gh", "repo", "view"])
            return {"nameWithOwner": "acme/app"}

        watch_pr.run_json = fake_run_json
        try:
            result = watch_pr.resolve_context(args)
        finally:
            watch_pr.run_json = original

        self.assertEqual(result, watch_pr.Context("acme", "app", 10))


if __name__ == "__main__":
    unittest.main()
