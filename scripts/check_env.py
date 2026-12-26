"""Check filenames only. Never read or log local settings."""

import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path


def check(names):
    for path in names:
        name = Path(path).name.casefold()
        if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
            raise SystemExit("Local environment files must stay out of Git and packages")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        tracked = subprocess.check_output(["git", "ls-files", "-z"])
        check(tracked.decode(errors="surrogateescape").split("\0"))
    else:
        dist = Path(sys.argv[1])
        [wheel] = dist.glob("*.whl")
        [sdist] = dist.glob("*.tar.gz")
        with zipfile.ZipFile(wheel) as archive:
            check(archive.namelist())
        with tarfile.open(sdist) as archive:
            check(archive.getnames())
