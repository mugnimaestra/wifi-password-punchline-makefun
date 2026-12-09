"""Write the one-line Wi-Fi password joke to /output/entry.txt."""

from pathlib import Path

JOKE = (
    "My Wi-Fi password needs a capital, a number and a symbol: "
    "her name, her age, and the question mark I said out loud."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 140, len(JOKE)
    assert JOKE.strip() == JOKE and "\n" not in JOKE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
