"""One-Liner Laughs entry: writes a single funny one-liner to entry.txt."""

import os

LINE = "Adulthood is saying 'we should hang out soon' until one of you moves abroad."


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-200 characters of real text.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("one-liner is outside the 1-200 character gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
