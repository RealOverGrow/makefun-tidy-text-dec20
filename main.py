import os

LINE = (
    "Snooze five. At 11:47 you set me for 6:00, laid out shoes, "
    "swore to Maya. I've texted her 'blanket won' and moved across the room."
)


def main():
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
