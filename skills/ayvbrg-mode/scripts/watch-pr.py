#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# ///

from __future__ import annotations

import argparse
import json
import re
import subprocess
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from urllib.parse import urlparse

REVIEW_THREADS_QUERY = """
query ReviewThreads($owner: String!, $repo: String!, $pr: Int!) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $pr) {
      reviewThreads(first: 100) {
        nodes {
          id
          isResolved
          comments(first: 10) {
            nodes {
              body
              createdAt
              path
              line
              author { login }
            }
          }
        }
      }
    }
  }
}
"""

CHECK_ROLLUP_QUERY = """
query PrCheckRollup($owner: String!, $repo: String!, $pr: Int!, $after: String) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $pr) {
      commits(last: 1) {
        nodes {
          commit {
            statusCheckRollup {
              contexts(first: 100, after: $after) {
                pageInfo { hasNextPage endCursor }
                nodes {
                  __typename
                  ... on CheckRun { name status conclusion detailsUrl }
                  ... on StatusContext { context state targetUrl }
                }
              }
            }
          }
        }
      }
    }
  }
}
"""

FAILED_CONCLUSIONS = {
    "ACTION_REQUIRED",
    "CANCELLED",
    "FAILURE",
    "STALE",
    "STARTUP_FAILURE",
    "TIMED_OUT",
}
PENDING_STATES = {
    "EXPECTED",
    "IN_PROGRESS",
    "PENDING",
    "QUEUED",
    "REQUESTED",
    "WAITING",
}
AUTOMATION_TOKENS = (
    "bugbot",
    "security review",
    "pr review automation",
    "review automation",
)


class QueryError(RuntimeError):
    pass


@dataclass(frozen=True)
class Context:
    owner: str
    repo: str
    number: int

    @property
    def url(self) -> str:
        return f"https://github.com/{self.owner}/{self.repo}/pull/{self.number}"


def now_iso() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def run_json(args: list[str], cwd: str | None = None) -> Any:
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)
    if result.returncode != 0:
        detail = (
            result.stderr.strip()
            or result.stdout.strip()
            or f"exit {result.returncode}"
        )
        raise QueryError(f"{' '.join(args[:3])} failed: {detail}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise QueryError(f"{' '.join(args[:3])} returned invalid JSON") from error


def parse_pr_url(value: str) -> Context:
    parsed = urlparse(value)
    parts = [part for part in parsed.path.split("/") if part]
    if parsed.netloc != "github.com" or len(parts) < 4 or parts[2] != "pull":
        raise argparse.ArgumentTypeError("PR must be a GitHub pull request URL")
    try:
        number = int(parts[3])
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "PR URL has an invalid pull request number"
        ) from error
    if number < 1:
        raise argparse.ArgumentTypeError("PR number must be positive")
    return Context(parts[0], parts[1], number)


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def non_negative_float(value: str) -> float:
    number = float(value)
    if number < 0:
        raise argparse.ArgumentTypeError("value must not be negative")
    return number


def positive_float(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def pr_list(value: str) -> list[int]:
    try:
        numbers = [int(item) for item in value.split(",")]
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "PR list must contain comma-separated numbers"
        ) from error
    if (
        not numbers
        or any(number < 1 for number in numbers)
        or len(set(numbers)) != len(numbers)
    ):
        raise argparse.ArgumentTypeError("PR list must contain unique positive numbers")
    return numbers


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="watch-pr",
        description="Check or watch one GitHub pull request or an ordered stack.",
    )
    result.add_argument("pr_url", nargs="?", type=parse_pr_url)
    result.add_argument("--owner")
    result.add_argument("--repo")
    result.add_argument("--pr", type=positive_int)
    modes = result.add_mutually_exclusive_group()
    modes.add_argument("--stack", action="store_true")
    modes.add_argument("--queued-stack", action="store_true")
    result.add_argument("--stack-prs", type=pr_list)
    result.add_argument("--interval", type=positive_float, default=60.0)
    result.add_argument("--sweep-interval", type=positive_float, default=300.0)
    result.add_argument("--timeout", type=non_negative_float, default=0.0)
    result.add_argument("--max-query-errors", type=positive_int, default=5)
    result.add_argument("--status-only", action="store_true")
    result.add_argument("--allow-draft", action="store_true")
    result.add_argument("--pretty", action="store_true")
    return result


