#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe to entry.txt.

Standard library only, offline and deterministic. The output directory
defaults to /output and can be overridden with MAKEFUN_OUTPUT_DIR for
local testing.
"""

import os
import stat

ENTRY = """Velvet Cafe Simmer Pot

Ingredients: 500 ml water; 30 g (3 tbsp) whole coffee beans, cracked; 1 vanilla pod, split/scraped; 1 tbsp (12 g) brown sugar; 1 tsp cocoa; 1/2 cinnamon stick; 1 wide orange-zest strip.

1. Toast beans in a dry pan over medium heat, 60 seconds, until glossy/fragrant, not smoking.
2. Add everything else, pod and seeds included; bring just to a simmer, never a rolling boil.
3. Lowest simmer, uncovered, 20-30 minutes; top up with hot water. Cool, refrigerate, and re-simmer once the next day.

Scent: warm espresso softened by creamy vanilla, cocoa and caramel, lifted by orange — a quiet luxury cafe. Room scent only; do not drink or apply to skin. Never leave simmering unattended.
"""


def main() -> None:
    # MAKEFUN_OUTPUT_DIR lets the grader (and local tests) redirect output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY.strip() + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
