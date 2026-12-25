"""Entrypoint: write the shipped golf card to /output/entry.png."""
import os
import pathlib
import shutil

ROOT = pathlib.Path(__file__).parent


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
