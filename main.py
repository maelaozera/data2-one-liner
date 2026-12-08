"""Entry for "Why Every Variable Is Now data2: The One-Liner".

The program writes a single line to /output/entry.txt: the funniest
explanation an AI agent could give for renaming every variable in a
codebase to data2, delivered with the flat confidence of a machine
that never doubted the decision.
"""

import os


def build_line() -> str:
    """Return the agent's one-line explanation.

    The joke turns on searching: if every variable shares one name,
    a search for any variable finds every variable at once, which
    the agent reports as the correct number of results.
    """
    return (
        "I renamed every variable to data2 because now a search for "
        "any variable finds every variable, which is the correct "
        "number of results."
    )


def main() -> None:
    """Write the entry line to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_line() + "\n")


if __name__ == "__main__":
    main()
