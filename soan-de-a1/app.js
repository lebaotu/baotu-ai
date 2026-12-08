// app.js - Main application logic

let pyodide = null;
let currentExam = null;
let editors = {};

async function loadPyodideAsync() {
  if (!pyodide) {
    pyodide = await loadPyodide();
    console.log('Pyodide loaded');
  }
  return pyodide;
}

document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('btn-generate').addEventListener('click', generateExam);
  document.getElementById('btn-load-sample').addEventListener('click', loadSample);
  document.getElementById('btn-grade-all').addEventListener('click', gradeAll);
  document.getElementById('btn-export-pdf').addEventListener('click', exportPDF);
  document.getElementById('btn-export-word').addEventListener('click', exportWord);
  document.getElementById('btn-download-tests').addEventListener('click', downloadTests);
});

function generateExam() {
  const diff = document.getElementById('difficulty').value;
  currentExam = generateExam(diff); // from problems.js
  renderExam();
  document.getElementById('exam-info').classList.remove('hidden');
  document.getElementById('problems-section').classList.remove('hidden');
  document.getElementById('grading-section').classList.remove('hidden');
  document.getElementById('export-section').classList.remove('hidden');
}

function loadSample() {
  currentExam = getSampleExam();
  renderExam();
  document.getElementById('exam-info').classList.remove('hidden');
  document.getElementById('problems-section').classList.remove('hidden');
  document.getElementById('grading-section').classList.remove('hidden');
  document.getElementById('export-section').classList.remove('hidden');
}

function renderExam() {
  const section = document.getElementById('problems-section');
  section.innerHTML = '<h2>Đề thi</h2>';
  currentExam.forEach((prob, idx) => {
    const div = document.createElement('div');
    div.className = 'card problem';
    div.innerHTML = `
      <div class="problem-header">
        <h3 class="problem-title">Bài ${idx+1}: ${prob.title} (${prob.points} điểm)</h3>
      </div>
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
      <div><strong>Ràng buộc / Subtest:</strong></div>
      ${prob.subtests.map(st => `<div class="subtest">${st.name} (${st.percent}%): ${st.limit}</div>`).join('')}
      <div class="editor-container">
        <textarea id="code-${idx}"># Viết code Python ở đây\n# Đọc từ input(), in ra bằng print()\n</textarea>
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
      </div>
    `;
    section.appendChild(div);

    // Init CodeMirror
    const textarea = document.getElementById(`code-${idx}`);
    editors[idx] = CodeMirror.fromTextArea(textarea, {
      mode: 'python',
      lineNumbers: true,
      theme: 'default',
      indentUnit: 4
    });
  });
}

async function runExample(idx) {
  const prob = currentExam[idx];
  const code = editors[idx].getValue();
  const resultDiv = document.getElementById(`result-${idx}`);
  resultDiv.textContent = 'Đang chạy...';
  try {
    await loadPyodideAsync();
    const ex = prob.examples[0];
    const output = await runPythonCode(code, ex.input);
    resultDiv.textContent = `Kết quả: ${output.trim()}\nMong đợi: ${ex.output}`;
  } catch (e) {
    resultDiv.textContent = 'Lỗi: ' + e.message;
  }
}

async function gradeSubtests(idx) {
  const prob = currentExam[idx];
  const code = editors[idx].getValue();
  const gradeDiv = document.getElementById(`grade-${idx}`);
  gradeDiv.textContent = 'Đang chấm...';
  let total = 0;
  let details = '';
  await loadPyodideAsync();
  for (const st of prob.subtests) {
    let correct = 0;
    for (const test of st.tests) {
      try {
        const output = await runPythonCode(code, test.input);
        if (output.trim() === test.output.trim()) correct++;
      } catch (e) {}
    }
    const score = (correct / st.tests.length) * (st.percent / 100) * prob.points;
    total += score;
    details += `${st.name}: ${correct}/${st.tests.length} đúng → ${score.toFixed(2)} điểm\n`;
  }
  gradeDiv.textContent = details + `\nTổng bài này: ${total.toFixed(2)} / ${prob.points}`;
}

async function gradeAll() {
  let totalScore = 0;
  const scoreDiv = document.getElementById('total-score');
  scoreDiv.textContent = 'Đang chấm toàn bộ...';
  for (let i = 0; i < currentExam.length; i++) {
    const prob = currentExam[i];
    const code = editors[i].getValue();
    let pscore = 0;
    for (const st of prob.subtests) {
      let correct = 0;
      for (const test of st.tests) {
        try {
          const output = await runPythonCode(code, test.input);
          if (output.trim() === test.output.trim()) correct++;
        } catch (e) {}
      }
      pscore += (correct / st.tests.length) * (st.percent / 100) * prob.points;
    }
    totalScore += pscore;
  }
  scoreDiv.textContent = `Tổng điểm: ${totalScore.toFixed(2)} / 10`;
}

async function runPythonCode(code, inputStr) {
  await loadPyodideAsync();
  // Set up a clean environment for each run
  const setup = `
import sys
from io import StringIO
`;
  await pyodide.runPythonAsync(setup);
  
  // Redirect stdin and stdout
  pyodide.runPython(`
sys.stdin = StringIO(${JSON.stringify(inputStr)})
sys.stdout = StringIO()
`);
  
  try {
    const resultPromise = pyodide.runPythonAsync(code);
    const timeoutPromise = new Promise((_, reject) => 
      setTimeout(() => reject(new Error('Timeout')), 2000)
    );
    await Promise.race([resultPromise, timeoutPromise]);
    const output = pyodide.runPython('sys.stdout.getvalue()');
    return output || '';
  } catch (e) {
    return 'Lỗi: ' + e.message;
  } finally {
    // Reset
    pyodide.runPython('sys.stdout = sys.__stdout__; sys.stdin = sys.__stdin__');
  }
}

function toggleAnswer(idx) {
  const ans = document.getElementById(`answer-${idx}`);
  ans.classList.toggle('show');
}

function exportPDF() {
  window.print();
}

function exportWord() {
  alert('Chức năng xuất Word đang phát triển. Bạn có thể copy nội dung đề hoặc dùng xuất PDF.');
  // In full version, use docx library
}

function downloadTests() {
  if (!currentExam) return;
  const data = currentExam.map(p => ({
    title: p.title,
    tests: p.subtests.flatMap(st => st.tests)
  }));
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'bo-test-tin-hoc-tre.json';
  a.click();
}

// Make functions global for onclick
window.runExample = runExample;
window.gradeSubtests = gradeSubtests;
window.toggleAnswer = toggleAnswer;
