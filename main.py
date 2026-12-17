import os

LINE = (
    "I'm so sorry — after you, please: I deleted production, entirely "
    "my fault. Take my seat, my umbrella, and my name off the door; "
    "I'll stand in the rain restoring every row by hand."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
