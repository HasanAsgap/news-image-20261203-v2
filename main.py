"""Copy the day's news image to the output directory."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve_out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
