import os
import re

html_dir = "html"

new_func = r"""function submitPayment() {
    const form = document.getElementById('paymentForm');
    
    // Check HTML5 validity (requires required/pattern attributes to pass)
    if (!form.checkValidity()) {
        form.reportValidity();
        return;
    }

    const phoneNumber = document.getElementById('phoneNumber').value;
    const amount = document.getElementById('paymentAmount').value;
    
    let provider = '';
    const provEl = document.getElementById('paymentMethodName');
    if (provEl) provider = provEl.innerText;
    
    let planName = 'Subscription';
    const planEl = document.getElementById('paymentPlanName');
    if (planEl && planEl.innerText) planName = planEl.innerText;

    const message = `Hello Afristudioz!\nI would like to initiate a payment.\n\n*Plan:* ${planName}\n*Method:* ${provider}\n*Amount:* ${amount} Tsh\n*My Phone Number:* +255 ${phoneNumber}\n\nPlease let me know how to proceed.`;
    const whatsappLink = `https://wa.me/255718123246?text=${encodeURIComponent(message)}`;
    
    // Redirect
    window.open(whatsappLink, '_blank');
    
    // Close modal
    const modalElement = document.getElementById('paymentModal');
    if (modalElement && typeof bootstrap !== 'undefined') {
        const modalInstance = bootstrap.Modal.getInstance(modalElement) || new bootstrap.Modal(modalElement);
        if (modalInstance) {
            modalInstance.hide();
        }
    }
}"""

func_pattern = re.compile(r'function submitPayment\(\)\s*\{.*?\n\}', re.DOTALL)

for root, _, files in os.walk(html_dir):
    for f in files:
        if f.endswith('.html'):
            filepath = os.path.join(root, f)
            with open(filepath, 'r', encoding='utf-8') as fh:
                content = fh.read()
            
            original = content
            
            # Revert form tag
            content = content.replace('<form id="paymentForm" onsubmit="event.preventDefault(); submitPayment();">', '<form id="paymentForm">')
            
            # Revert button to type="button" and add onclick
            # Note: Previously it may have been changed to type="submit". Let's handle both.
            content = re.sub(
                r'<button\s+type="submit"\s+class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2"[^>]*>Confirm Payment</button>',
                '<button type="button" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2" onclick="submitPayment()">Confirm Payment</button>',
                content
            )
            
            content = re.sub(
                r'<button\s+type="button"\s+class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2"\s*onclick="submitPayment\(\)"\s*data-bs-dismiss="modal">Confirm Payment</button>',
                '<button type="button" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2" onclick="submitPayment()">Confirm Payment</button>',
                content
            )
            
            # Replace JS function
            content = func_pattern.sub(new_func, content)
            
            if content != original:
                with open(filepath, 'w', encoding='utf-8') as fh:
                    fh.write(content)
                print(f"Fixed {filepath}")

print("Done.")
