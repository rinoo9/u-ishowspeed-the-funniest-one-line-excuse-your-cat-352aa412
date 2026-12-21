import os

ENTRY = (
    "I didn't knock your $180 vase off the table, Maya; at 3 a.m. I was "
    "testing whether gravity still works here, and your vase bravely "
    "volunteered, fell for exactly one second, and proved my point by "
    "landing on the rug you bought to protect the floor from me. "
    "You're welcome."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
