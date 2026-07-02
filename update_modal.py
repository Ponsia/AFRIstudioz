import os
import re

html_dir = 'html'

new_modal = """<!-- Payment Modal -->
<div class="modal fade" id="paymentModal" tabindex="-1" aria-labelledby="paymentModalLabel" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered">
    <div class="modal-content">
      <div class="modal-header border-0 pb-0">
        <h5 class="modal-title fw-bold" id="paymentModalLabel">Pay with <span id="paymentMethodName" class="text-primary"></span></h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <div class="card bg-light-gray border-0 mb-4">
          <div class="card-body">
            <h6 class="fw-bold mb-1">Plan: <span id="paymentPlanName" class="fw-normal"></span></h6>
            <h6 class="fw-bold mb-0">Suggested Total: <span id="paymentPrice" class="fw-normal text-success"></span></h6>
          </div>
        </div>
        <form id="paymentForm">
          <div class="mb-3">
            <label for="phoneNumber" class="form-label fw-bold">Phone Number</label>
            <div class="input-group">
              <span class="input-group-text bg-white fw-bold">+255</span>
              <input type="tel" class="form-control" id="phoneNumber" placeholder="718 123 246" required pattern="^[0-9]{9}$" title="Enter exactly 9 digits after the country code. Example: 718123246">
            </div>
            <div class="form-text">Enter your 9-digit mobile number avoiding the leading zero.</div>
          </div>
          <div class="mb-3">
            <label for="paymentAmount" class="form-label fw-bold">Amount of Money (Tsh)</label>
            <input type="number" class="form-control" id="paymentAmount" placeholder="e.g. 30000" required min="1000">
            <div class="form-text">Enter the exact amount of money to transfer for this subscription.</div>
          </div>
          <button type="button" class="btn btn-primary w-100 fw-bold py-2 mt-2 mb-2" onclick="alert('Transaction initiated successfully for ' + document.getElementById('paymentAmount').value + ' Tsh via ' + document.getElementById('paymentMethodName').innerText + '!')" data-bs-dismiss="modal">Confirm Payment</button>
        </form>
      </div>
    </div>
  </div>
</div>"""

def process_file(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = r'<!-- Payment Modal -->\s*<div class="modal fade" id="paymentModal".*?</div>\s*</div>\s*</div>\s*</div>'
    
    if re.search(pattern, content, re.DOTALL):
        new_content = re.sub(pattern, new_modal, content, flags=re.DOTALL)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated Modal in {filepath}")

for root, _, files in os.walk(html_dir):
    for str_file in files:
        if str_file.endswith('.html'):
            process_file(os.path.join(root, str_file))
process_file('index.html')
print("Modal updated!")
