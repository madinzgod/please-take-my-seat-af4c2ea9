import os

LINE = (
    "Thank you for trusting me with production, and I'm so sorry: "
    "I deleted it, entirely my fault. Please take my seat, my umbrella, "
    "and my name off the door — I'll restore every row by hand."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
