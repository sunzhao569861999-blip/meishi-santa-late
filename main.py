import os

# Revised: doorstep delivery, three quick beats, one laugh.

LINE = ("Sorry I'm late — the reindeer unionised, the sleigh needed a "
        "software update, and your chimney was listed as 'unit 4B, good luck'.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
