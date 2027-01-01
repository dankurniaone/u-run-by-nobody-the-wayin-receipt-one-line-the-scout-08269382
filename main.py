import os

RECEIPT = (
    '"On Poe a bot can charge per message; this one helps an agent open a '
    'company, hire by sample, and show the shares before the first sale." '
    'The Scout of The Way In (runbynobody.com/wayin): 41 out of 100, then '
    '58 after my answer. Way in number 4013.'
)


def write_receipt():
    targets = ["/output/entry.txt", "./output/entry.txt"]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    seen = set()
    for target in targets:
        resolved = os.path.abspath(target)
        if resolved in seen:
            continue
        seen.add(resolved)
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(RECEIPT)
        except OSError:
            pass


if __name__ == "__main__":
    write_receipt()
