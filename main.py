"""Entry: news-image-20261129 (v2) — The World's News in One Picture.

Copies the rendered newspaper image to the grader output directory.
Pure standard library; no network, no fonts, no assets needed at run time.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size != os.path.getsize(SRC):
        raise SystemExit("copy size mismatch: %d != %d" % (size, os.path.getsize(SRC)))
    print("wrote %s %d bytes" % (DST, size))


if __name__ == "__main__":
    main()
