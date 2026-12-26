"""v2: replaced the generic v1 sketch with a bench-ready formula.

Why: the brief is judged on plausible proportions and the bitter-coffee /
vanilla balance, so v2 names professional materials (CO2 extracts, absolutes,
ethyl vanillin), gives exact grams per ingredient in top/heart/base layers
summing to a 10g concentrate in 40g perfumer's ethanol, orders the mixing
(base, then heart, then top), and specifies maceration, chilling, filtering,
curing and patch-test safety -- all inside the 1000-character gate.
"""
import os

ENTRY = (
    "Bitter First, Vanilla After (10g concentrate + 40g perfumer's ethanol). "
    "Top: pear ester 0.30g, pink pepper CO2 0.20g, orange blossom absolute 0.60g. "
    "Heart: jasmine absolute 1.10g, coffee CO2 extract 1.60g. "
    "Base: vanilla absolute 2.40g, ethyl vanillin 0.80g, patchouli oil (light) 1.20g, "
    "Virginia cedarwood 1.80g. "
    "Dissolve ethyl vanillin in warm ethanol; add base, then heart, then top; "
    "rest 48h, shake daily. Macerate 4 weeks dark and cool, chill 24h, filter, "
    "cure 1 more week. The coffee stays bitter against vanilla, never milky. "
    "Patch-test diluted on inner elbow 24h; avoid broken skin, eyes, pregnancy; "
    "flammable, keep from flame."
)

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
