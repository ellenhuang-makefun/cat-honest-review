import os

ENTRY_PARTS = [
    "Five stars for his ",
    "dryer-warm laundry; ",
    "minus four for folding ",
    "my bed with me still in it.",
]


def entry_text():
    return "".join(ENTRY_PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = entry_text()
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
