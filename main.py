import os

TEXT = (
    "3 PM report card, owner: mug empty since 11:40, "
    "effort C, coffee F, refill raises grade."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty" in text and "refill" in text
    assert "report card" in text and "11:40" in text and "coffee F" in text
    assert text.endswith("raises grade.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
