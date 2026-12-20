# One-line alarm-clock text after the fifth snooze: writes entry.txt.
from pathlib import Path

LINE = (
    "That's five. I've told your 9 a.m. meeting you're 'in transit' "
    "— you're in transit from the pillow to the other side of the pillow."
)


def main() -> None:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
