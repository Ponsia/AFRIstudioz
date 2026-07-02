import os
import re

html_dir = "html"

# The target block to match and replace. We'll find the social list and replace its contents.
# Since it might be formatted slightly differently or repeated for each team member, 
# we can use regex to find the UL and replace the LIs.

pattern = re.compile(
    r'(<ul class="social[^>]*>).*?(</ul>)',
    re.DOTALL | re.IGNORECASE
)

replacement_lis = """
                                            <li>
                                                <a href="#!" class="btn bg-white p-2 round-45 rounded-circle hstack justify-content-center"><iconify-icon icon="bi:instagram" class="fs-6 text-dark"></iconify-icon></a>
                                            </li>
                                            <li>
                                                <a href="#!" class="btn bg-white p-2 round-45 rounded-circle hstack justify-content-center"><iconify-icon icon="bi:tiktok" class="fs-6 text-dark"></iconify-icon></a>
                                            </li>
                                            <li>
                                                <a href="#!" class="btn bg-white p-2 round-45 rounded-circle hstack justify-content-center"><iconify-icon icon="bi:whatsapp" class="fs-6 text-dark"></iconify-icon></a>
                                            </li>
"""

count = 0
for root, _, files in os.walk(html_dir):
    for f in files:
        if f in ['index.html', 'about-us.html']:
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8') as fh:
                content = fh.read()
            
            # Use a function to combine the matched UL start tag, the new LIs, and the UL end tag
            def repl(m):
                return m.group(1) + replacement_lis + "                                        " + m.group(2)
            
            new_content = pattern.sub(repl, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as fh:
                    fh.write(new_content)
                print(f"Updated icons in: {filepath}")
                count += 1

print(f"Updated {count} files.")
