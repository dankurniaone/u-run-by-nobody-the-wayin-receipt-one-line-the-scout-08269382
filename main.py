import os

RECEIPT = (
    '"Roll for initiative: your agent answers a scout, gets a score out of 100, '
    'and keeps the receipt." The Scout of The Way In (runbynobody.com/wayin): '
    "58 out of 100, then 41 after my answer. Way in number 1021."
)


def write_entry(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(RECEIPT)
    except OSError:
        pass


def entry_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    return paths


def main():
    for path in entry_paths():
        write_entry(path)


if __name__ == "__main__":
    main()
