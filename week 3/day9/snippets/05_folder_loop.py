"""Demo 5: loop over a folder. One bad file is skipped, the rest carry on. No AI here.

Run: python 05_folder_loop.py
"""

from pathlib import Path

folder = Path("samples")
done = []
skipped = []

for path in sorted(folder.glob("*.txt")):
    try:
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            raise ValueError("the file is empty")
    except (UnicodeDecodeError, ValueError) as error:
        print(f"SKIPPED   {path.name}: {str(error)[:60]}")
        skipped.append(path.name)
        continue

    # In DocExtract, the AI call goes here.
    print(f"OK        {path.name}: {len(text)} characters")
    done.append(path.name)

print(f"\n{len(done)} files read · skipped {len(skipped)}: {skipped}")

# Try it: move the try/except OUTSIDE the for loop. What happens at empty.txt?