def resolve_context(args: argparse.Namespace) -> Context:
    if args.pr_url is not None:
        if any(value is not None for value in (args.owner, args.repo, args.pr)):
            raise QueryError("use a PR URL or --owner/--repo/--pr, not both")
        return args.pr_url
    owner = args.owner
    repo = args.repo
    if owner is None or repo is None:
        data = run_json(["gh", "repo", "view", "--json", "nameWithOwner"])
        parts = str(data.get("nameWithOwner", "")).split("/", 1)
        if len(parts) != 2:
            raise QueryError("could not resolve the current GitHub repository")
        owner = owner or parts[0]
        repo = repo or parts[1]
    number = args.pr
    if number is None and args.stack_prs:
        number = args.stack_prs[0]
    elif number is None:
        data = run_json(
            ["gh", "pr", "view", "--repo", f"{owner}/{repo}", "--json", "number"]
        )
        number = int(data.get("number", 0))
    if number < 1:
        raise QueryError("could not resolve a pull request")
    return Context(owner, repo, number)


def discover_stack(seed: Context) -> list[Context]:
    rows = run_json(
        [
            "gh",
            "pr",
            "list",
            "--repo",
            f"{seed.owner}/{seed.repo}",
            "--state",
            "open",
            "--limit",
            "200",
            "--json",
            "number,headRefName,baseRefName",
        ]
    )
    by_number = {int(row["number"]): row for row in rows}
    if seed.number not in by_number:
        return [seed]
    chain = [by_number[seed.number]]
    seen = {seed.number}
    while True:
        base = chain[0].get("baseRefName")
        parents = [
            row
            for row in rows
            if row.get("headRefName") == base and int(row["number"]) not in seen
        ]
        if not parents:
            break
        if len(parents) != 1:
            raise QueryError("stack discovery found more than one parent")
        chain.insert(0, parents[0])
        seen.add(int(parents[0]["number"]))
    while True:
        head = chain[-1].get("headRefName")
        children = [
            row
            for row in rows
            if row.get("baseRefName") == head and int(row["number"]) not in seen
        ]
        if not children:
            break
        if len(children) != 1:
            raise QueryError("stack discovery found more than one child")
        chain.append(children[0])
        seen.add(int(children[0]["number"]))
    return [Context(seed.owner, seed.repo, int(row["number"])) for row in chain]


def is_bugbot(comment: dict[str, Any] | None) -> bool:
    if comment is None:
        return False
    author = str((comment.get("author") or {}).get("login") or "").lower()
    body = str(comment.get("body") or "").lower()
    return "bugbot" in author or (
        author == "cursor"
        and any(
            token in body
            for token in (
                "bugbot",
                "cursor_automation_id",
                "agentic security review",
                "description start",
                "severity",
            )
        )
    )


def bugbot_pass_key(comment: dict[str, Any] | None) -> str | None:
    if comment is None:
        return None
    body = str(comment.get("body") or "")
    for pattern in (
        r"RUN_ID:\s*([a-zA-Z0-9_.:-]+)",
        r"CURSOR_AUTOMATION_ID:\s*([a-zA-Z0-9_.:-]+)",
    ):
        match = re.search(pattern, body)
        if match:
            return match.group(1)
    return None


def review_threads(context: Context) -> list[dict[str, Any]]:
    data = run_json(
        [
            "gh",
            "api",
            "graphql",
            "-f",
            f"query={REVIEW_THREADS_QUERY}",
            "-f",
            f"owner={context.owner}",
            "-f",
            f"repo={context.repo}",
            "-F",
            f"pr={context.number}",
        ]
    )
    try:
        nodes = data["data"]["repository"]["pullRequest"]["reviewThreads"]["nodes"]
    except (KeyError, TypeError) as error:
        raise QueryError("GitHub returned an invalid review-thread response") from error
    first_comments = [
        ((node.get("comments") or {}).get("nodes") or [None])[0] for node in nodes
    ]
    bugbot_keys = {
        key
        for comment in first_comments
        if is_bugbot(comment)
        if (key := bugbot_pass_key(comment))
    }
    has_keyless = any(
        is_bugbot(comment) and bugbot_pass_key(comment) is None
        for comment in first_comments
    )
    passes = len(bugbot_keys) if bugbot_keys else int(has_keyless)
    result = []
    for node, comment in zip(nodes, first_comments, strict=True):
        if node.get("isResolved"):
            continue
        result.append(
            {
                "id": node.get("id"),
                "firstComment": comment,
                "isBugbot": is_bugbot(comment),
                "bugbotReviewPasses": passes,
            }
        )
    return result


