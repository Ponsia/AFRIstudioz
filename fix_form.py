import os
import re

html_dir = r"c:\Users\hp\Desktop\Afristudioz__2\html"

sign_nav_regex = re.compile(
    r'<div class="hstack gap-3">\s*<a href="sign-in\.html"[\s\S]*?</a>\s*<a href="sign-up\.html"[\s\S]*?</a>\s*</div>'
)

# For the form, we will just look for the form tag and the inputs.
# The inputs don't have "name" attributes, we will replace them.
form_regex = re.compile(
    r'<form class="d-flex flex-column gap-7"[^>]*>\s*<div>\s*<input type="text" class="form-control border-bottom border-dark" id="formGroupExampleInput" placeholder="Name">\s*</div>\s*<div>\s*<input type="email" class="form-control border-bottom border-dark" id="exampleInputEmail1" placeholder="Email" aria-describedby="emailHelp">\s*</div>\s*<div>\s*<textarea class="form-control border-bottom border-dark" id="exampleFormControlTextarea1" placeholder="Tell us about your project" rows="3"></textarea>\s*</div>'
)

form_replacement = r'''<form action="https://formsubmit.co/poj056281@gmail.com" method="POST" class="d-flex flex-column gap-7" data-aos="fade-up" data-aos-delay="200" data-aos-duration="1000">
                                <input type="hidden" name="_captcha" value="false">
                                <div>
                                    <input type="text" name="name" class="form-control border-bottom border-dark" id="formGroupExampleInput" placeholder="Name" required>
                                </div>
                                <div>
                                    <input type="email" name="email" class="form-control border-bottom border-dark" id="exampleInputEmail1" placeholder="Email" aria-describedby="emailHelp" required>
                                </div>
                                <div>
                                    <textarea name="message" class="form-control border-bottom border-dark" id="exampleFormControlTextarea1" placeholder="Tell us about your project" rows="3" required></textarea>
                                </div>'''

count_sign = 0
count_form = 0

for filename in os.listdir(html_dir):
    if filename.endswith(".html"):
        filepath = os.path.join(html_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        new_content, n_sign = sign_nav_regex.subn('', content)
        new_content, n_form = form_regex.subn(form_replacement, new_content)
        
        if n_sign > 0 or n_form > 0:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"Updated {filename}: removed {n_sign} sign navs, fixed {n_form} forms")
            count_sign += n_sign
            count_form += n_form

print(f"Total sign navs removed: {count_sign}")
print(f"Total forms fixed: {count_form}")
