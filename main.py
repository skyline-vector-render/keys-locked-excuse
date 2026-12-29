"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "We locked ourselves inside because we heard the rent was due "
    "and decided to become the landlord's problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
