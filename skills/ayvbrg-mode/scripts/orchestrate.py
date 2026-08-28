#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# ///

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

UNIT_FIELDS = ("id", "track", "state", "branch", "pr", "sha", "brief")
LEDGER_FIELDS = ("pr", "sha", "verdict", "evidence", "verifier", "ts")
POINTER_FIELDS = ("ts", "agent", "unit", "status", "report")
VERDICTS = {
    "live-ui-verified",
    "unit-test-verified",
    "type-check-only",
    "verifier-blocked",
    "verifier-failed",
}
OPEN_GT_STATUSES = {
    "Trunk branch locked",
    "Changes requested",
    "Waiting on PRs in this stack to merge",
    "Waiting on downstack merge state",
    "Draft",
    "Required checks failed",
    "Undergoing failure detection",
    "Merge queue failed on current head commit",
    "Handed off to merge queue...",
    "Waiting on downstack",
    "Merge conflicts",
    "Needs reviewers",
    "Needs approvals",
    "Needs restack",
    "Queued to merge...",
    "Ready to merge",
    "Ready to merge as stack",
    "Rebasing...",
    "Waiting on CI...",
    "Stale, needs rebase onto trunk",
    "Unresolved comments",
    "Waiting on required CI",
    "Waiting to merge...",
}


class UserError(RuntimeError):
    exit_code = 1


class NotFoundError(UserError):
    exit_code = 2

    def __init__(self, message: str, output: Any | None = None):
        super().__init__(message)
        self.output = output


def now_iso() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def require_cell(value: str, name: str) -> str:
    if not value or any(char in value for char in "\t\r\n"):
        raise UserError(f"{name} must be one non-empty TSV cell")
    return value


def require_line(value: str, name: str) -> str:
    if not value or any(char in value for char in "\r\n"):
        raise UserError(f"{name} must be one non-empty line")
    return value


def clean_cell(value: str) -> str:
    value = require_cell(str(value), "value")
    return f"'{value}" if value[0] in "=+-@" else value


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def pr_list(value: str) -> list[int]:
    try:
        result = [positive_int(item) for item in value.split(",")]
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError(
            "PR list must contain comma-separated numbers"
        ) from error
    if len(set(result)) != len(result):
        raise argparse.ArgumentTypeError("PR list must not contain duplicates")
    return result


