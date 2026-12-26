"""One-Line Recipe for the Perfect Bowl of Ramen.

Entry for make.fun bounty
u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.

The recipe is built to be repeatable by a judge in one breath: a timed
noodle cook, a named broth, a swirled egg for body, then a fresh finish.
Every ingredient earns its place and nothing needs a specialty shop run.
"""

from pathlib import Path

ENTRY = (
    "Boil instant noodles 3 minutes in soy-miso broth with garlic, ginger "
    "and chili oil, swirl in a beaten egg and frozen peas, then top with "
    "spring onion, sesame oil and lime."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
# Beats the brief rewards: a concrete timing, the broth, the egg trick,
# and a fresh garnish to close.
BEATS = ("3 minutes", "soy-miso", "egg", "spring onion")


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"entry lost its {beat!r} beat")
    if "http" in text.lower() or "#" in text:
        raise ValueError("no URLs or hashtags")
    if "  " in text:
        raise ValueError("no double spaces")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if not text[0].isupper():
        raise ValueError("entry should open with a capital letter")
    # The garnish must come after the cook, not before it.
    if text.index("spring onion") < text.index("3 minutes"):
        raise ValueError("finish should follow the timed cook")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"ramen ready ({len(final)}/200 chars): {final}")


if __name__ == "__main__":
    main()
