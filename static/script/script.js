document.addEventListener('DOMContentLoaded', function () {
  const form = document.querySelector('form');
  if (!form) return;

  const names = ['science', 'maths', 'c', 'datascience'];
  const fields = names
    .map((n) => form.querySelector(`[name="${n}"]`))
    .filter(Boolean);

  // Create live average element
  const avgEl = document.createElement('div');
  avgEl.id = 'live-average';
  avgEl.style.marginTop = '12px';
  avgEl.style.fontWeight = '600';
  avgEl.style.color = '#1f2d3a';
  form.appendChild(avgEl);

  function sanitizeInput(el) {
    if (!el) return;
    // Allow only digits and a single dot
    const cleaned = el.value.replace(/[^0-9.]/g, '');
    // Prevent multiple dots
    const parts = cleaned.split('.');
    el.value = parts.length > 1 ? parts[0] + '.' + parts.slice(1).join('') : cleaned;
  }

  function computeAverage() {
    let sum = 0;
    let count = 0;
    fields.forEach((f) => {
      const v = parseFloat(f.value);
      if (!Number.isNaN(v)) {
        sum += v;
        count += 1;
      }
    });
    const avg = count ? sum / count : 0;
    avgEl.textContent = 'Average: ' + avg.toFixed(2);
  }

  fields.forEach((f) => {
    f.addEventListener('input', function () {
      sanitizeInput(f);
      computeAverage();
    });
    // sanitize on blur as well
    f.addEventListener('blur', function () {
      sanitizeInput(f);
      computeAverage();
    });
  });

  form.addEventListener('submit', function (e) {
    // Ensure all fields have numeric values
    const invalid = fields.some((f) => f.value.trim() === '' || isNaN(Number(f.value)));
    if (invalid) {
      e.preventDefault();
      alert('Please enter valid numeric values for all fields before submitting.');
    }
  });

  // Init
  computeAverage();
});