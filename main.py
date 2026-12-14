# The Honest Excuse — one specific, believable honest excuse, single line.
# Writes the judged line to /output/entry.txt, falling back to a local
# output/ folder when /output is not writable, so it also runs in a
# plain local checkout. No network, no input, no randomness.
import os

# Composed the reply in the shower, never sent it, and memory
# honestly filed it as done — specific, checkable, non-cliche.
LINE = (
    "I read your message at 9:04, rehearsed three replies in the shower, "
    "and by the time I dried off I genuinely believed I had sent the kindest one."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(out)


if __name__ == "__main__":
    main()
