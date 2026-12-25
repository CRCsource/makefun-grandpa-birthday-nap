"""Entry: grandpa napping through his surprise birthday, family frozen mid-shout.
Writes the bundled 1024x1024 JPEG to /output/entry.png for the judge gate."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
DST = "/output/entry.png"


def main() -> None:
    # Fail loudly with a clear message if the bundled image is missing, instead of a bare traceback.
    if not os.path.isfile(SRC):
        raise SystemExit(f"bundled entry image not found: {SRC}")
    assert os.path.getsize(SRC) <= 1_048_576, "image over 1 MiB gate"
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy landed intact so a truncated write is caught before judging.
    assert os.path.getsize(DST) == os.path.getsize(SRC), "output size mismatch after copy"
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
