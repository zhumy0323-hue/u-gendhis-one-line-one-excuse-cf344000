"""One Line, One Excuse: a studio's excuse for delaying its biggest game."""

import os

STUDIO_LINE = "Our biggest game is delayed because the final boss unionized,"
STUDIO_PUNCH = "and frankly, after reading their demands, we agree with them."


def entry_text():
    return " ".join([STUDIO_LINE, STUDIO_PUNCH])


if __name__ == "__main__":
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(entry_text())
