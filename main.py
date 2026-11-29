"""Entry program for the 29 November 2026 news-image bounty.

Copies the pre-rendered newspaper image (entry.png) into the grader's
output directory. Pure standard library; no network, no extra files.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    src_size = os.path.getsize(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size != src_size:
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print("wrote {} {} bytes".format(dst, size), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