def check_state(item: dict[str, Any]) -> dict[str, Any]:
    name = str(
        item.get("name") or item.get("context") or item.get("workflowName") or "unnamed"
    )
    reported = str(
        item.get("conclusion") or item.get("state") or item.get("status") or "UNKNOWN"
    ).upper()
    link = str(item.get("detailsUrl") or item.get("targetUrl") or "")
    if reported in FAILED_CONCLUSIONS:
        kind = "failed"
    elif (
        reported in PENDING_STATES
        or str(item.get("status") or "").upper() in PENDING_STATES
    ):
        kind = "pending"
    else:
        kind = "passed"
    return {"kind": kind, "name": name, "reportedState": reported, "link": link}


def check_rollup(context: Context) -> list[dict[str, Any]]:
    cursor: str | None = None
    result = []
    while True:
        command = [
            "gh",
            "api",
            "graphql",
            "-f",
            f"query={CHECK_ROLLUP_QUERY}",
            "-f",
            f"owner={context.owner}",
            "-f",
            f"repo={context.repo}",
            "-F",
            f"pr={context.number}",
        ]
        if cursor is not None:
            command.extend(["-f", f"after={cursor}"])
        data = run_json(command)
        try:
            commits = data["data"]["repository"]["pullRequest"]["commits"]["nodes"]
            rollup = commits[-1]["commit"].get("statusCheckRollup") if commits else None
            if rollup is None:
                return result
            contexts = rollup["contexts"]
            result.extend(check_state(item) for item in contexts.get("nodes") or [])
            page = contexts["pageInfo"]
        except (KeyError, TypeError, IndexError) as error:
            raise QueryError(
                "GitHub returned an invalid check-rollup response"
            ) from error
        if not page.get("hasNextPage"):
            return result
        cursor = page.get("endCursor")
        if not cursor:
            raise QueryError("GitHub check-rollup pagination omitted its cursor")


def snapshot(context: Context) -> dict[str, Any]:
    facts = run_json(
        [
            "gh",
            "pr",
            "view",
            str(context.number),
            "--repo",
            f"{context.owner}/{context.repo}",
            "--json",
            "mergeable,mergeStateStatus,reviewDecision,headRefOid,headRefName,baseRefName,state,mergedAt,isDraft",
        ]
    )
    state = str(facts.get("state") or "").upper()
    if state == "MERGED" or facts.get("mergedAt") is not None:
        return {"kind": "merged", "context": context_dict(context), "facts": facts}
    if state == "CLOSED":
        return {"kind": "closed", "context": context_dict(context), "facts": facts}
    threads = review_threads(context)
    checks = check_rollup(context)
    failed = [item for item in checks if item["kind"] == "failed"]
    pending = [item for item in checks if item["kind"] == "pending"]
    return {
        "kind": "open",
        "context": context_dict(context),
        "facts": facts,
        "threads": threads,
        "checks": checks,
        "failed": failed,
        "pending": pending,
        "reviewAutomationRunning": any(
            item["kind"] == "pending"
            and any(token in item["name"].lower() for token in AUTOMATION_TOKENS)
            for item in checks
        ),
    }


def context_dict(context: Context) -> dict[str, Any]:
    return {
        "owner": context.owner,
        "repo": context.repo,
        "number": context.number,
        "url": context.url,
    }


