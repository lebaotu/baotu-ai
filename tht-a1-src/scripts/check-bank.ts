import { createExam, selfCheck, bankStats } from "../src/lib/tht/bank.ts";

const errors = selfCheck();
const stats = bankStats();
console.log(JSON.stringify(stats, null, 2));
console.log(`errors ${errors.length}`);
for (const err of errors) console.log(err);
for (const diff of ["de", "tb", "nc"] as const) {
  const exam = createExam({ seed: diff === "de" ? 11 : diff === "tb" ? 22 : 33, diff, khung: "phuong" });
  console.log(`\n# Đề ${diff} ${exam.id}`);
  for (const problem of exam.problems) {
    const line = problem.story[0] ?? "";
    console.log(`- Bài ${problem.index} [${problem.level}] ${problem.dang}: ${problem.title}`);
    console.log(`  ${line}`);
  }
}
if (errors.length) process.exit(1);
