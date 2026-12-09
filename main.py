"""Best Excuse Wins entry: writes one excuse line to /output/entry.txt."""

import os

EXCUSE = (
    "The work was done on time; it just spent the night in my drafts "
    "folder, rehearsing how to ask for an extension."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
