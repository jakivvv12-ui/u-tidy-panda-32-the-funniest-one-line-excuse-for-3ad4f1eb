import os

TEXT = (
    "He's not in my shoe; he's squatting in a warm, foot-shaped apartment "
    "that already smells like he owns me."
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 159, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
