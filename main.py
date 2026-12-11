"""Entry for make.fun bounty:
"Restart Required to Update: The Honest One-Line Popup"
(u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt.
"""

import os

ENTRY = (
    "Restart required to install updates. The 40 tabs you swore you'd read, "
    "the spreadsheet you haven't saved since Tuesday, and 3-hour flow state "
    "are about to die. Updates can't wait. Your deadline can."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
