#!/usr/bin/env python3
"""DemoRoast — Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set).

The roast aims at the hype itself: a demo culture in which the staged
presentation counts as the entire product. One sentence, one sharp turn of
thought, no setup that needs a second line to pay off.
"""

import os
import sys

# The entry: a single sentence, 55 characters, well under the 160 cap.
ROAST = "The demo was flawless because the demo was the product."


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(f"Wrote {len(ROAST)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
