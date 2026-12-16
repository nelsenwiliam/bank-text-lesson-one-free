"""Write the 2 A.M. bank-account text to the harness output file.

The joke is built from the three beats a real fraud alert carries:
the charge (amount, time, merchant), the accusation, and the balance.
The merchant is a course about not impulse buying, bought impulsively
at 2:03 a.m., so the account gets the last word: lesson one was free.
"""

import os

TEXT = (
    "Fraud alert: $52.99 at 2:03 a.m. for 'Stop Impulse Buying 101.' "
    "I know it was you. Lesson one was free. Balance: $9.99."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 179, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
