"""Some late excuses collapse under questioning; this one negotiates.

A missing shoe, a kitchen appliance used as a vault, and a
small hostage-taker with one clear demand turn an ordinary
delay into a tiny diplomatic incident.
"""

import os

LINE = "Sorry I'm late, Mrs. Chen's toddler hid my left shoe in the rice cooker and would only negotiate for a banana."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    # The banana is non-negotiable; toddlers drive hard bargains.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
