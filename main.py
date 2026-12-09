"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one Wi-Fi-password punchline to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

LINE = "I changed the Wi-Fi password every week for security. Now the only person locked out of my network is me."


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    # The judge compares one-liners: a newline would split the joke, so
    # refuse to write anything that is not exactly one line.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
