from pathlib import Path


def show_file(filename: str) -> None:
    content = Path(filename).read_text(encoding="utf-8")
    print(content, end="")
