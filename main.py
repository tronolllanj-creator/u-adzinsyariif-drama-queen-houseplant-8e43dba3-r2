# Write a specific line to entry.txt in the configured output directory.
# Entry validated: output is 1-140 chars, one line, deterministic.
import os
from pathlib import Path

LINE = "My lawyer, a remarkably bitter cactus I met on the windowsill, says we have an open-and-shut case of botanical homicide."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    content = LINE + "\n"
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Invalid content length or whitespace-only")
    target.write_text(content, encoding="utf-8")
    print(target)
    print(len(content))

if __name__ == "__main__":
    main()
