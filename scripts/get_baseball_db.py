"""Download the Unit 3 baseball database next to the projects that use it.

Quarto runs this before every render (see _quarto.yml). It only downloads when a
file being rendered mentions the database and no complete copy sits next to it,
so the first Unit 3 render downloads it and later renders reuse it.

You can also run it by hand: uv run python scripts/get_baseball_db.py
"""

import os
import sys
import tempfile
import urllib.request
from pathlib import Path

# The course website's own Download link for the Unit 3 tasks.
URL = "https://byuidatascience.github.io/DS250-Course-Polars/Data/lahmansbaseballdb.sqlite"
NAME = "lahmansbaseballdb.sqlite"
SQLITE_HEADER = b"SQLite format 3\x00"


def is_complete(db: Path) -> bool:
    """A real database, not the empty file sqlite3.connect() leaves behind."""
    try:
        with db.open("rb") as f:
            return f.read(16) == SQLITE_HEADER
    except OSError:
        return False


def download(db: Path) -> None:
    print(f"Downloading the baseball database (about 63 MB) to {db} ...", flush=True)
    # Download to a temporary file in the same folder, then rename, so an
    # interrupted download never leaves a partial database behind.
    fd, tmp = tempfile.mkstemp(dir=db.parent, prefix=NAME, suffix=".part")
    try:
        with os.fdopen(fd, "wb") as out, urllib.request.urlopen(URL, timeout=60) as resp:
            expected = int(resp.headers.get("Content-Length", 0))
            size = 0
            while chunk := resp.read(1 << 20):
                out.write(chunk)
                size += len(chunk)
        if expected and size != expected:
            raise OSError(f"download stopped early ({size} of {expected} bytes)")
        if not is_complete(Path(tmp)):
            raise OSError("the downloaded file is not a SQLite database")
        os.chmod(tmp, 0o644)  # mkstemp makes it owner-only
        os.replace(tmp, db)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print("Done.", flush=True)


def folders_needing_db() -> set[Path]:
    """Folders of the files being rendered that open the database."""
    files = os.environ.get("QUARTO_PROJECT_INPUT_FILES")
    if files is None:  # run by hand
        return {Path(__file__).resolve().parent.parent / "projects" / "unit3"}
    folders = set()
    for line in files.splitlines():
        qmd = Path(line.strip())
        try:
            if line.strip() and NAME in qmd.read_text(encoding="utf-8"):
                folders.add(qmd.parent)
        except OSError:
            pass
    return folders


def main() -> int:
    for folder in folders_needing_db():
        db = folder / NAME
        if is_complete(db):
            continue
        try:
            download(db)
        except OSError as e:
            print(
                f"Couldn't download the baseball database: {e}\n"
                f"Check your internet connection and render again, or download it "
                f"from {URL} and save it as {db}",
                file=sys.stderr,
            )
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
