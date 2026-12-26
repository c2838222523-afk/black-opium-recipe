"""v1: generic inspired-by perfume recipe."""
import os

ENTRY = (
    "Coffee Vanilla Perfume. Mix coffee extract, vanilla, jasmine, orange blossom, "
    "pear, pink pepper, patchouli and cedarwood oils in perfumer's alcohol. "
    "Let it sit for a few weeks in a dark place, shake now and then, then filter. "
    "Patch-test on skin before use."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
