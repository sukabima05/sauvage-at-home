import os

TEXT = (
    "Sauvage-style home blend (inspired-by, not the original). "
    "For 10 mL concentrate: bergamot FCF oil 2.5 mL, lavender oil 1.8 mL, "
    "ambroxan 10% in DPG 3.0 mL, cedarwood 0.7 mL, vanilla oleoresin 0.6 mL, "
    "Sichuan pepper CO2 0.4 mL, star anise oil 0.3 mL, vetiver 0.3 mL, DPG 0.4 mL. "
    "Mix base first (ambroxan, vanilla, cedar, vetiver), then heart "
    "(lavender, pepper, anise), then bergamot; swirl gently. "
    "Rest the concentrate 7 days in a dark bottle. "
    "Dilute 2 mL concentrate into 8 mL perfumer's alcohol (20% parfum), "
    "shake, macerate 14 days, shaking daily the first week. "
    "Safety: patch-test on skin first, keep alcohol away from flame, "
    "ventilate while mixing, store cool and dark, keep off broken skin."
)
LIMIT = 1000


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    for note in ("bergamot", "Sichuan pepper", "lavender", "star anise", "ambroxan", "vanilla"):
        assert note in text, f"public note missing from the recipe: {note}"
    assert "patch-test" in text and "macerate 14 days" in text, "safety and maceration steps stay in"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
