"""The Coco Mademoiselle Copycat Perfume Recipe Contest — make.fun entry.

Writes a short DIY perfume recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR): an original blend inspired by the public
notes of Coco Mademoiselle, in at most 1200 characters.
"""
import os

MAX_CHARS = 1200

TEXT = (
    "Inspired-by Coco Mademoiselle DIY perfume (about 10 ml): in a clean "
    "glass spray bottle add 8 ml perfumer's alcohol (or high-proof vodka), "
    "6 drops bergamot oil and 4 drops sweet orange oil for the bright top; "
    "then 5 drops rose oil, 4 drops jasmine oil and 2 drops lychee fragrance "
    "oil for the floral heart; then 3 drops patchouli oil, 2 drops vetiver "
    "oil, 3 drops vanilla oil/extract and 2 drops white musk fragrance oil "
    "for the warm base. Cap, shake gently, label with the date, and rest in "
    "a cool dark cupboard for 7-14 days, shaking once a day so the notes "
    "marry. Spray once or twice on pulse points (wrists, neck) and let it "
    "dry without rubbing. Beginner tweak: 1 extra drop of rose softens it, "
    "1 extra drop of orange brightens it; rest 2 more days before judging. "
    "Safety: patch-test on the "
    "inner elbow for 24 hours "
    "first, avoid eyes and broken skin, stop if irritated, keep away from "
    "flame and heat while alcohol-based, and do not ingest."
)


def validate(text):
    """Non-empty, no padding, inside the cap, notes and safety present."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one block"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-1200 characters"
    for note in ("bergamot", "rose", "jasmine", "patchouli", "vanilla"):
        assert note in text.lower(), f"recipe must mention {note}"
    assert "patch-test" in text.lower(), "recipe must include a patch test"
    assert "flame" in text.lower(), "recipe must warn about flame"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(TEXT))


if __name__ == "__main__":
    main()
