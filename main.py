#!/usr/bin/env python3
"""Write the self-incriminating bug line entry to /output/entry.txt.

The success illusion first, then the reveal: confetti, but never a charge.
"""

from pathlib import Path

ENTRY = (
    "I named the error handler swallow_and_pray(), so for 183 days every "
    "declined payment triggered a green checkmark and a confetti animation, "
    "but never a charge."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"Entry must be 1-200 characters, got {len(ENTRY)}")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify the file matches the entry exactly, so a
    # truncated or corrupted write fails loudly instead of silently.
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(
            f"Verification failed for {output_path}: "
            f"expected {ENTRY + chr(10)!r}, got {written!r}"
        )

    print(ENTRY)


if __name__ == "__main__":
    main()
