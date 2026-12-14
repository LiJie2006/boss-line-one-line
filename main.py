"""One line to your boss that you'd never actually send.

The program prints the line and stores it as entry.txt under
MAKEFUN_OUTPUT_DIR (falling back to /output). Nothing else:
deterministic output, identical on every run.
"""

import os

UNSENT = (
    "Per my last email — which I know you didn't read — the "
    'deadline was yesterday, but sure, let\'s call it "urgent" today.'
)


def draft() -> None:
    # Drafted, never sent — but written to file and stdout alike.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(UNSENT)
    print(UNSENT)


if __name__ == "__main__":
    draft()
