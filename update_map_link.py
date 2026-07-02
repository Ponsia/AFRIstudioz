import os
import re

new_link = "https://www.google.com/maps/place/Institute+of+Accoutancy+Arusha+-+Dar+es+salaam+Campus./@-6.7734485,39.2392151,17z/data=!3m1!4b1!4m6!3m5!1s0x185c4a4f267f3885:0xe1ba051422b69de7!8m2!3d-6.7734485!4d39.24179!16s%2Fg%2F11fx8k763k?entry=ttu&g_ep=EgoyMDI2MDYyOS4wIKXMDSoASAFQAw%3D%3D"

html_dir = r"c:\Users\hp\Desktop\Afristudioz__2\html"

pattern = re.compile(
    r'(<a\s+href=")[^"]+("(?:\s+[^>]*)?>\s*<iconify-icon\s+icon="lucide:map-pin"[^>]*></iconify-icon>\s*info@Artificial\.com\s*</a>)', 
    re.IGNORECASE | re.DOTALL
)

count_updated = 0
for filename in os.listdir(html_dir):
    if filename.endswith(".html"):
        filepath = os.path.join(html_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        new_content, count = pattern.subn(r'\g<1>' + new_link + r'\2', content)
        if count > 0:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"Updated {filename}")
            count_updated += 1

print(f"Total files updated: {count_updated}")
