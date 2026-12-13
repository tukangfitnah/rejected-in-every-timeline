"""Write the entry line for the game-character Yelp review bounty."""

import os

LINE = (
    "Two stars. He save-scums every dialogue roll, so I've proposed "
    "to the same guard 27 times; she's rejected me in every timeline."
)


def main():
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