def blocker(row: dict[str, Any], allow_draft: bool) -> dict[str, Any] | None:
    if row["kind"] == "closed":
        return {"kind": "closed-without-merge", "pr": row["context"]}
    if row["kind"] != "open":
        return None
    facts = row["facts"]
    if facts.get("mergeable") == "CONFLICTING" or facts.get("mergeStateStatus") in {
        "DIRTY",
        "CONFLICTING",
    }:
        return {"kind": "merge-conflicts", "pr": row["context"], "facts": facts}
    if row["threads"]:
        return {
            "kind": "review-threads",
            "pr": row["context"],
            "threads": row["threads"],
        }
    if row["failed"]:
        return {"kind": "failing-checks", "pr": row["context"], "checks": row["failed"]}
    if facts.get("isDraft") and not allow_draft:
        return {"kind": "draft-pr", "pr": row["context"]}
    if facts.get("reviewDecision") == "CHANGES_REQUESTED":
        return {"kind": "changes-requested", "pr": row["context"]}
    return None


def classify(
    rows: list[dict[str, Any]], allow_draft: bool
) -> tuple[str, dict[str, Any] | None]:
    for kind in (
        "merge-conflicts",
        "review-threads",
        "failing-checks",
        "closed-without-merge",
        "draft-pr",
        "changes-requested",
    ):
        for row in rows:
            item = blocker(row, allow_draft)
            if item is not None and item["kind"] == kind:
                return "BLOCKER", item
    for row in rows:
        if row["kind"] == "open" and row["pending"]:
            return "WAITING", {"frontier": row["context"], "pending": row["pending"]}
    return "READY", None


def verdict(kind: str, mode: str, **values: Any) -> dict[str, Any]:
    return {"kind": kind, "mode": mode, "observedAt": now_iso(), **values}


def status_table(rows: Iterable[dict[str, Any]]) -> str:
    lines = ["| PR | CI | Review | Merge |", "| --- | --- | --- | --- |"]
    for row in rows:
        if row["kind"] == "merged":
            ci, review, merge = "-", "-", "merged"
        elif row["kind"] == "closed":
            ci, review, merge = "-", "-", "closed"
        else:
            ci = (
                f"{len(row['failed'])} failed"
                if row["failed"]
                else f"{len(row['pending'])} pending"
                if row["pending"]
                else "clean"
            )
            review = f"{len(row['threads'])} open" if row["threads"] else "clean"
            facts = row["facts"]
            if facts.get("isDraft"):
                merge = "draft"
            elif facts.get("reviewDecision") == "CHANGES_REQUESTED":
                merge = "changes requested"
            elif facts.get("mergeable") == "CONFLICTING" or facts.get(
                "mergeStateStatus"
            ) in {"DIRTY", "CONFLICTING"}:
                merge = "conflict"
            else:
                merge = "clear"
        context = row["context"]
        lines.append(
            f"| [#{context['number']}]({context['url']}) | {ci} | {review} | {merge} |"
        )
    return "\n".join(lines)


def render_pretty(value: dict[str, Any]) -> str:
    kind = value["kind"]
    if kind == "STATUS":
        return status_table(value["rows"])
    if kind == "QUEUE":
        return "QUEUE: " + ",".join(f"#{item['number']}" for item in value["queue"])
    if kind == "READY":
        return "READY: no conflicts, unresolved review threads, failing checks, or pending checks"
    if kind == "WAITING":
        reason = value["reason"]
        if reason["kind"] == "pending-checks":
            return f"WAITING: #{value['frontier']['number']} has {len(reason['pending'])} pending checks"
        return f"WAITING: #{value['frontier']['number']} is ready and has not merged"
    if kind == "ADVANCE":
        return f"ADVANCE: merged #{value['merged']['number']}; next #{value['frontier']['number']}"
    if kind == "COMPLETE":
        return f"COMPLETE: {len(value['queue'])} PRs merged"
    if kind == "RETRY":
        return f"RETRY: {value['failure']}; retrying in {value['retryInSeconds']}s"
    if kind == "TIMEOUT":
        return f"TIMEOUT: {value['reason']}"
    item = value["blocker"]
    return f"BLOCKER: {item['kind']} on #{item['pr']['number']}"


def emit(value: dict[str, Any], pretty: bool) -> None:
    print(
        render_pretty(value) if pretty else json.dumps(value, separators=(",", ":")),
        flush=True,
    )


def blocker_exit(item: dict[str, Any]) -> int:
    return {
        "merge-conflicts": 2,
        "review-threads": 3,
        "failing-checks": 4,
        "closed-without-merge": 6,
        "draft-pr": 6,
        "changes-requested": 6,
    }[item["kind"]]


