import os
import re

"""
Force-busts browser cache for leaf SVGs by adding/updating ?v=2 version query string.
This makes sure the browser reloads the fresh orange SVG and forgets the cached green one.
"""

html_dir = "html"
count = 0

for root, _, files in os.walk(html_dir):
    for f in files:
        if not f.endswith('.html'):
            continue
        filepath = os.path.join(root, f)
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as fh:
            content = fh.read()

        # Remove any existing version query on leaf SVGs first, then add fresh ?v=2
        new_content = re.sub(
            r'((?:primary|secondary)-leaf\.svg)(?:\?v=[^\'"]*)?',
            r'\1?v=2',
            content
        )

        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as fh:
                fh.write(new_content)
            print(f"Updated: {filepath}")
            count += 1

print(f"\nDone! Updated {count} files.")
