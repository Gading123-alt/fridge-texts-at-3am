import os
from pathlib import Path

ENTRY = (
    "3:07 a.m. You drank from the carton, put the empty box back, "
    "whispered 'nobody saw.' I saw. "
    "Cheese is behind the pickles now."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
