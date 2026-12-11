import os

TEXT = (
    "500g mushrooms, 200ml cream, 2 garlic cloves: sear dry, undisturbed, "
    "till mahogany; add garlic, reduce cream to a gloss — steakhouse sauce, "
    "no steak required."
)


def write_entry():
    """Write the one-line recipe to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    return entry_path


def main():
    write_entry()
    print(TEXT)


if __name__ == "__main__":
    main()
