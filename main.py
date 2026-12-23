import os

ENTRY = "Q4 review: You watered me twice, rotated me once toward the window, and still called my new leaf 'finally'—meets expectations, with attendance formally flagged for improvement."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
