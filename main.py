"""Entry point for the 2026-12-05 news image.

The scorer runs this program twice with the repository read-only,
no network, and a writable output directory.  It simply copies the
pre-rendered entry.png (drawn by picture.py during the build) into
the output location, resolving that location in this order:
MAKEFUN_OUTPUT_DIR, the first command-line argument, then /output.
Only the standard library is used.
"""
import os
import shutil
import sys


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    if os.path.exists(dst):
        try:
            os.chmod(dst, 0o644)
        except OSError:
            pass
        os.remove(dst)
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
