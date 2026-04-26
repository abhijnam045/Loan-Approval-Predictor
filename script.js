document.getElementById('loanForm').addEventListener('submit', function (e) {
  e.preventDefault();

  const submitBtn = document.getElementById('submitBtn');
  const btnText = submitBtn.querySelector('.btn-text');
  const btnLoader = submitBtn.querySelector('.btn-loader');
  const resultDiv = document.getElementById('result');

  // Loading state
  submitBtn.disabled = true;
  btnText.hidden = true;
  btnLoader.hidden = false;
  resultDiv.textContent = '';
  resultDiv.className = '';

  const raw = Object.fromEntries(new FormData(this).entries());

  // Fix: cast numeric fields to numbers (FormData returns all values as strings)
  const numericFields = [
    'person_age', 'person_income', 'person_emp_exp',
    'loan_amnt', 'loan_int_rate', 'loan_percent_income',
    'cb_person_cred_hist_length', 'credit_score'
  ];
  numericFields.forEach(field => {
    if (raw[field] !== undefined) raw[field] = parseFloat(raw[field]);
  });

  fetch('http://127.0.0.1:5000/predict', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(raw)
  })
  .then(res => res.json())
  .then(data => {
    submitBtn.disabled = false;
    btnText.hidden = false;
    btnLoader.hidden = true;

    if (data.error) {
      resultDiv.textContent = '⚠️ Error: ' + data.error;
      resultDiv.className = 'error';
      return;
    }

    if (data.prediction === 1) {
      resultDiv.textContent = '✅ Loan Approved!';
      resultDiv.className = 'approved';
    } else {
      resultDiv.textContent = '❌ Loan Rejected.';
      resultDiv.className = 'rejected';
    }
  })
  .catch(err => {
    submitBtn.disabled = false;
    btnText.hidden = false;
    btnLoader.hidden = true;
    resultDiv.textContent = '⚠️ Could not connect to server. Make sure the backend is running.';
    resultDiv.className = 'error';
  });
});
