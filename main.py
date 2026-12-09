import os
from pathlib import Path

LINE = (
    "Thanks for writing — I'm out of office until Monday, and my inbox has "
    "happily followed suit; I'll reply when I return, but please text me "
    "if it's urgent."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
