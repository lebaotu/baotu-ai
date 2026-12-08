// problems.js - Generators for Tin học trẻ Bảng A1 problems

function randInt(min, max) {
  return Math.floor(Math.random() * (max - min + 1)) + min;
}

function generateCakeProblem(difficulty) {
  const maxN = difficulty === 'de' ? 500 : difficulty === 'tb' ? 5000 : 100000;
  const examples = [
    { input: '210', output: '30', explain: 'Mua 1 hộp lớn' },
    { input: '257', output: '36', explain: '1 hộp lớn + 1 hộp nhỏ + 1 lẻ' }
  ];
  // Generate some tests
  const tests = [];
  for (let i = 0; i < 5; i++) {
    const n = randInt(1, maxN);
    // Simple greedy computation for answer
    let ans = 0;
    let rem = n;
    const large = Math.floor(rem / 210);
    ans += large * 30;
    rem -= large * 210;
    const small = Math.floor(rem / 38);
    ans += small * 5;
    rem -= small * 38;
    ans += Math.floor(rem / 9);
    tests.push({ input: String(n), output: String(ans) });
  }
  return {
    id: 1,
    title: 'Tặng bánh',
    story: 'Sau dịp sinh nhật, Lan có N nghìn đồng và muốn dùng số tiền này để mua bánh tặng các em nhỏ ở trường SOS. Giá bán: hộp lớn (30 cái) 210 nghìn, hộp nhỏ (5 cái) 38 nghìn, mua lẻ 9 nghìn/cái. Hãy tính số cái bánh tối đa Lan có thể mua.',
    inputDesc: 'Một số tự nhiên N (nghìn đồng).',
    outputDesc: 'Một số tự nhiên là số cái bánh tối đa mua được.',
    examples,
    constraints: `1 ≤ N ≤ ${maxN}`,
    subtests: [
      { name: 'Subtest 1', percent: 40, limit: `N ≤ ${Math.floor(maxN/10)}`, tests: tests.slice(0, 2) },
      { name: 'Subtest 2', percent: 60, limit: `N ≤ ${maxN}`, tests: tests.slice(2) }
    ],
    points: 2.5,
    samplePython: `N = int(input())
ans = 0
rem = N
large = rem // 210
ans += large * 30
rem -= large * 210
small = rem // 38
ans += small * 5
rem -= small * 38
ans += rem // 9
print(ans)`,
    sampleScratch: 'Sử dụng biến N, các biến đếm hộp lớn/nhỏ/lẻ. Dùng vòng lặp hoặc phép chia để tính số hộp tối đa, cộng số bánh. Dùng khối "hỏi và chờ" để nhập N, "nói" để xuất kết quả.'
  };
}

function generateCountMultiples(difficulty) {
  const maxN = difficulty === 'de' ? 1000 : difficulty === 'tb' ? 10000 : 100000;
  const m = randInt(2, 10);
  const n = randInt(m, maxN);
  const examples = [{ input: `${n}\n${m}`, output: String(Math.floor(n / m)), explain: `Có ${Math.floor(n/m)} số từ 1 đến ${n} chia hết cho ${m}` }];
  const tests = [];
  for (let i = 0; i < 4; i++) {
    const nn = randInt(1, maxN);
    const mm = randInt(1, 20);
    tests.push({ input: `${nn}\n${mm}`, output: String(Math.floor(nn / mm)) });
  }
  return {
    id: 2,
    title: 'Đếm bội số',
    story: 'Trong lễ hội, ban tổ chức tặng quà cho những bạn có số báo danh chia hết cho M. Có N bạn (số từ 1 đến N). Hãy đếm số bạn nhận quà.',
    inputDesc: 'Dòng 1: N\nDòng 2: M',
    outputDesc: 'Số lượng bạn nhận quà.',
    examples,
    constraints: `1 ≤ N ≤ ${maxN}, 1 ≤ M ≤ 100`,
    subtests: [
      { name: 'Subtest 1', percent: 50, limit: 'N ≤ 1000', tests: tests.slice(0, 2) },
      { name: 'Subtest 2', percent: 50, limit: `N ≤ ${maxN}`, tests: tests.slice(2) }
    ],
    points: 2.5,
    samplePython: `N = int(input())
M = int(input())
print(N // M)`,
    sampleScratch: 'Nhập N và M bằng "hỏi và chờ". Tính N // M bằng phép chia nguyên. Xuất bằng "nói".'
  };
}

function generateAdjacentDiff(difficulty) {
  const examples = [{ input: '2357', output: 'YES', explain: 'Có 2 và 3 chênh lệch 1' }];
  const tests = [
    { input: '12', output: 'YES' },
    { input: '135', output: 'NO' },
    { input: '9876', output: 'YES' },
    { input: '111', output: 'NO' }
  ];
  return {
    id: 3,
    title: 'Chênh lệch 1',
    story: 'Kiểm tra xem số N có hai chữ số đứng cạnh nhau chênh lệch đúng 1 đơn vị hay không.',
    inputDesc: 'Một số nguyên dương N (có thể rất dài).',
    outputDesc: 'YES nếu có, NO nếu không.',
    examples,
    constraints: 'Độ dài N ≤ 1000',
    subtests: [
      { name: 'Subtest 1', percent: 40, limit: 'N ≤ 100', tests: tests.slice(0, 2) },
      { name: 'Subtest 2', percent: 60, limit: 'N ≤ 10^1000', tests: tests.slice(2) }
    ],
    points: 2.5,
    samplePython: `s = input().strip()
ok = False
for i in range(len(s)-1):
    if abs(int(s[i]) - int(s[i+1])) == 1:
        ok = True
        break
print('YES' if ok else 'NO')`,
    sampleScratch: 'Nhập số dạng chuỗi. Dùng vòng lặp kiểm tra từng cặp chữ số cạnh nhau. Nếu có cặp |a-b|=1 thì YES.'
  };
}

function generateSumArithmetic(difficulty) {
  const n = randInt(3, 20);
  const a = randInt(1, 10);
  const d = randInt(1, 5);
  const sum = n * (2 * a + (n - 1) * d) / 2;
  const examples = [{ input: `${n} ${a} ${d}`, output: String(sum), explain: `Tổng ${n} số bắt đầu ${a} công sai ${d}` }];
  return {
    id: 4,
    title: 'Tổng cột nhà',
    story: 'Nhà Rông có N cột gỗ. Cột đầu cao A mét, mỗi cột sau cao hơn D mét. Tính tổng chiều cao tất cả cột.',
    inputDesc: 'Ba số N A D trên một dòng hoặc từng dòng.',
    outputDesc: 'Tổng chiều cao.',
    examples,
    constraints: '1 ≤ N ≤ 10000, 1 ≤ A,D ≤ 100',
    subtests: [
      { name: 'Full', percent: 100, limit: 'N ≤ 10000', tests: [{ input: `${n} ${a} ${d}`, output: String(sum) }] }
    ],
    points: 2.5,
    samplePython: `N, A, D = map(int, input().split())
print(N * (2*A + (N-1)*D) // 2)`,
    sampleScratch: 'Nhập N, A, D. Tính tổng bằng công thức cấp số cộng. Xuất kết quả.'
  };
}

function generateExam(difficulty) {
  return [
    generateCakeProblem(difficulty),
    generateCountMultiples(difficulty),
    generateAdjacentDiff(difficulty),
    generateSumArithmetic(difficulty)
  ];
}

function getSampleExam() {
  // Hardcoded sample based on common structure
  return generateExam('tb');
}

// Export for use
if (typeof module !== 'undefined') module.exports = { generateExam, getSampleExam };
