import os
import re

html_dirs = ["html", "."]

def fix_html_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Fix the rrrrrrr.png path
    new_content = content.replace('src="assets/images/rrrrrrr.png"', 'src="../assets/images/rrrrrrr.png"')

    # Remove ?v=5 (or any version query string) from image extensions
    # This regex will match .png?v=5", .jpg?v=5", .jpeg?v=1", .svg?v=5" and replace with just the extension and quote.
    new_content = re.sub(r'(\.(?:png|jpe?g|svg|webp|gif))\?v=\w+([\'"])', r'\1\2', new_content, flags=re.IGNORECASE)

    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Fixed images in {filepath}")

for d in html_dirs:
    if os.path.exists(d) and os.path.isdir(d):
        for root, _, files in os.walk(d):
            # to avoid going into node_modules or something, though there are none here
            if "node_modules" in root or ".venv" in root: continue
            for f in files:
                if f.endswith('.html'):
                    fix_html_file(os.path.join(root, f))
    elif os.path.isfile(d) and d.endswith('.html'):
        fix_html_file(d) # For '.' it doesn't do files, so we handle '.' carefully in the walk above
        
# Since '.' as walking root would visit everything including 'html', we can just use '.' directly:
# wait, better to just walk '.' and skip venv etc.

def run_fix():
    for root, _, files in os.walk("."):
        if ".venv" in root or ".git" in root or ".vscode" in root: 
            continue
        for f in files:
            if f.endswith('.html'):
                fix_html_file(os.path.join(root, f))

if __name__ == "__main__":
    run_fix()
    print("Image fix complete!")
