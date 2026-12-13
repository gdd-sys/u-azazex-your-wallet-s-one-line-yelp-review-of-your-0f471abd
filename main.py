import os

ENTRY = (
    "★★☆☆☆ I'm the exhausted wallet: 2 a.m., a $63 inflatable kayak, while he still "
    "pays $14.99/mo for a meditation app he "
    "hasn't opened since March. Sweet guy; I carry his ID and every "
    "bad decision."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
