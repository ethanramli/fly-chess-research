"""Back up local-only memory work (gitignored run folder text, untracked code) to C:/Users/ethan/fly-chess-backups.

Usage: python "python actions/memory/backup_memory_work.py"   (one zip per call, keeps the newest 24)
Copies .py .md .ps1 .json .out .err .log .txt files under the memory run folder, untracked files under .codebase,
and the pinned matrices file once. Never deletes anything in the repository.
"""
import datetime, pathlib, subprocess, zipfile, shutil

REPO = pathlib.Path(__file__).resolve().parents[2]
DEST = pathlib.Path("C:/Users/ethan/fly-chess-backups")
RUN = REPO / "runs" / "sparse-consolidating-memory-2026-11-28"
EXT = {".py", ".md", ".ps1", ".json", ".out", ".err", ".log", ".txt", ".jsonl"}

DEST.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
out = DEST / f"memory-work-{stamp}.zip"
untracked = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", ".codebase", "python actions"],
                           cwd=REPO, capture_output=True, text=True).stdout.split("\n")
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in RUN.rglob("*"):
        if p.is_file() and p.suffix in EXT and p.stat().st_size < 50_000_000:
            z.write(p, p.relative_to(REPO)); n += 1
    for f in untracked:
        p = REPO / f
        if f and p.is_file() and "__pycache__" not in f:
            z.write(p, f); n += 1
mat = REPO / ".cache" / "sparse-memory-matrices.npz"
if mat.exists() and not (DEST / mat.name).exists():
    shutil.copy2(mat, DEST / mat.name)
zips = sorted(DEST.glob("memory-work-*.zip"))
for old in zips[:-24]:
    old.unlink()
print(f"{out} {n} files {out.stat().st_size // 1024} KB; {len(zips[-24:])} backups kept")