def atomic_write(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
            handle.write(body)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


@contextmanager
def store_lock(store: Path, force: bool = False) -> Iterator[None]:
    lock = store / ".orch.lock"
    store.mkdir(parents=True, exist_ok=True)
    while True:
        try:
            descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
                handle.write(f"{os.getpid()}\n")
            break
        except FileExistsError:
            raw = lock.read_text(encoding="utf-8").strip()
            holder = int(raw) if raw.isdigit() else 0
            if force or not holder or not pid_alive(holder):
                lock.unlink(missing_ok=True)
                continue
            raise UserError(
                f"store is locked by pid {holder}; use --force only after checking that writer"
            )
    try:
        yield
    finally:
        try:
            if lock.read_text(encoding="utf-8").strip() == str(os.getpid()):
                lock.unlink()
        except FileNotFoundError:
            pass


def ensure_store(store: Path) -> None:
    required = (
        store / "units.tsv",
        store / "ledger.tsv",
        store / "inbox",
        store / "gates.md",
        store / "preferences.md",
        store / "frontier.json",
    )
    if not all(path.exists() for path in required):
        raise UserError(f"store is not initialized at {store}; run orch init")


def read_tsv(path: Path, fields: tuple[str, ...]) -> list[dict[str, str]]:
    if not path.exists():
        raise UserError(f"store is not initialized at {path.parent}; run orch init")
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if tuple(reader.fieldnames or ()) != fields:
            raise UserError(f"{path.name} has an invalid header")
        rows = list(reader)
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise UserError(f"{path.name} has a malformed row")
    return [{field: str(row[field]) for field in fields} for row in rows]


def write_tsv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    lines = ["\t".join(fields)]
    for row in rows:
        lines.append(
            "\t".join(clean_cell(row[field]) if row[field] else "" for field in fields)
        )
    atomic_write(path, "\n".join(lines) + "\n")


def init_store(store: Path, force: bool) -> dict[str, str]:
    store.mkdir(parents=True, exist_ok=True)
    with store_lock(store, force):
        files = {
            "units.tsv": "\t".join(UNIT_FIELDS) + "\n",
            "ledger.tsv": "\t".join(LEDGER_FIELDS) + "\n",
            "gates.md": "",
            "preferences.md": "",
            "frontier.json": "{}\n",
        }
        for name, body in files.items():
            path = store / name
            if not path.exists():
                atomic_write(path, body)
        (store / "inbox").mkdir(exist_ok=True)
    return {"store": str(store)}


def unit_add(store: Path, args: argparse.Namespace) -> dict[str, str]:
    rows = read_tsv(store / "units.tsv", UNIT_FIELDS)
    unit_id = require_cell(args.id, "unit id")
    if any(row["id"] == unit_id for row in rows):
        raise UserError(f"unit {unit_id} already exists")
    row = {
        "id": unit_id,
        "track": require_cell(args.track, "track"),
        "state": "pending",
        "branch": "",
        "pr": "",
        "sha": "",
        "brief": require_cell(args.brief, "brief") if args.brief else "",
    }
    rows.append(row)
    write_tsv(store / "units.tsv", UNIT_FIELDS, rows)
    return row


def find_unit(rows: list[dict[str, str]], unit_id: str) -> tuple[int, dict[str, str]]:
    for index, row in enumerate(rows):
        if row["id"] == unit_id:
            return index, row
    raise NotFoundError(f"unit {unit_id} not found")


def unit_set(store: Path, args: argparse.Namespace) -> dict[str, str]:
    rows = read_tsv(store / "units.tsv", UNIT_FIELDS)
    index, old = find_unit(rows, require_cell(args.id, "unit id"))
    row = dict(old)
    row["state"] = require_cell(args.state, "state")
    for name in ("branch", "sha"):
        value = getattr(args, name)
        if value is not None:
            row[name] = require_cell(value, name)
    if args.pr is not None:
        row["pr"] = str(args.pr)
    rows[index] = row
    write_tsv(store / "units.tsv", UNIT_FIELDS, rows)
    return row


def unit_rows(store: Path, args: argparse.Namespace) -> list[dict[str, str]]:
    rows = read_tsv(store / "units.tsv", UNIT_FIELDS)
    if getattr(args, "state", None):
        rows = [row for row in rows if row["state"] == args.state]
    if getattr(args, "track", None):
        rows = [row for row in rows if row["track"] == args.track]
    return rows


def counts(values: Iterator[str] | list[str]) -> dict[str, int]:
    return dict(sorted(Counter(values).items()))


def ledger_record(store: Path, args: argparse.Namespace) -> dict[str, str]:
    if args.verdict not in VERDICTS:
        raise UserError(f"invalid verdict {args.verdict}")
    rows = read_tsv(store / "ledger.tsv", LEDGER_FIELDS)
    row = {
        "pr": str(args.pr),
        "sha": require_cell(args.sha, "SHA"),
        "verdict": args.verdict,
        "evidence": require_cell(args.evidence, "evidence"),
        "verifier": require_cell(args.verifier, "verifier") if args.verifier else "",
        "ts": now_iso(),
    }
    old_index = next(
        (
            index
            for index, old in enumerate(rows)
            if old["pr"] == row["pr"] and old["sha"] == row["sha"]
        ),
        None,
    )
    if old_index is None:
        rows.append(row)
    else:
        rows[old_index] = row
    write_tsv(store / "ledger.tsv", LEDGER_FIELDS, rows)
    return row


def ledger_check(store: Path, pr: int, sha: str) -> dict[str, str]:
    for row in read_tsv(store / "ledger.tsv", LEDGER_FIELDS):
        if row["pr"] == str(pr) and row["sha"] == sha:
            return row
    raise NotFoundError(
        "NOT-VERIFIED", {"pr": str(pr), "sha": sha, "verdict": "NOT-VERIFIED"}
    )


def inbox_rows(store: Path) -> list[dict[str, str]]:
    result = []
    for path in sorted((store / "inbox").glob("*.tsv")):
        cells = path.read_text(encoding="utf-8").rstrip("\n").split("\t")
        if len(cells) != len(POINTER_FIELDS):
            raise UserError(f"inbox pointer {path.name} is malformed")
        result.append(dict(zip(POINTER_FIELDS, cells, strict=True)))
    return result


def inbox_push(store: Path, args: argparse.Namespace) -> dict[str, Any]:
    pointer = {
        "ts": now_iso(),
        "agent": require_cell(args.agent, "agent"),
        "unit": require_cell(args.unit, "unit"),
        "status": require_cell(args.status, "status"),
        "report": require_cell(args.report, "report") if args.report else "",
    }
    timestamp = pointer["ts"].replace(":", "-").replace(".", "-")
    filename = f"{timestamp}-{os.getpid()}-{uuid.uuid4()}.tsv"
    atomic_write(
        store / "inbox" / filename,
        "\t".join(
            clean_cell(pointer[field]) if pointer[field] else ""
            for field in POINTER_FIELDS
        )
        + "\n",
    )
    return {"pointer": pointer, "filename": filename}


def inbox_drain(store: Path) -> list[dict[str, str]]:
    rows = inbox_rows(store)
    inbox = store / "inbox"
    drained = store / f".inbox-drain-{os.getpid()}-{uuid.uuid4()}"
    os.replace(inbox, drained)
    try:
        inbox.mkdir()
    except BaseException:
        os.replace(drained, inbox)
        raise
    shutil.rmtree(drained)
    return rows


def read_gates(store: Path) -> list[dict[str, str]]:
    raw = (store / "gates.md").read_text(encoding="utf-8").strip()
    if not raw:
        return []
    if not raw.startswith("# Gates\n\n## "):
        raise UserError("gates.md has an invalid heading")
    result = []
    for block in raw[len("# Gates\n\n## ") :].split("\n\n## "):
        lines = [line for line in block.splitlines() if line]
        gate_id = lines.pop(0)
        fields = {}
        for line in lines:
            match = re.fullmatch(r"- ([^:]+): (.*)", line)
            if not match:
                raise UserError(f"gates.md has a malformed gate {gate_id}")
            fields[match.group(1)] = match.group(2)
        status = fields.get("Status")
        if status not in {"open", "resolved"}:
            raise UserError(f"gates.md has invalid status {status or ''}")
        gate = {
            "kind": status,
            "id": gate_id,
            "question": fields.get("Question", ""),
            "options": fields.get("Options", ""),
            "defaultAnswer": fields.get("Default", ""),
        }
        if status == "resolved":
            gate["answer"] = fields.get("Answer", "")
        if not all(
            (gate["id"], gate["question"], gate["options"], gate["defaultAnswer"])
        ):
            raise UserError(f"gates.md has a malformed gate {gate_id}")
        result.append(gate)
    if len({gate["id"] for gate in result}) != len(result):
        raise UserError("gates.md has duplicate gate ids")
    return result


def write_gates(store: Path, gates: list[dict[str, str]]) -> None:
    if not gates:
        atomic_write(store / "gates.md", "")
        return
    blocks = []
    for gate in gates:
        lines = [
            f"## {gate['id']}",
            "",
            f"- Status: {gate['kind']}",
            f"- Question: {gate['question']}",
            f"- Options: {gate['options']}",
            f"- Default: {gate['defaultAnswer']}",
        ]
        if gate["kind"] == "resolved":
            lines.append(f"- Answer: {gate['answer']}")
        blocks.append("\n".join(lines))
    atomic_write(store / "gates.md", "# Gates\n\n" + "\n\n".join(blocks) + "\n")


def gate_park(store: Path, args: argparse.Namespace) -> dict[str, str]:
    gate = {
        "kind": "open",
        "id": require_line(args.id, "gate id"),
        "question": require_line(args.question, "question"),
        "options": require_line(args.options, "options"),
        "defaultAnswer": require_line(args.default, "default"),
    }
    gates = read_gates(store)
    index = next(
        (index for index, old in enumerate(gates) if old["id"] == gate["id"]), None
    )
    if index is None:
        gates.append(gate)
    else:
        gates[index] = gate
    write_gates(store, gates)
    return gate


def gate_resolve(store: Path, args: argparse.Namespace) -> dict[str, str]:
    gates = read_gates(store)
    index = next(
        (index for index, gate in enumerate(gates) if gate["id"] == args.id), None
    )
    if index is None:
        raise NotFoundError(f"gate {args.id} not found")
    gate = dict(gates[index])
    gate["kind"] = "resolved"
    gate["answer"] = require_line(args.answer, "answer")
    gates[index] = gate
    write_gates(store, gates)
    return gate


def read_frontier(store: Path) -> dict[str, Any]:
    try:
        value = json.loads((store / "frontier.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise UserError("frontier.json is not valid JSON") from error
    if value == {}:
        return {"generation": 0, "prs": [], "lowestUnmerged": None}
    if (
        not isinstance(value, dict)
        or not isinstance(value.get("generation"), int)
        or not isinstance(value.get("prs"), list)
    ):
        raise UserError("frontier.json has an invalid shape")
    return value


def command_output(command: list[str], repo: Path) -> str:
    env = dict(os.environ)
    env["NO_COLOR"] = "1"
    result = subprocess.run(
        command, cwd=repo, env=env, text=True, capture_output=True, check=False
    )
    if result.returncode != 0:
        raise UserError(
            f"{' '.join(command)} failed: {result.stderr.strip() or result.stdout.strip()}"
        )
    return result.stdout


def graphite_frontier(repo: Path) -> list[dict[str, Any]]:
    raw = command_output(
        ["gt", "--no-interactive", "log", "short", "--stack", "--reverse"], repo
    )
    branches = []
    for line_number, line in enumerate(raw.replace("\r", "").splitlines(), 1):
        if not line:
            continue
        match = re.fullmatch(r"(?:│ )*[◯◉] +([^\s]+)(?: \([^()\r\n]*\))*", line)
        if not match:
            raise UserError(
                f"gt log short output has an unparseable line {line_number}: {line!r}"
            )
        branches.append(match.group(1))
    if not branches:
        raise UserError("gt log short output did not contain a stack")
    result = []
    for branch in branches[1:]:
        info = command_output(["gt", "--no-interactive", "info", branch], repo)
        rows = [
            line
            for line in info.replace("\r", "").splitlines()
            if line.startswith(("PR #", "[origin] PR #"))
        ]
        if len(rows) != 1:
            raise UserError(
                f"gt info output branch {branch} must contain one pull request"
            )
        match = re.fullmatch(
            r"(?:\[origin\] )?PR #([1-9]\d*)(?: \(([^)\r\n]+)\))?(?: .+)?", rows[0]
        )
        if not match:
            raise UserError(f"gt info output has an invalid PR row for branch {branch}")
        status = match.group(2)
        if status == "Merged":
            state = "MERGED"
        elif status == "Closed":
            state = "CLOSED"
        elif status is None or status in OPEN_GT_STATUSES:
            state = "OPEN"
        else:
            raise UserError(
                f"gt info output has an unknown PR state for branch {branch}: {status}"
            )
        sha = command_output(["git", "rev-parse", branch], repo).strip()
        if not re.fullmatch(r"[0-9a-fA-F]{40,64}", sha):
            raise UserError(f"git rev-parse {branch} returned an invalid SHA")
        result.append(
            {"pr": int(match.group(1)), "branches": branch, "sha": sha, "state": state}
        )
    return result


def frontier_set(store: Path, args: argparse.Namespace) -> dict[str, Any]:
    repo_value = args.repo or os.environ.get("ORCH_REPO")
    if not repo_value:
        raise UserError("frontier set requires --repo or ORCH_REPO")
    rows = graphite_frontier(Path(repo_value).expanduser().resolve())
    actual = [row["pr"] for row in rows]
    if args.prs is not None and actual != args.prs:
        raise UserError(f"frontier pin mismatch: expected {args.prs}; gt {actual}")
    value = {
        "generation": read_frontier(store)["generation"] + 1,
        "prs": rows,
        "lowestUnmerged": next(
            (row["pr"] for row in rows if row["state"] == "OPEN"), None
        ),
    }
    atomic_write(store / "frontier.json", json.dumps(value, indent=2) + "\n")
    return value


def standing_show(store: Path) -> list[dict[str, Any]]:
    raw = (store / "preferences.md").read_text(encoding="utf-8")
    result = []
    for expected, line in enumerate((line for line in raw.splitlines() if line), 1):
        match = re.fullmatch(r"([1-9]\d*)\. (.+)", line)
        if not match or int(match.group(1)) != expected:
            raise UserError("preferences.md has malformed numbering")
        result.append({"number": expected, "line": match.group(2)})
    return result


def standing_add(store: Path, line: str) -> dict[str, Any]:
    rows = standing_show(store)
    item = {"number": len(rows) + 1, "line": require_line(line, "standing order")}
    rows.append(item)
    atomic_write(
        store / "preferences.md",
        "\n".join(f"{row['number']}. {row['line']}" for row in rows) + "\n",
    )
    return item


def markdown_table(headers: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "(none)"
    safe = lambda value: value.replace("\\", "\\\\").replace("|", "\\|")
    lines = [f"| {' | '.join(headers)} |", f"| {' | '.join('---' for _ in headers)} |"]
    lines.extend(f"| {' | '.join(safe(value) for value in row)} |" for row in rows)
    return "\n".join(lines)


def status_render(store: Path) -> dict[str, Any]:
    units = read_tsv(store / "units.tsv", UNIT_FIELDS)
    ledger = read_tsv(store / "ledger.tsv", LEDGER_FIELDS)
    frontier = read_frontier(store)
    gates = read_gates(store)
    summary = {
        "unitStates": counts([row["state"] for row in units]),
        "ledgerVerdicts": counts([row["verdict"] for row in ledger]),
        "frontierGeneration": frontier["generation"],
        "openGateIds": sorted(gate["id"] for gate in gates if gate["kind"] == "open"),
    }
    status_path = store / "status.md"
    before = None
    if status_path.exists():
        match = re.search(
            r"<!-- orch-summary (.+) -->", status_path.read_text(encoding="utf-8")
        )
        if match:
            try:
                before = json.loads(match.group(1))
            except json.JSONDecodeError:
                pass
    changes = []
    if before is None:
        changed = "first render"
    else:
        for label, key in (("units", "unitStates"), ("ledger", "ledgerVerdicts")):
            names = sorted(set(before.get(key, {})) | set(summary[key]))
            for name in names:
                old, new = before.get(key, {}).get(name, 0), summary[key].get(name, 0)
                if old != new:
                    changes.append(f"{label} {name} {old}->{new}")
        if before.get("frontierGeneration") != summary["frontierGeneration"]:
            changes.append(
                f"frontier generation {before.get('frontierGeneration', 0)}->{summary['frontierGeneration']}"
            )
        if before.get("openGateIds", []) != summary["openGateIds"]:
            changes.append(
                f"open gates {len(before.get('openGateIds', []))}->{len(summary['openGateIds'])}"
            )
        changed = "; ".join(changes) if changes else "no derived changes"
    count_line = lambda value: (
        ", ".join(f"{name}={count}" for name, count in value.items()) or "none"
    )
    body = f"""# Orchestrate status

Generated: {now_iso()}

## Units

States: {count_line(summary["unitStates"])}

{markdown_table(["ID", "Track", "State", "Branch", "PR", "SHA", "Brief"], [[row[field] for field in UNIT_FIELDS] for row in units])}

## Verification ledger

Verdicts: {count_line(summary["ledgerVerdicts"])}

{markdown_table(["PR", "SHA", "Verdict", "Evidence", "Verifier", "Timestamp"], [[row[field] for field in LEDGER_FIELDS] for row in ledger])}

## Frontier

Generation: {frontier["generation"]}
Lowest unmerged: {frontier["lowestUnmerged"] or "none"}

{markdown_table(["Branch", "PR", "SHA", "State"], [[row["branches"], str(row["pr"]), row["sha"], row["state"]] for row in frontier["prs"]])}

## Gates

{markdown_table(["ID", "Status", "Question", "Options", "Default", "Answer"], [[gate["id"], gate["kind"], gate["question"], gate["options"], gate["defaultAnswer"], gate.get("answer", "")] for gate in gates])}

<!-- orch-summary {json.dumps(summary, separators=(",", ":"))} -->
"""
    atomic_write(status_path, body)
    return {
        "units": units,
        "ledger": ledger,
        "frontier": frontier,
        "gates": gates,
        "summary": summary,
        "changed": changed,
    }


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="orch", description="Plain-file bookkeeping for the Orchestrate playbook."
    )
    parser.add_argument("--store", default=os.environ.get("ORCH_STORE"))
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--force", action="store_true")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init")
    unit = commands.add_parser("unit").add_subparsers(
        dest="unit_command", required=True
    )
    add = unit.add_parser("add")
    add.add_argument("id")
    add.add_argument("--track", required=True)
    add.add_argument("--brief")
    set_unit = unit.add_parser("set")
    set_unit.add_argument("id")
    set_unit.add_argument("--state", required=True)
    set_unit.add_argument("--branch")
    set_unit.add_argument("--pr", type=positive_int)
    set_unit.add_argument("--sha")
    get = unit.add_parser("get")
    get.add_argument("id")
    listing = unit.add_parser("list")
    listing.add_argument("--state")
    listing.add_argument("--track")
    unit.add_parser("counts")
    ledger = commands.add_parser("ledger").add_subparsers(
        dest="ledger_command", required=True
    )
    record = ledger.add_parser("record")
    record.add_argument("pr", type=positive_int)
    record.add_argument("sha")
    record.add_argument("verdict", choices=sorted(VERDICTS))
    record.add_argument("--evidence", required=True)
    record.add_argument("--verifier")
    check = ledger.add_parser("check")
    check.add_argument("pr", type=positive_int)
    check.add_argument("sha")
    ledger.add_parser("summary")
    inbox = commands.add_parser("inbox").add_subparsers(
        dest="inbox_command", required=True
    )
    push = inbox.add_parser("push")
    push.add_argument("agent")
    push.add_argument("unit")
    push.add_argument("status")
    push.add_argument("--report")
    drain = inbox.add_parser("drain")
    drain.add_argument("--peek", action="store_true")
    inbox.add_parser("count")
    gate = commands.add_parser("gate").add_subparsers(
        dest="gate_command", required=True
    )
    park = gate.add_parser("park")
    park.add_argument("id")
    park.add_argument("--question", required=True)
    park.add_argument("--options", required=True)
    park.add_argument("--default", required=True)
    gate.add_parser("list")
    resolve = gate.add_parser("resolve")
    resolve.add_argument("id")
    resolve.add_argument("--answer", required=True)
    frontier = commands.add_parser("frontier").add_subparsers(
        dest="frontier_command", required=True
    )
    set_frontier = frontier.add_parser("set")
    set_frontier.add_argument("--repo")
    set_frontier.add_argument("--prs", type=pr_list)
    frontier.add_parser("show")
    commands.add_parser("status")
    standing = commands.add_parser("standing").add_subparsers(
        dest="standing_command", required=True
    )
    standing.add_parser("show")
    add_standing = standing.add_parser("add")
    add_standing.add_argument("line")
    return parser


WRITE_COMMANDS = {
    ("unit", "add"),
    ("unit", "set"),
    ("ledger", "record"),
    ("inbox", "push"),
    ("inbox", "drain"),
    ("gate", "park"),
    ("gate", "resolve"),
    ("frontier", "set"),
    ("standing", "add"),
    ("status", None),
}


def dispatch(store: Path, args: argparse.Namespace) -> Any:
    if args.command == "unit":
        if args.unit_command == "add":
            return unit_add(store, args)
        if args.unit_command == "set":
            return unit_set(store, args)
        if args.unit_command == "get":
            return find_unit(unit_rows(store, args), args.id)[1]
        if args.unit_command == "list":
            return unit_rows(store, args)
        return counts([row["state"] for row in unit_rows(store, args)])
    if args.command == "ledger":
        if args.ledger_command == "record":
            return ledger_record(store, args)
        if args.ledger_command == "check":
            return ledger_check(store, args.pr, args.sha)
        return counts(
            [row["verdict"] for row in read_tsv(store / "ledger.tsv", LEDGER_FIELDS)]
        )
    if args.command == "inbox":
        if args.inbox_command == "push":
            return inbox_push(store, args)
        if args.inbox_command == "count":
            return len(inbox_rows(store))
        return inbox_rows(store) if args.peek else inbox_drain(store)
    if args.command == "gate":
        if args.gate_command == "park":
            return gate_park(store, args)
        if args.gate_command == "resolve":
            return gate_resolve(store, args)
        return [gate for gate in read_gates(store) if gate["kind"] == "open"]
    if args.command == "frontier":
        return (
            frontier_set(store, args)
            if args.frontier_command == "set"
            else read_frontier(store)
        )
    if args.command == "standing":
        return (
            standing_add(store, args.line)
            if args.standing_command == "add"
            else standing_show(store)
        )
    return status_render(store)


def compact(value: Any, args: argparse.Namespace) -> str:
    if args.command == "unit":
        if isinstance(value, list):
            return (
                "\n".join(
                    "\t".join(row[field] for field in UNIT_FIELDS) for row in value
                )
                or "(no units)"
            )
        if args.unit_command == "counts":
            return (
                ", ".join(f"{name}={count}" for name, count in value.items()) or "none"
            )
        return "\t".join(value[field] for field in UNIT_FIELDS)
    if args.command == "ledger":
        if args.ledger_command == "summary":
            return (
                ", ".join(f"{name}={count}" for name, count in value.items()) or "none"
            )
        if args.ledger_command == "check":
            return value["verdict"]
        return f"{value['pr']}\t{value['sha']}\t{value['verdict']}"
    if args.command == "inbox":
        if args.inbox_command == "count":
            return str(value)
        if args.inbox_command == "push":
            return f"{value['pointer']['unit']}\t{value['pointer']['status']}\t{value['filename']}"
        return (
            "\n".join(
                f"{row['unit']}\t{row['status']}\t{row['agent']}\t{row['report']}"
                for row in value
            )
            or "(empty)"
        )
    if args.command == "gate":
        if isinstance(value, list):
            return (
                "\n".join(f"{row['id']}\topen\t{row['question']}" for row in value)
                or "(no open gates)"
            )
        return f"{value['id']}\t{value['kind']}" + (
            f"\t{value['answer']}" if value["kind"] == "resolved" else ""
        )
    if args.command == "frontier":
        return f"generation={value['generation']}\tlowest={value['lowestUnmerged'] or 'none'}\tprs={','.join(str(row['pr']) for row in value['prs']) or 'none'}"
    if args.command == "standing":
        if isinstance(value, list):
            return (
                "\n".join(f"{row['number']}. {row['line']}" for row in value)
                or "(no standing orders)"
            )
        return f"{value['number']}. {value['line']}"
    if args.command == "status":
        summary = value["summary"]
        units = (
            ", ".join(
                f"{name}={count}" for name, count in summary["unitStates"].items()
            )
            or "none"
        )
        ledger = (
            ", ".join(
                f"{name}={count}" for name, count in summary["ledgerVerdicts"].items()
            )
            or "none"
        )
        return f"units: {units}\nchanged: {value['changed']}\ngates: {','.join(summary['openGateIds']) or 'none'}; ledger: {ledger}; frontier: {summary['frontierGeneration']}"
    return f"initialized {value['store']}"


def main(argv: list[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)
    if not args.store:
        parser.error("--store or ORCH_STORE is required")
    store = Path(args.store).expanduser().resolve()
    try:
        if args.command == "init":
            value = init_store(store, args.force)
        else:
            ensure_store(store)
            subcommand = getattr(args, f"{args.command}_command", None)
            if (args.command, subcommand) in WRITE_COMMANDS:
                with store_lock(store, args.force):
                    value = dispatch(store, args)
            else:
                value = dispatch(store, args)
        print(
            json.dumps(value, separators=(",", ":"))
            if args.json
            else compact(value, args)
        )
        return 0
    except NotFoundError as error:
        value = error.output if error.output is not None else {"error": str(error)}
        print(
            json.dumps(value, separators=(",", ":")) if args.json else str(error),
            file=sys.stdout,
        )
        return error.exit_code
    except UserError as error:
        print(
            json.dumps({"error": str(error)}, separators=(",", ":"))
            if args.json
            else f"error: {error}",
            file=sys.stderr,
        )
        return error.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
