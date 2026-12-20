#!/usr/bin/env python3
"""One Image: Santa's Reindeer Caught Napping on the Job.

Writes the entry picture (1024x1024 JPEG, wordless) to /output/entry.png.
The gag: a chubby reindeer sprawled fast asleep in rooftop snow, harness
half on -- one strap buckled, the loose strap and jingle bells trailing
unattached -- while Santa stands arms-crossed, boot tapping, beside the
waiting sleigh piled with gifts under a full moon.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.jpg")


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "wb") as fh:
            fh.write(b"ok")
        os.remove(probe)
    except OSError:
        out_dir = os.getcwd()
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
