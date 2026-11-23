"""Prove each overnight repository check notices a planted regression."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

SCRIPTS = Path(__file__).resolve().parent


def main():
    with TemporaryDirectory(prefix="fly-overnight-checks-") as directory:
        repo = Path(directory)

        def run(*command, code=0):
            result = subprocess.run(command, cwd=repo, capture_output=True, text=True, encoding="utf-8")
            if result.returncode != code:
                raise AssertionError((command, result.returncode, result.stdout, result.stderr))
            return result.stdout.strip()

        def write(name, text):
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

        def commit():
            run("git", "add", ".")
            run("git", "commit", "-qm", "Fixture")

        run("git", "init", "-qb", "main")
        run("git", "config", "user.name", "Fixture")
        run("git", "config", "user.email", "fixture@example.invalid")
        run("git", "config", "commit.gpgsign", "false")
        status = "documentation/current-status.md"
        note = "documentation/next-checkpoint.md"
        encoder = ".codebase/src/chess-input/example.mjs"
        retired = ".github/scripts/retired-input-encoders.json"
        write(status, "The work waits for a decision.\n")
        write(note, "# Old record\n\nFirst old line.\n\nOld label P1 stays here.\n")
        write(encoder, "export default 0;\n")
        write(retired, f'["{encoder}"]\n')
        commit()

        def check(script, code=0, expected=None):
            result = run(sys.executable, "-B", SCRIPTS / script, "--base", "main", code=code)
            if expected:
                assert expected in result, result
            print(result)

        run("git", "switch", "-qc", "candidate")
        write(note, "# Old record\n\nFirst old line edited.\n\nOld label P1 stays here.\n")
        commit()
        check("check-docs.py")
        write(note, "# New record\n\nNew label P2 and LAUNCH OK.\n")
        commit()
        check("check-docs.py", 1, "P2, LAUNCH OK")
        run("git", "checkout", "-qB", "candidate", "main")
        write(status, ("word " * 401) + "\n")
        commit()
        check("check-docs.py", 1, "found 401")
        run("git", "checkout", "-qB", "candidate", "main")
        write("research/data/example-registration.json", "{}\n")
        commit()
        check("check-docs.py", 1, "older than run registration")
        (repo / "research/data/example-registration.json").unlink()
        commit()
        result = run(sys.executable, "-B", SCRIPTS / "check-docs.py", "--base", "HEAD", code=1)
        assert "older than run registration" in result, result
        print(result)
        write(status, "The registration is waiting for approval.\n")
        commit()
        check("check-docs.py")
        write("research/reports/fake/planted.log", "Disposable fixture only.\n")
        commit()
        check("check-docs.py", 1, "new report log")
        run("git", "checkout", "-qB", "candidate", "main")
        write(note, "# Still current\n")
        write("documentation/next-checkpoint-history-fixture.md", "Old label P1 stays here.\n")
        commit()
        check("check-docs.py")
        write("documentation/next-checkpoint-history-fixture.md", "Old label P1 stays here.\nNew P2.\n")
        commit()
        check("check-docs.py", 1, "instead of P2")
        run("git", "checkout", "-qB", "candidate", "main")
        write(".codebase/src/example.mjs", "// import './chess-input/example.mjs';\nexport default 1;\n")
        commit()
        check("check-retired-encoder-imports.py")
        write(".codebase/src/example.mjs", "import example from './chess-input/example.mjs';\nexport default example;\n")
        commit()
        check("check-retired-encoder-imports.py", 1, f"retired encoder {encoder}")
        write(".codebase/src/example.mjs", "await import(/* pinned */ './chess-input/example.mjs?mode=test#x');\n")
        commit()
        check("check-retired-encoder-imports.py", 1, f"retired encoder {encoder}")
        write(retired, "[]\n")
        commit()
        check("check-retired-encoder-imports.py")


if __name__ == "__main__":
    main()
