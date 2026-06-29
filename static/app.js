// App logic: mirrors the original Python script but runs in-browser (client-side only)
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('scannerForm');
  const resetBtn = document.getElementById('resetBtn');
  const output = document.getElementById('scannerOutput');
  const scanning = document.getElementById('scanning');
  const report = document.getElementById('report');

  function isStrongPassword(pw){
    if(!pw || pw.length < 8) return false;
    let hasNumber = /\d/.test(pw);
    let hasUpper = /[A-Z]/.test(pw);
    return hasNumber && hasUpper;
  }

  function clamp(v, a, b){ return Math.max(a, Math.min(b, v)); }

  async function runScan(vals){
    output.classList.remove('hidden');
    report.classList.add('hidden');
    scanning.textContent = 'Scanning...';

    // simple animation 1..5
    for(let i=1;i<=5;i++){
      scanning.textContent = `Scanning...${i}`;
      await new Promise(r=>setTimeout(r, 400));
    }

    // compute score
    let score = 0;
    if(vals.antivirus) score += 20;
    if(vals.firewall) score += 20;
    if(vals.updated) score += 20;
    if(vals.strong) score += 20;
    if(vals.mfa) score += 20;
    if(vals.shared) score -= 20;
    score = clamp(score, 0, 100);

    let threat, status;
    if(score >= 90){ threat = 'SAFE'; status='EXCELLENT SECURITY'; }
    else if(score >= 70){ threat='MEDIUM'; status='NEEDS IMPROVEMENT'; }
    else { threat='HIGH RISK'; status='IMMEDIATE ACTION REQUIRED'; }

    // populate report
    document.getElementById('r_employee').textContent = vals.employee;
    document.getElementById('r_antivirus').textContent = vals.antivirus ? 'Yes' : 'No';
    document.getElementById('r_firewall').textContent = vals.firewall ? 'Yes' : 'No';
    document.getElementById('r_updated').textContent = vals.updated ? 'Yes' : 'No';
    document.getElementById('r_strong').textContent = vals.strong ? 'Yes' : 'No';
    document.getElementById('r_mfa').textContent = vals.mfa ? 'Yes' : 'No';
    document.getElementById('r_shared').textContent = vals.shared ? 'Yes' : 'No';
    document.getElementById('r_score').textContent = score;
    document.getElementById('r_threat').textContent = threat;
    document.getElementById('r_status').textContent = status;

    scanning.textContent = 'Scan complete';
    report.classList.remove('hidden');
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const vals = {
      employee: document.getElementById('employee').value.trim() || 'Unknown',
      antivirus: document.getElementById('antivirus').checked,
      firewall: document.getElementById('firewall').checked,
      updated: document.getElementById('updated').checked,
      mfa: document.getElementById('mfa').checked,
      shared: document.getElementById('shared').checked,
      password: document.getElementById('password').value
    };
    vals.strong = isStrongPassword(vals.password);
    runScan(vals);
  });

  resetBtn.addEventListener('click', () => {
    form.reset();
    output.classList.add('hidden');
    report.classList.add('hidden');
  });
});
