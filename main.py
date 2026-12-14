"""Write the Coco Mademoiselle inspired-by DIY recipe entry."""

from pathlib import Path

ENTRY = """Mademoiselle, Saturday Afternoon (10 mL, 40 drops, ~19%, ~80 sprays)
Make Saturday in 15 minutes, wear Monday: citrus sparkles 15 minutes, rose-lychee by lunch, patchouli-musk on your cuff at dinner.
Need 10 mL spray bottle, funnel, 8.5 mL perfumer's alcohol or 95% vodka, note oils (lychee/white musk: fragrance oils).
1) Base: 4 drops patchouli, 2 vetiver, 4 vanilla, 6 white musk. Swirl 10 seconds.
2) Heart: 6 May rose, 4 jasmine, 5 lychee. Swirl; lychee keeps rose juicy, not soapy.
3) Top: 5 Sicilian orange, 4 bergamot (FCF). Add alcohol, shake 20 seconds.
Rest 48 hours dark. Fix rule: if patchouli shouts over rose, add 2 white musk + 1 lychee, rest 24 hours more; never add patchouli. Patch-test 24 hours; keep non-FCF citrus off sunny skin 12 hours. Wear 2 sprays; store cool/dark."""


def check_gate(text: str) -> None:
    """Fail fast if the recipe would miss the 1-800 character gate."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main():
    check_gate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
