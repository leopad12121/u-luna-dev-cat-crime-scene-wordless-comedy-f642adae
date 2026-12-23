#!/usr/bin/env python3
"""Write the cat crime-scene picture to /output/entry.png.

The picture (cat.png, beside this file) is a wordless comic scene: a
tabby sits bolt upright and proud beside an overturned terracotta
flowerpot, soil spilled in a fan, the plant tipped out roots-up, one
front paw still frozen in mid-air, huge innocent eyes locked on the
viewer. No caption, no lettering, no speech bubble. None is needed:
the frozen paw and the stare carry the whole joke.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"cat.png not found beside main.py: {source}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
