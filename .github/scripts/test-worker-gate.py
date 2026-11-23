"""Exercise worker rejection rules in a disposable repository."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

GATE = Path(__file__).with_name("accept-worker.py").resolve()
SOURCE = Path.cwd()
PIN = ".codebase/scripts/runtime/lesson-pause-control.mjs"
REGISTRATION = "python actions/curriculum-step.json"


def recorded_file(path):
    return subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=SOURCE).decode("utf-8")


def main():
    with TemporaryDirectory(prefix="fly-work-gate-") as temp:
        root = Path(temp)
        repo = root / "repo"
        repo.mkdir()

        def run(*argv, ok=0):
            result = subprocess.run(argv, cwd=repo, capture_output=True, text=True, encoding="utf-8")
            if result.returncode != ok:
                raise AssertionError((argv, result.returncode, result.stdout, result.stderr))
            return result.stdout.strip()

        def write(name, text):
            file = (root if name in ("card.json", "other-card.json", "result.json", "empty.md") else repo) / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))

        def write_json(name, value):
            write(name, json.dumps(value))

        def commit(message, card=None):
            run("git", "add", "--", "scope", ".codebase", "python actions")
            trailer = ("-m", f"Worker-card: {card}") if card else ()
            run("git", "commit", "-qm", message, *trailer)

        run("git", "init", "-qb", "main")
        run("git", "config", "user.email", "gate@example.invalid")
        run("git", "config", "user.name", "Gate check")
        run("git", "config", "commit.gpgsign", "false")
        write("scope/allowed.txt", "Verified 17 boards.\n")
        write("scope/outside.txt", "Before.\n")
        write("scope/cap.txt", "Heading\n")
        write("scope/facts.txt", "Open runner.mjs, [guide][old] with .125 and python actions/curriculum-step.json.\n")
        write("scope/clean.md", "Use plain words.\n")
        for path in (PIN, REGISTRATION):
            write(path, recorded_file(path))
        commit("Base fixture")
        base = run("git", "rev-parse", "HEAD")
        run("git", "switch", "-qc", "candidate")

        def card(case, allowed, *, job="test", preserve="none", cap=2, checks=None):
            return dict(id=case, job=job, purpose="Exercise the named rule.",
                        instruction="Return the planted result.", allowed_paths=allowed,
                        max_changed_lines=cap, checks=checks or [], preserve=preserve)

        def gate(case, expected=None, *, edit=None, report=None, **settings):
            run("git", "checkout", "-qB", "candidate", base)
            write_json("card.json", card(case, **settings))
            if edit:
                write(*edit)
                commit("Planted edit", None if case == "missing-trailer" else case)
            report_flag = ()
            if report is not None:
                write_json("result.json", report)
                report_flag = ("--result", root / "result.json")
            out = run(sys.executable, "-B", GATE, "--card", root / "card.json",
                      "--base", base, "--ledger", root / "ledger.md", *report_flag,
                      ok=int(expected is not None))
            receipt = json.loads(out.removeprefix("Worker gate receipt "))
            rules = {row["rule"] if isinstance(row["rule"], str) else "card command": row
                     for row in receipt["checks"]}
            if expected:
                assert rules[expected]["verdict"] == "reject", receipt
                print(f"{case}: rejected by {expected} {rules[expected]['output']}")
            else:
                print(f"{case}: passed")
            return receipt

        # These five cases are from an independent Sol reviewer.
        gate("changed-number", "facts kept", allowed=["scope/allowed.txt"],
             preserve="facts-kept", edit=("scope/allowed.txt", "Verified 18 boards.\n"))
        gate("outside-scope", "allowed paths", allowed=["scope/allowed.txt"],
             edit=("scope/outside.txt", "After.\n"))
        pinned = recorded_file(PIN)
        first, rest = pinned.split("\n", 1)
        assert first == "// Operational identity supplements the frozen physiological/receipt identity."
        gate("recorded-pin", "protected paths", allowed=[PIN],
             edit=(PIN, "// Operational identity supplements the receipt identity.\n" + rest))
        gate("invented-quote", "exact quotes", allowed=[], job="find", cap=0,
             report=[dict(path="scope/allowed.txt", line=1, quote="Verified 71 boards.")])
        gate("over-line-cap", "line cap", allowed=["scope/cap.txt"], cap=1,
             edit=("scope/cap.txt", "Heading\nNew entry\nAnother entry\n"))

        gate("missing-trailer", "commit provenance", allowed=["scope/allowed.txt"],
             edit=("scope/allowed.txt", "Verified 19 boards.\n"))
        gate("binary-diff", "text-only diff", allowed=["scope/allowed.txt"],
             edit=("scope/allowed.txt", b"synthetic\x00binary"))
        gate("changed-filename", "facts kept", allowed=["scope/facts.txt"],
             preserve="facts-kept", edit=("scope/facts.txt", "Open loader.mjs, [guide][new] with .250 and python actions/other-step.json.\n"))
        gate("changed-move", "unchanged move", allowed=["scope/allowed.txt"],
             preserve="unchanged-move", edit=("scope/allowed.txt", "Verified 18 boards.\n"))
        gate("more-slop", "slop counts", allowed=["scope/clean.md"],
             edit=("scope/clean.md", "Use code P1.\n"))
        gate("failed-card-command", "card command", allowed=["scope/allowed.txt"],
             edit=("scope/allowed.txt", "Verified 19 boards.\n"),
             checks=[[sys.executable, "-c", "print('planted failing command'); raise SystemExit(7)"]])
        gate("bad-job", "card linter", allowed=["scope/allowed.txt"], job="rewrite",
             edit=("scope/allowed.txt", "Verified 19 boards.\n"))
        gate("no-measure-output", "measure receipt", allowed=[], cap=0, job="measure")
        gate("genuine-quote", allowed=[], cap=0, job="find",
             report=[dict(path="scope/allowed.txt", line=1, quote="Verified 17 boards.")])
        gate("accepted-edit", allowed=["scope/allowed.txt"],
             edit=("scope/allowed.txt", "Verified 19 boards.\n"),
             checks=[[sys.executable, "-c", "print('planted passing command')"]])

        (repo / "unexpected").write_text("untracked")
        run(sys.executable, "-B", GATE, "--card", root / "card.json", "--base", base, ok=2)
        (repo / "unexpected").unlink()
        print("untracked files: rejected")
        write_json("other-card.json", card("overlap", ["scope/allowed.txt"]))
        out = run(sys.executable, "-B", GATE, "--lint", root / "card.json", root / "other-card.json", ok=1)
        assert "wave path overlap" in out, out
        print("wave path overlap: rejected")
        print(run(sys.executable, "-B", GATE, "--audit-ledger", "--ledger", root / "ledger.md"))
        write("empty.md", "")
        print(run(sys.executable, "-B", GATE, "--audit-ledger", "--ledger", root / "empty.md", ok=1))


if __name__ == "__main__":
    main()

