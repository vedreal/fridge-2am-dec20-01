"""What the Fridge Grumbles at 2 AM: one complaint, written to /output/entry.txt."""

LINE = (
    "2 AM: you stare into my light, then blame March's leftover curry "
    "for still being here. I keep things cold, not immortal."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 139 characters, not only white space.
    assert 1 <= len(LINE) <= 139 and LINE.strip()
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
