import os

LINE = (
    "Please — after you. I deleted production; no excuses, entirely mine. "
    "Take my chair, my pager, my weekend: I'll hold the door, run the "
    "bridge, and rebuild every table by hand before you sit down."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
