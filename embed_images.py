"""
embed_images.py
Reads index.html, base64-encodes every image referenced in the plant data,
replaces the src paths with inline data URLs, and writes index.html back out.
Run from the yard/ directory:  python embed_images.py
"""

import base64
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH  = os.path.join(SCRIPT_DIR, "index.html")
IMG_DIR    = os.path.join(SCRIPT_DIR, "assets", "images")

MIME = {
    "jpg":  "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "png":  "image/png",
    "gif":  "image/gif",
}

def encode(rel_path: str) -> str | None:
    """Return a data URL for a relative image path, or None if file is missing."""
    abs_path = os.path.join(SCRIPT_DIR, rel_path.replace("/", os.sep))
    if not os.path.isfile(abs_path):
        print(f"  ⚠  MISSING: {rel_path}")
        return None
    ext = rel_path.rsplit(".", 1)[-1].lower()
    mime = MIME.get(ext, "image/jpeg")
    with open(abs_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    kb = os.path.getsize(abs_path) / 1024
    print(f"  ✓  {os.path.basename(abs_path)}  ({kb:.1f} KB  →  {len(b64) / 1024:.1f} KB b64)")
    return f"data:{mime};base64,{b64}"


def main():
    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # Match img: 'assets/images/...' or img: "assets/images/..."
    pattern = r"""(img:\s*['"])(assets/images/[^'"]+)(['"])"""

    replacements = 0

    def replacer(m: re.Match) -> str:
        nonlocal replacements
        prefix, rel_path, suffix = m.group(1), m.group(2), m.group(3)
        data_url = encode(rel_path)
        if data_url is None:
            return m.group(0)  # leave unchanged if file missing
        replacements += 1
        return f"{prefix}{data_url}{suffix}"

    print(f"Embedding images into {HTML_PATH} …\n")
    new_html = re.sub(pattern, replacer, html)

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"\nDone — {replacements} image(s) embedded. index.html is now fully self-contained.")


if __name__ == "__main__":
    main()
