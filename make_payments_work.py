import os
import re

html_dir = "html"

# We want to replace the exact button HTML pattern and inject the new JS function.

button_pattern = re.compile(
    r'<button([^>]*?)onclick="alert\(\'Transaction initiated successfully for \' \+ document\.getElementById\(\'paymentAmount\'\)\.value \+ \' Tsh via \' \+ document\.getElementById\(\'paymentMethodName\'\)\.innerText \+ \'!\'\)"([^>]*)>Confirm Payment</button>',
    re.IGNORECASE | re.DOTALL
)

button_replacement = r'<button\1onclick="submitPayment()"\2>Confirm Payment</button>'

script_insertion_pattern = re.compile(
    r'(<script>\s*function openPaymentModal\(element, provider\) \{)',
    re.IGNORECASE
)

script_replacement = r"""<script>
function submitPayment() {
    const phoneNumber = document.getElementById('phoneNumber').value;
    const amount = document.getElementById('paymentAmount').value;
    const provider = document.getElementById('paymentMethodName').innerText;
    const planName = document.getElementById('paymentPlanName').innerText;
    
    if (!phoneNumber || !amount) {
        alert("Please enter both your phone number and the exact amount.");
        return;
    }

    const message = `Hello Afristudioz!\nI would like to initiate a payment.\n\n*Plan:* ${planName}\n*Method:* ${provider}\n*Amount:* ${amount} Tsh\n*My Phone Number:* +255 ${phoneNumber}\n\nPlease let me know how to proceed with the transaction.`;
    const whatsappLink = `https://wa.me/255718123246?text=${encodeURIComponent(message)}`;
    window.open(whatsappLink, '_blank');
}

function openPaymentModal(element, provider) {"""

count = 0
for root, _, files in os.walk(html_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8') as fh:
                content = fh.read()
            
            # 1. Replace the button
            new_content = button_pattern.sub(button_replacement, content)
            
            # 2. Inject the function
            # But only if we actually replaced the button (meaning it hasn't been done yet)
            if new_content != content:
                new_content = script_insertion_pattern.sub(script_replacement, new_content)
                with open(filepath, 'w', encoding='utf-8') as fh:
                    fh.write(new_content)
                print(f"Updated payments in: {filepath}")
                count += 1

print(f"Updated {count} HTML files.")
