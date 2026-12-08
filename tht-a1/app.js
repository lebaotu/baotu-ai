// app.js - Main logic with Pyodide grading

let pyodide = null;
let currentExam = null;
let editors = {};

async function loadPyodideAsync() {
  if (!pyodide) {
    pyodide = await loadPyodide({ indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.26.2/full/' });
    console.log('Pyodide ready');
  }
  return pyodide;
}

document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('btn-generate').onclick = () => {
    const diff = document.getElementById('difficulty').value;
    currentExam = generateExam(diff);
    renderExam();
    showSections();
  };
  document.getElementById('btn-load-sample').onclick = () => {
    currentExam = getSampleExam();
    renderExam();
    showSections();
  };
  document.getElementById('btn-grade-all').onclick = gradeAll;
  document.getElementById('btn-export-pdf').onclick = () => window.print();
  document.getElementById('btn-export-html').onclick = exportHTML;
  document.getElementById('btn-download-tests').onclick = downloadTests;
});

function showSections() {
  ['exam-info','problems-section','grading-section','export-section'].forEach(id =>
    document.getElementById(id).classList.remove('hidden')
  );
}

function renderExam() {
  const section = document.getElementById('problems-section');
  section.innerHTML = '<h2>Đề thi</h2>';
  currentExam.forEach((prob, idx) => {
    const div = document.createElement('div');
    div.className = 'card problem';
    div.innerHTML = `
      <h3 class="problem-title">Bài ${idx+1}: ${prob.title} (${prob.points} điểm)</h3>
      <div class="story">${prob.story}</div>
      <div class="io-desc"><strong>Dữ liệu vào:</strong> ${prob.inputDesc}</div>
      <div class="io-desc"><strong>Dữ liệu ra:</strong> ${prob.outputDesc}</div>
      <div><strong>Ví dụ:</strong></div>
      ${prob.examples.map(ex => `
        <div class="example">
          <div><strong>Vào:</strong> <pre>${ex.input}</pre></div>
          <div><strong>Ra:</strong> <pre>${ex.output}</pre></div>
          <div><em>${ex.explain || ''}</em></div>
        </div>
      `).join('')}
      <div><strong>Subtest:</strong></div>
      ${prob.subtests.map(st => `<div class="subtest">${st.name} (${st.percent}% điểm): ${st.limit}</div>`).join('')}
      <div class="editor-container">
        <textarea id="code-${idx}"># Viết code Python
# input() để đọc, print() để xuất
</textarea>
      </div>
      <div class="actions">
        <button class="btn-primary" onclick="runExample(${idx})">Chạy thử</button>
        <button class="btn-secondary" onclick="gradeSubtests(${idx})">Chấm subtest</button>
        <button class="btn-secondary" onclick="toggleAnswer(${idx})">Xem đáp án</button>
      </div>
      <div id="result-${idx}" class="result"></div>
      <div id="grade-${idx}" class="grade-result"></div>
      <div id="answer-${idx}" class="answer">
        <h4>Đáp án mẫu Python</h4>
        <pre>${prob.samplePython}</pre>
        <h4>Hướng dẫn Scratch</h4>
        <p>${prob.sampleScratch}</p>
        <p><em>Tải file .sb3: hiện tại hỗ trợ chính bằng Python. Scratch có thể kiểm tra thủ công hoặc dùng biến KQ + khối nói.</em></p>
      </div>
    `;
    section.appendChild(div);
    const ta = document.getElementById(`code-${idx}`);
    editors[idx] = CodeMirror.fromTextArea(ta, {
      mode: 'python',
      lineNumbers: true,
      theme: 'default',
      indentUnit: 4,
      lineWrapping: true
    });
  });
}

async function runPythonCode(code, inputStr) {
  await loadPyodideAsync();
  pyodide.runPython(`
import sys
from io import StringIO
sys.stdin = StringIO(${JSON.stringify(inputStr)})
sys.stdout = StringIO()
`);
  try {
    const p = pyodide.runPythonAsync(code);
    const t = new Promise((_, rej) => setTimeout(() => rej(new Error('Timeout (2s)')), 2000));
    await Promise.race([p, t]);
    return pyodide.runPython('sys.stdout.getvalue()') || '';
  } catch (e) {
    return 'Lỗi: ' + (e.message || e);
  } finally {
    pyodide.runPython('sys.stdout = sys.__stdout__; sys.stdin = sys.__stdin__');
  }
}

async function runExample(idx) {
  const prob = currentExam[idx];
  const code = editors[idx].getValue();
  const div = document.getElementById(`result-${idx}`);
  div.textContent = 'Đang chạy...';
  const out = await runPythonCode(code, prob.examples[0].input);
  div.textContent = `Đầu ra:\n${out.trim()}\n\nMong đợi:\n${prob.examples[0].output}`;
}

async function gradeSubtests(idx) {
  const prob = currentExam[idx];
  const code = editors[idx].getValue();
  const div = document.getElementById(`grade-${idx}`);
  div.textContent = 'Đang chấm...';
  let total = 0;
  let details = '';
  for (const st of prob.subtests) {
    let correct = 0;
    for (const test of st.tests) {
      const out = await runPythonCode(code, test.input);
      if (out.trim() === test.output.trim()) correct++;
    }
    const score = (correct / st.tests.length) * (st.percent / 100) * prob.points;
    total += score;
    details += `${st.name}: ${correct}/${st.tests.length} đúng → ${score.toFixed(2)} điểm\n`;
  }
  div.textContent = details + `\nTổng bài: ${total.toFixed(2)} / ${prob.points}`;
}

async function gradeAll() {
  const scoreDiv = document.getElementById('total-score');
  scoreDiv.textContent = 'Đang chấm toàn bộ...';
  let total = 0;
  for (let i = 0; i < currentExam.length; i++) {
    const prob = currentExam[i];
    const code = editors[i].getValue();
    let pscore = 0;
    for (const st of prob.subtests) {
      let correct = 0;
      for (const test of st.tests) {
        const out = await runPythonCode(code, test.input);
        if (out.trim() === test.output.trim()) correct++;
      }
      pscore += (correct / st.tests.length) * (st.percent / 100) * prob.points;
    }
    total += pscore;
  }
  scoreDiv.textContent = `Tổng điểm: ${total.toFixed(2)} / 10`;
}

function toggleAnswer(idx) {
  document.getElementById(`answer-${idx}`).classList.toggle('show');
}

function exportHTML() {
  const html = document.documentElement.outerHTML;
  const blob = new Blob([html], { type: 'text/html' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'de-thi-tin-hoc-tre.html';
  a.click();
}

function downloadTests() {
  if (!currentExam) return;
  const data = currentExam.map(p => ({
    title: p.title,
    points: p.points,
    subtests: p.subtests
  }));
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'bo-test-tht-a1.json';
  a.click();
}

window.runExample = runExample;
window.gradeSubtests = gradeSubtests;
window.toggleAnswer = toggleAnswer;
