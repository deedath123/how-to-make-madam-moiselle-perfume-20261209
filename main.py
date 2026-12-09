"""make.fun entry: How to Make Madam Moiselle Perfume.

Writes one DIY perfume recipe (1-280 chars, all 14 public notes,
proportions, maceration steps, safety note) to /output/entry.txt.
Stdlib only.
"""

import os
import shutil

ENTRY = (
    "DIY Madam Moiselle: 30ml alcohol, orange 3, mandarin 2, bergamot 2, "
    "orange blossom 2; Turkish rose 3, jasmine 2, ylang ylang 2, mimosa 1; "
    "patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1 "
    "drops. Macerate 4w, shake daily, filter. Patch-test; never use undiluted."
)

NOTES = (
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "Turkish rose",
    "jasmine",
    "ylang ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
)


def main() -> None:
    # Gate assertions on the evaluated entry value itself.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of 1-280"
    assert ENTRY.strip(), "entry is only whitespace"
    lowered = ENTRY.lower()
    missing = [note for note in NOTES if note.lower() not in lowered]
    assert not missing, f"missing notes: {missing}"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