def read_all(contexts: list[Context]) -> list[dict[str, Any]]:
    return [snapshot(context) for context in contexts]


def run_watch(
    args: argparse.Namespace, sleep: Callable[[float], None] = time.sleep
) -> int:
    seed = resolve_context(args)
    if args.stack_prs is not None and not args.queued_stack:
        raise QueryError("--stack-prs requires --queued-stack")
    if args.stack_prs:
        contexts = [Context(seed.owner, seed.repo, number) for number in args.stack_prs]
    elif args.stack or args.queued_stack:
        contexts = discover_stack(seed)
    else:
        contexts = [seed]
    mode = "queued-stack" if args.queued_stack else "stack" if args.stack else "single"
    started = time.monotonic()
    errors = 0
    last_frontier: int | None = None
    if args.queued_stack and not args.status_only:
        emit(
            verdict(
                "QUEUE",
                mode,
                terminal=False,
                queue=[context_dict(item) for item in contexts],
            ),
            args.pretty,
        )
    while True:
        try:
            rows = read_all(contexts)
            errors = 0
        except QueryError as error:
            errors += 1
            if errors >= args.max_query_errors:
                value = verdict(
                    "BLOCKER",
                    mode,
                    terminal=True,
                    exitCode=7,
                    blocker={
                        "kind": "status-query",
                        "pr": context_dict(seed),
                        "detail": str(error),
                    },
                )
                emit(value, args.pretty)
                return 7
            retry = min(args.interval * 2 ** (errors - 1), args.sweep_interval)
            emit(
                verdict(
                    "RETRY",
                    mode,
                    terminal=False,
                    failure=str(error),
                    consecutiveFailures=errors,
                    retryInSeconds=retry,
                ),
                args.pretty,
            )
            sleep(retry)
            continue
        if args.status_only:
            emit(
                verdict("STATUS", mode, terminal=True, exitCode=0, rows=rows),
                args.pretty,
            )
            return 0
        active = [row for row in rows if row["kind"] != "merged"]
        if args.queued_stack and not active:
            emit(
                verdict(
                    "COMPLETE",
                    mode,
                    terminal=True,
                    exitCode=0,
                    queue=[context_dict(item) for item in contexts],
                ),
                args.pretty,
            )
            return 0
        state, detail = classify(active or rows, args.allow_draft)
        if state == "BLOCKER":
            assert detail is not None
            code = blocker_exit(detail)
            emit(
                verdict("BLOCKER", mode, terminal=True, exitCode=code, blocker=detail),
                args.pretty,
            )
            return code
        if state == "READY" and not args.queued_stack:
            emit(
                verdict("READY", mode, terminal=True, exitCode=0, rows=rows),
                args.pretty,
            )
            return 0
        if state == "WAITING":
            assert detail is not None
            frontier = detail["frontier"]
            reason = {"kind": "pending-checks", "pending": detail["pending"]}
        else:
            frontier_row = active[0]
            frontier = frontier_row["context"]
            reason = {"kind": "merge-queue", "unmergedCount": len(active)}
        if last_frontier is not None and frontier["number"] != last_frontier:
            emit(
                verdict(
                    "ADVANCE",
                    mode,
                    terminal=False,
                    merged={"number": last_frontier},
                    frontier=frontier,
                    remaining=len(active),
                ),
                args.pretty,
            )
        last_frontier = frontier["number"]
        emit(
            verdict("WAITING", mode, terminal=False, frontier=frontier, reason=reason),
            args.pretty,
        )
        if args.timeout and time.monotonic() - started >= args.timeout:
            emit(
                verdict(
                    "TIMEOUT",
                    mode,
                    terminal=True,
                    exitCode=5,
                    reason=reason["kind"],
                    frontier=frontier,
                ),
                args.pretty,
            )
            return 5
        sleep(args.interval)


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        return run_watch(args)
    except QueryError as error:
        value = verdict(
            "BLOCKER",
            "single",
            terminal=True,
            exitCode=7,
            blocker={
                "kind": "status-query",
                "pr": {"number": args.pr or 0},
                "detail": str(error),
            },
        )
        emit(value, args.pretty)
        return 7


if __name__ == "__main__":
    raise SystemExit(main())
