#!/usr/bin/env python3
"""Copy generated campaign feeds to their former category feed paths."""

import argparse
from pathlib import Path
from shutil import copyfile


def main():
    """Publish feed copies to the specified Hugo output directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Hugo output directory")
    root = parser.parse_args().directory

    for slug in ("twelve-duchies", "forbidden-lankhmar", "mountaintop-isolation"):
        source = root / "campaigns" / slug / "index.xml"
        destination = root / "categories" / slug / "index.xml"
        destination.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source, destination)


if __name__ == "__main__":
    main()
