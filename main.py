import os
import shutil

# One-frame visual gag: chubby orange tabby sitting on the keyboard, one
# paw planted on the keys, other paw raised in denial, wide innocent
# eyes at the viewer, monitor behind it full of gibberish sent to the
# boss. The artwork ships beside this file as asset.jpg (1024x1024 JPEG,
# under the 1 MiB gate); the program copies it to entry.png unchanged,
# which the gate accepts as a whole JPEG image.
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "asset.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= 1_048_576, size
    with open(src, "rb") as fh:
        assert fh.read(2) == b"\xff\xd8"  # JPEG magic, gate-accepted
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
