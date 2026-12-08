// problems.js - Generators for Tin học trẻ Bảng A1 based on sample exams

function randInt(min, max) {
  return Math.floor(Math.random() * (max - min + 1)) + min;
}

function generateArithmeticSum(diff) {
  const maxN = diff === 'de' ? 100 : diff === 'tb' ? 1000 : 10000;
  const n = randInt(5, Math.min(20, maxN));
  const a = randInt(1, 20);
  const d = randInt(1, 10);
  const sum = Math.floor(n * (2 * a + (n - 1) * d) / 2);
  const tests = [];
  for (let i = 0; i < 6; i++) {
    const nn = randInt(1, maxN);
    const aa = randInt(1, 50);
    const dd = randInt(1, 20);
    const ss = Math.floor(nn * (2 * aa + (nn - 1) * dd) / 2);
    tests.push({ input: `${nn} ${aa} ${dd}`, output: String(ss) });
  }
  return {
    title: 'Cột Nhà Rông',
    story: 'Nhà Rông có N cột gỗ. Cột thứ nhất cao A mét. Mỗi cột tiếp theo cao hơn cột trước D mét. Hãy tính tổng chiều cao của tất cả các cột.',
    inputDesc: 'Ba số nguyên N, A, D (trên một dòng, cách nhau bằng dấu cách).',
    outputDesc: 'In ra tổng chiều cao.',
    examples: [{ input: `${n} ${a} ${d}`, output: String(sum), explain: `Các cột cao: ${a}, ${a+d}, ... tổng = ${sum}` }],
    subtests: [
      { name: 'Subtest 1', percent: 40, limit: `N ≤ ${Math.floor(maxN/5)}`, tests: tests.slice(0, 2) },
      { name: 'Subtest 2', percent: 60, limit: `N ≤ ${maxN}`, tests: tests.slice(2) }
    ],
    points: 2.5,
    samplePython: `N, A, D = map(int, input().split())
print(N * (2*A + (N-1)*D) // 2)`,
    sampleScratch: 'Nhập N, A, D bằng khối hỏi và chờ. Tính tổng theo công thức cấp số cộng. Lưu vào biến KQ rồi nói KQ.'
  };
}

function generateGiftCake(diff) {
  const maxN = diff === 'de' ? 50 : diff === 'tb' ? 200 : 1000;
  function calc(n) {
    if (n < 3) return 1;
    if (n < 6) return 2;
    if (n <= 9) return 3;
    return 4;
  }
  const tests = [];
  for (let i = 0; i < 6; i++) {
    const n = randInt(0, maxN);
    tests.push({ input: String(n), output: String(calc(n)) });
  }
  return {
    title: 'Phiên Chợ Biển',
    story: 'Trong phiên chợ biển, mỗi bạn mua N món đồ sẽ được tặng bánh: N<3 → 1, 3≤N<6 → 2, 6≤N≤9 → 3, N>9 → 4 chiếc bánh.',
    inputDesc: 'Một số nguyên N (0 ≤ N ≤ ' + maxN + ').',
    outputDesc: 'Số chiếc bánh được tặng.',
    examples: [{ input: '4', output: '2', explain: '4 thỏa điều kiện được 2 chiếc' }],
    subtests: [
      { name: 'Subtest 1', percent: 50, limit: 'N ≤ 20', tests: tests.slice(0, 3) },
      { name: 'Subtest 2', percent: 50, limit: `N ≤ ${maxN}`, tests: tests.slice(3) }
    ],
    points: 2.5,
    samplePython: `N = int(input())
if N < 3: print(1)
elif N < 6: print(2)
elif N <= 9: print(3)
else: print(4)`,
    sampleScratch: 'Nhập N. Dùng các khối nếu-thì-nếu khác để kiểm tra điều kiện và gán số bánh. Nói kết quả.'
  };
}

function generateCountMultiples(diff) {
  const maxN = diff === 'de' ? 1000 : diff === 'tb' ? 10000 : 100000;
  const tests = [];
  for (let i = 0; i < 6; i++) {
    const n = randInt(1, maxN);
    const m = randInt(1, 50);
    tests.push({ input: `${n}\n${m}`, output: String(Math.floor(n / m)) });
  }
  return {
    title: 'Lễ hội thả diều',
    story: 'Mỗi bạn có một con diều đánh số từ 1 đến N. Ban tổ chức tặng quà cho những bạn có số diều chia hết cho M. Hãy đếm số bạn nhận quà.',
    inputDesc: 'Dòng 1: N\nDòng 2: M',
    outputDesc: 'Số lượng bạn nhận quà.',
    examples: [{ input: '10\n3', output: '3', explain: 'Các số 3,6,9 chia hết cho 3' }],
    subtests: [
      { name: 'Subtest 1', percent: 30, limit: 'N ≤ 100', tests: tests.slice(0, 2) },
      { name: 'Subtest 2', percent: 30, limit: 'N ≤ 1000', tests: tests.slice(2, 4) },
      { name: 'Subtest 3', percent: 40, limit: `N ≤ ${maxN}`, tests: tests.slice(4) }
    ],
    points: 2.5,
    samplePython: `N = int(input())
M = int(input())
print(N // M)`,
    sampleScratch: 'Nhập N và M. Tính N chia nguyên cho M. Lưu vào KQ và nói.'
  };
}

function generateAdjacentDiff(diff) {
  const tests = [
    { input: '2357', output: 'YES' },
    { input: '12', output: 'YES' },
    { input: '135', output: 'NO' },
    { input: '98765', output: 'YES' },
    { input: '111', output: 'NO' },
    { input: '2468', output: 'NO' }
  ];
  return {
    title: 'Chênh lệch 1',
    story: 'Cho số nguyên dương N. Kiểm tra xem có hai chữ số đứng cạnh nhau chênh lệch đúng 1 đơn vị hay không.',
    inputDesc: 'Một số nguyên dương N (có thể rất dài).',
    outputDesc: 'YES nếu có, NO nếu không.',
    examples: [{ input: '2357', output: 'YES', explain: 'Có 2 và 3 chênh lệch 1' }],
    subtests: [
      { name: 'Subtest 1', percent: 40, limit: 'N ≤ 100', tests: tests.slice(0, 3) },
      { name: 'Subtest 2', percent: 60, limit: 'N ≤ 10^1000', tests: tests.slice(3) }
    ],
    points: 2.5,
    samplePython: `s = input().strip()
ok = any(abs(int(s[i])-int(s[i+1]))==1 for i in range(len(s)-1))
print('YES' if ok else 'NO')`,
    sampleScratch: 'Nhập số dạng chuỗi. Dùng vòng lặp kiểm tra từng cặp chữ số kề nhau. Nếu |a-b|=1 thì YES.'
  };
}

function generateExam(difficulty) {
  return [
    generateArithmeticSum(difficulty),
    generateGiftCake(difficulty),
    generateCountMultiples(difficulty),
    generateAdjacentDiff(difficulty)
  ];
}

function getSampleExam() {
  return generateExam('tb');
}
