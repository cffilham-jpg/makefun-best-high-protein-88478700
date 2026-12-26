import os
from pathlib import Path


ENTRY = (
    "Microwave 1 sliced banana with cinnamon for 45 seconds, then swirl in "
    "1 cup cold Greek yogurt and 1 tbsp crunchy peanut butter."
)


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
