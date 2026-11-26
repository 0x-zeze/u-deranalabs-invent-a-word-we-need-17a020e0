from pathlib import Path

ENTRY = "Tabnesia (n.): opening a browser tab and instantly forgetting what you meant to look up."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY.encode("utf-8")) <= 140
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
