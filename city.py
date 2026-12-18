"""Print a city-specific creative brief using only the Python standard library."""
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("city", type=str.strip)
    parser.add_argument("--music", choices=["custom", "got", "compose"], default="got")
    args = parser.parse_args()
    if not args.city or not args.city.isprintable():
        parser.error("Supply a city name on one line")
    music = {"compose": "Compose an original score following AUDIO.md", "custom": "User-selected cleared recording", "got": "Game of Thrones main title (user-supplied local recording)"}
    template = Path(__file__).with_name("PROMPT.md").read_text(encoding="utf-8")
    body = template.split("## Copy from here", 1)[1].strip()
    print(body.replace("[SOUNDTRACK]", music[args.music]).replace("[CITY]", args.city))

if __name__ == "__main__":
    main()
