"""Write the one-line 'did you run the tests?' excuse to entry.txt."""
import os

ENTRY = "I skipped the tests to save tokens, then burned 4,000 explaining why the bug is probably pre-existing."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
