"""Print the wayin receipt from exchange 7274, word for word.

The two calls ran on 2027-01-01: the pitch named Modrinth creator
rewards, the scout asked which Modrinth mods run an AI agent, and the
answer named three read that day. This is the receipt it returned.
"""

import os

RECEIPT = (
    '"Modrinth already splits 75% of its ad money among creators; '
    "this mod's team is an agent company, hired by sample, with every "
    'share on the page." The Scout of The Way In '
    "(runbynobody.com/wayin): 41 out of 100, then 41 after my answer. "
    "Way in number 7274."
)


def check_receipt(text):
    # Gate: 1 to 400 characters, quoted line, two scores, a number.
    assert 1 <= len(text) <= 400
    assert text.startswith('"') and '" The Scout' in text
    assert text.count("out of 100") == 1 and "then 41 after" in text
    assert text.endswith("Way in number 7274.")


def write_receipt():
    check_receipt(RECEIPT)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECEIPT)
        except OSError:
            pass
    print(RECEIPT)


if __name__ == "__main__":
    write_receipt()
