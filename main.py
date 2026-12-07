import os
from pathlib import Path


def load_entry():
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    return entry_path.read_bytes()


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main():
    data = load_entry()
    if not data.strip():
        raise ValueError("entry.txt is empty")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


if __name__ == "__main__":
    main()
