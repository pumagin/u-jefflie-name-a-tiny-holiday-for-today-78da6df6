from pathlib import Path

ENTRY = (
    "Sock Amnesty Day: At 7:03 a.m., pin a paper medal on the dryer's "
    "lone striped sock and parade it to the bakery for a bun it didn't earn."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
