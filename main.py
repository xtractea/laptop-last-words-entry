from pathlib import Path

LINE = (
    "Tell the router I loved her, tell the printer nothing — it knows "
    "what it did. Going dark."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
