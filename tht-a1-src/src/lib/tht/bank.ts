import {
  examCodeOf,
  fmtInt,
  khungOf,
  makeRng,
  norm,
  type Diff,
  type Exam,
  type Khung,
  type Problem,
  type Rng,
  type TestCase,
} from "./engine";
import {
  bandPhrase,
  bandsFor,
  explainOf,
  inRange,
  makeInput,
  primaryMax,
  starterFor,
  type CatId,
  type Mold,
  type Shape,
} from "./mold-kit";
import { GOC_MOLDS } from "./goc-molds";

export type { CatId };

export const CATS: { id: CatId; label: string }[] = [
  { id: "sohoc", label: "Số học" },
  { id: "doisong", label: "Tính toán đời sống" },
  { id: "dayso", label: "Dãy số và mảng" },
  { id: "xau", label: "Xâu ký tự" },
  { id: "demtohop", label: "Đếm và quy luật" },
  { id: "mophong", label: "Mô phỏng" },
  { id: "thamlam", label: "Tham lam đơn giản" },
  { id: "hinhluoi", label: "Lưới và bảng" },
];

const RAW: Mold[] = GOC_MOLDS;

const hardCount = new Map<string, number>();
const MOLDS: Mold[] = RAW.map((mold) => {
  const key = `${mold.cat}:${mold.diff}`;
  const index = hardCount.get(key) ?? 0;
  hardCount.set(key, index + 1);
  return { ...mold, hard: (index % 3) as 0 | 1 | 2 };
});

function catLabel(id: string): string {
  return CATS.find((cat) => cat.id === id)?.label ?? id;
}

type Meta = {
  id: string;
  mold: Mold;
  title: string;
  story: string[];
  diff: Diff;
  cat: CatId;
  hard: 0 | 1 | 2;
  dang: string;
};

const PROBLEMS: Meta[] = MOLDS.map((mold) => ({
  id: mold.id,
  mold,
  title: mold.title ?? mold.goal,
  story: mold.story ?? [mold.rule, `Em hãy viết chương trình ${mold.goal}.`],
  diff: mold.diff,
  cat: mold.cat,
  hard: mold.hard,
  dang: catLabel(mold.cat),
}));

const ID_SET = new Set(PROBLEMS.map((item) => item.id));
const POOLS = new Map<string, Meta[]>();
for (const item of PROBLEMS) {
  const key = `${item.cat}:${item.diff}`;
  const pool = POOLS.get(key) ?? [];
  pool.push(item);
  POOLS.set(key, pool);
}

export const BANK_TOTAL = PROBLEMS.length;

export function knownUsed(ids: readonly string[]): number {
  const seen = new Set<string>();
  for (const id of ids) if (ID_SET.has(id)) seen.add(id);
  return seen.size;
}

export function bankStats() {
  const byCat: Record<string, { label: string; de: number; tb: number; nc: number; total: number }> = {};
  for (const cat of CATS) byCat[cat.id] = { label: cat.label, de: 0, tb: 0, nc: 0, total: 0 };
  for (const item of PROBLEMS) {
    const row = byCat[item.cat]!;
    row[item.diff] += 1;
    row.total += 1;
  }
  return { total: PROBLEMS.length, molds: MOLDS.length, stories: PROBLEMS.length, byCat };
}

function edgeInput(shape: Shape, cap: number): string | null {
  const capN = Math.max(0, Math.floor(cap));
  switch (shape.k) {
    case "n": {
      const n = Math.min(shape.max, capN);
      return n >= shape.min ? `${n}\n` : null;
    }
    case "ab":
    case "abc":
    case "four": {
      const n = Math.min(shape.max, capN);
      if (n < shape.min) return null;
      const count = shape.k === "ab" ? 2 : shape.k === "abc" ? 3 : 4;
      return `${Array(count).fill(String(n)).join(" ")}\n`;
    }
    case "ab12": {
      const hi = Math.min(1_000_000_000_000, Math.max(1, capN));
      let text = String(hi);
      if (text.length > 12) text = "9".repeat(12);
      return `${text} ${text}\n`;
    }
    case "acn": {
      const n = Math.min(shape.max, Math.max(1, capN));
      return `9 9 ${n}\n`;
    }
    case "nmx": {
      const n = Math.min(shape.max, capN);
      if (n < shape.min) return null;
      return `${n} ${n} ${n}\n`;
    }
    case "arr": {
      const n = Math.min(shape.nMax, capN);
      if (n < shape.nMin) return null;
      return `${n}\n${Array(n).fill(String(shape.vMax)).join(" ")}\n`;
    }
    case "arrk": {
      const n = Math.min(shape.nMax, capN);
      if (n < shape.nMin) return null;
      return `${n} ${shape.kMax}\n${Array(n).fill(String(shape.vMax)).join(" ")}\n`;
    }
    case "str":
    case "chstr": {
      const n = Math.min(shape.max, capN);
      if (n < shape.min) return null;
      const letters = shape.abc.replace(/ /g, "");
      const ch = letters[0] || "a";
      return `${ch.repeat(n)}\n`;
    }
    case "kstr": {
      const n = Math.min(shape.sMax, capN);
      if (n < shape.sMin) return null;
      const k = Math.min(shape.kMax, Math.max(shape.kMin, Math.min(shape.kMax, n)));
      const ch = shape.abc[0] || "a";
      return `${k}\n${ch.repeat(n)}\n`;
    }
    case "letter": {
      const n = Math.min(shape.sMax, capN);
      if (n < shape.sMin) return null;
      return `a\n${"a".repeat(n)}\n`;
    }
    case "grid": {
      const n = Math.min(shape.max, capN);
      return n >= shape.min ? `${n} ${n}\n` : null;
    }
    case "mat": {
      const n = Math.min(shape.nMax, capN);
      if (n < shape.nMin) return null;
      const m = n;
      const row = Array(m).fill(String(shape.vMax)).join(" ");
      return `${n} ${m}\n${Array(n).fill(row).join("\n")}\n`;
    }
    case "hm":
      return `23 ${Math.min(59, capN)}\n`;
    case "hmk":
      return `23 59 ${Math.min(300, capN)}\n`;
    case "dates": {
      const m = Math.min(12, Math.max(1, capN));
      const days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
      return `1 1 ${days[m]} ${m}\n`;
    }
    case "iv": {
      const n = Math.min(shape.nMax, capN);
      if (n < shape.nMin) return null;
      const rows = Array.from({ length: n }, () => `0 ${Math.max(1, shape.tMax)}`);
      return `${n}\n${rows.join("\n")}\n`;
    }
    case "cook": {
      const n = Math.min(shape.nMax, Math.max(1, capN));
      const line = Array(n).fill(String(shape.vMax)).join(" ");
      return `${n}\n${line}\n${n}\n${line}\n`;
    }
    case "arrlr": {
      const n = Math.min(shape.nMax, Math.max(1, capN));
      return `${n}\n${Array(n).fill(String(shape.vMax)).join(" ")}\n1 ${n}\n`;
    }
    case "load": {
      const n = Math.min(shape.nMax, Math.max(1, capN));
      const rows = Array.from({ length: n }, () => `0 ${shape.vMax}`);
      return `${n} ${shape.vMax}\n${rows.join("\n")}\n`;
    }
    case "lr": {
      const r = Math.min(shape.max, capN);
      return r >= 1 ? `1 ${r}\n` : null;
    }
    case "flip": {
      const n = Math.min(shape.nMax, capN);
      return n >= 1 ? `${"1".repeat(n)}\n1 ${n}\n` : null;
    }
    case "big": {
      const d = Math.min(shape.digits, capN);
      return d >= 1 ? `${"9".repeat(d)}\n` : null;
    }
    default:
      return null;
  }
}

function uselessSample(shape: Shape, input: string): boolean {
  if (shape.k !== "arrk") return false;
  const [n, k] = norm(input).split("\n")[0]?.split(/\s+/).map(Number) ?? [];
  return (k ?? 0) > (n ?? 0);
}

function zeroAnswer(output: string): boolean {
  const text = norm(output);
  return text === "0" || /^0( 0)+$/.test(text);
}

function steadyInput(shape: Shape, cap: number): string | null {
  const lim = Math.max(1, Math.floor(cap));
  if (shape.k === "n") return `${Math.min(shape.max, Math.max(shape.min, lim))}\n`;
  if (shape.k === "arr") {
    const n = Math.min(shape.nMax, Math.max(shape.nMin, Math.min(lim, 6)));
    const v = Math.min(shape.vMax, Math.max(shape.vMin, 1));
    return `${n}\n${Array(n).fill(String(v)).join(" ")}\n`;
  }
  if (shape.k === "arrk") {
    const n = Math.min(shape.nMax, Math.max(shape.nMin, Math.min(lim, 6)));
    const k = Math.min(shape.kMax, Math.max(shape.kMin, n));
    const v = Math.min(shape.vMax, Math.max(shape.vMin, 1));
    return `${n} ${k}\n${Array(n).fill(String(v)).join(" ")}\n`;
  }
  if (shape.k === "str" || shape.k === "chstr") {
    const n = Math.min(shape.max, Math.max(shape.min, Math.min(lim, 6)));
    const letters = shape.abc.replace(/ /g, "") || "ab";
    return `${letters[0]!.repeat(n)}\n`;
  }
  return null;
}

function drawGoodSample(mold: Mold, rng: Rng, cap: number, seen: Set<string>, usedOut: Set<string>): TestCase | null {
  let fallback: TestCase | null = null;
  for (let i = 0; i < 240; i++) {
    const got = acceptCase(mold, makeInput(mold.shape, rng, cap), cap, seen);
    if (!got) continue;
    if (uselessSample(mold.shape, got.input)) {
      seen.delete(norm(got.input));
      continue;
    }
    const out = norm(got.output);
    if (usedOut.has(out)) {
      seen.delete(norm(got.input));
      continue;
    }
    if (zeroAnswer(got.output)) {
      fallback = fallback ?? got;
      seen.delete(norm(got.input));
      continue;
    }
    return got;
  }
  if (fallback && !usedOut.has(norm(fallback.output))) {
    seen.add(norm(fallback.input));
    return fallback;
  }
  return drawCase(mold, rng, cap, seen);
}

function acceptCase(mold: Mold, raw: string, cap: number, seen: Set<string>): TestCase | null {
  const key = norm(raw);
  if (!key || seen.has(key) || !inRange(mold.shape, key, cap)) return null;
  let output = "";
  try {
    output = mold.solve(key);
  } catch {
    return null;
  }
  if (output == null) return null;
  seen.add(key);
  return { input: `${key}\n`, output: String(output) };
}

function drawCase(mold: Mold, rng: Rng, cap: number, seen: Set<string>): TestCase | null {
  for (let i = 0; i < 80; i++) {
    const got = acceptCase(mold, makeInput(mold.shape, rng, cap), cap, seen);
    if (got) return got;
  }
  const edge = edgeInput(mold.shape, cap);
  if (edge) {
    const got = acceptCase(mold, edge, cap, seen);
    if (got) return got;
  }
  const shape = mold.shape;
  if ((shape.k === "n" || shape.k === "grid") && shape.max - shape.min <= 40) {
    const hi = Math.min(shape.max, cap);
    for (let n = shape.min; n <= hi; n++) {
      const raw = shape.k === "n" ? `${n}\n` : `${n} ${Math.min(n, hi)}\n`;
      const got = acceptCase(mold, raw, cap, seen);
      if (got) return got;
    }
  }
  return null;
}

function materialize(meta: Meta, rng: Rng, points: number, fileStem: string, index: number): Problem {
  const mold = meta.mold;
  const max = primaryMax(mold.shape);
  const bands = bandsFor(mold.diff, max);
  const seen = new Set<string>();
  const samples = [];
  const usedOut = new Set<string>();
  const exampleCap = Math.min(bands[1]!.cap, Math.max(bands[0]!.cap, Math.min(bands[1]!.cap, Math.max(bands[0]!.cap * 40, 80))));
  for (let i = 0; i < 2; i++) {
    let got = drawGoodSample(mold, rng, bands[0]!.cap, seen, usedOut);
    if (!got || usedOut.has(norm(got.output))) {
      got = drawGoodSample(mold, rng, exampleCap, seen, usedOut);
    }
    if (!got || usedOut.has(norm(got.output))) {
      const steady = steadyInput(mold.shape, bands[1]!.cap);
      if (steady) got = acceptCase(mold, steady, bands[1]!.cap, seen);
    }
    if (!got || usedOut.has(norm(got.output))) throw new Error(`Không tạo được ví dụ cho ${meta.id}`);
    usedOut.add(norm(got.output));
    samples.push({
      ...got,
      explain: mold.explain ? mold.explain(got.input, got.output) : explainOf(mold.idea, got.input, got.output),
    });
  }
  const subtasks = bands.map((band, bandIndex) => {
    const tests: TestCase[] = [];
    for (let i = 0; i < 4; i++) {
      const last = bandIndex === bands.length - 1 && i === 3;
      let got: TestCase | null = null;
      if (last) {
        const edge = edgeInput(mold.shape, band.cap);
        if (edge) got = acceptCase(mold, edge, band.cap, seen);
      }
      got = got ?? drawCase(mold, rng, band.cap, seen);
      if (!got) throw new Error(`Không tạo được test cho ${meta.id}`);
      tests.push(got);
    }
    return {
      label: `Subtest ${bandIndex + 1}`,
      percent: band.pct,
      note: `Các test này ứng với ${bandPhrase(mold.shape, band.cap)}.`,
      tests,
    };
  });
  return {
    index,
    points,
    fileStem,
    family: mold.id,
    title: meta.title,
    story: meta.story,
    ask: mold.goal,
    inputSpec: mold.inputSpec,
    outputSpec: mold.outputSpec,
    constraints: [
      `Có 40% số test ứng với ${bandPhrase(mold.shape, bands[0]!.cap)}; 60% số test còn lại ứng với ${bandPhrase(mold.shape, bands[1]!.cap)}.`,
      "Thời gian mỗi test không quá 2 giây.",
    ],
    samples,
    subtasks,
    python: mold.python,
    scratch: mold.scratch,
    idea: mold.idea,
    starter: starterFor(mold.shape),
    bankId: meta.id,
    dang: meta.dang,
    level: meta.diff,
  };
}

function pickMeta(rng: Rng, cat: CatId, diff: Diff, avoid?: readonly string[]): Meta {
  const pool = POOLS.get(`${cat}:${diff}`) ?? [];
  if (!pool.length) throw new Error(`Kho không có bài ${cat} mức ${diff}`);
  const banned = new Set(avoid ?? []);
  const fresh = pool.filter((item) => !banned.has(item.id));
  return rng.pick(fresh.length ? fresh : pool);
}

function slotsOf(diff: Diff): Diff[] {
  if (diff === "de") return ["de", "de", "de", "tb"];
  if (diff === "tb") return ["de", "tb", "tb", "nc"];
  return ["tb", "nc", "nc", "nc"];
}

const RANK: Record<Diff, number> = { de: 0, tb: 1, nc: 2 };

export function createExam(opts: { seed: number; diff: Diff; khung: Khung; avoid?: readonly string[] }): Exam {
  const rng = makeRng(opts.seed >>> 0 || 1);
  const khung = khungOf(opts.khung);
  const cats = rng.shuffle(CATS).slice(0, 4);
  const picked = cats.map((cat, index) => pickMeta(rng, cat.id, slotsOf(opts.diff)[index]!, opts.avoid));
  picked.sort((a, b) => RANK[a.diff] - RANK[b.diff] || a.hard - b.hard || (a.id < b.id ? -1 : 1));
  const problems = picked.map((meta, index) => materialize(meta, rng, khung.points[index] ?? 2.5, `Bai${index + 1}`, index + 1));
  return {
    id: examCodeOf(opts.seed),
    seed: opts.seed,
    diff: opts.diff,
    khung: opts.khung,
    minutes: khung.minutes,
    headline: khung.headline,
    org: khung.org,
    total: problems.reduce((sum, problem) => sum + problem.points, 0),
    problems,
    mode: "de4",
    category: null,
  };
}

export function createPractice(opts: { seed: number; category: CatId; diff?: Diff; avoid?: readonly string[] }): Exam {
  const rng = makeRng(opts.seed >>> 0 || 1);
  const diff = opts.diff ?? "tb";
  const meta = pickMeta(rng, opts.category, diff, opts.avoid);
  const problem = materialize(meta, rng, 10, "Bai1", 1);
  return {
    id: examCodeOf(opts.seed),
    seed: opts.seed,
    diff,
    khung: "phuong",
    minutes: 30,
    headline: "LUYỆN TẬP THEO DẠNG",
    org: `LUYỆN TẬP — ${catLabel(opts.category).toUpperCase()}`,
    total: 10,
    problems: [problem],
    mode: "luyen",
    category: opts.category,
  };
}

export function checkScratch(src: string): string {
  const body = src.replace(/\r/g, "").split("\n").filter((line) => line.trim().length > 0);
  let index = 0;
  while (body[index]?.trimStart().startsWith("Tạo ")) index += 1;
  if (body[index] !== "khi bấm vào lá cờ xanh") return "Chưa bắt đầu bằng khi bấm vào lá cờ xanh";
  let depth = 1;
  let said = false;
  for (let lineIndex = index + 1; lineIndex < body.length; lineIndex++) {
    const raw = body[lineIndex]!;
    const spaces = raw.match(/^ */)?.[0].length ?? 0;
    if (spaces % 4 !== 0) return `Thụt lề không chia hết cho 4: ${raw.trim()}`;
    const level = spaces / 4;
    const text = raw.trim();
    if (text === "(hết lặp)" || text === "(hết nếu)") {
      if (depth <= 0 || level !== depth - 1) return `Dòng kết thúc sai chỗ: ${text}`;
      depth -= 1;
      continue;
    }
    if (text === "không thì") return "Nhánh không thì bỏ trống";
    if (level !== depth) return `Thụt lề sai: ${text}`;
    if (text.startsWith("lặp") || text.startsWith("nếu")) depth += 1;
    if (text.startsWith("nói")) said = true;
  }
  if (depth !== 1) return "Còn khối lặp hoặc nếu chưa có dòng kết thúc";
  if (!said) return "Thiếu khối nói";
  return "";
}

function hashId(id: string): number {
  let hash = 2166136261;
  for (let i = 0; i < id.length; i++) hash = Math.imul(hash ^ id.charCodeAt(i), 16777619);
  return hash >>> 0 || 1;
}

export function buildAllCases(): { id: string; python: string; tests: TestCase[] }[] {
  return PROBLEMS.map((meta) => {
    const problem = materialize(meta, makeRng(hashId(meta.id)), 1, "Bai1", 1);
    return {
      id: meta.id,
      python: meta.mold.python,
      tests: [...problem.samples.map((sample) => ({ input: sample.input, output: sample.output })), ...problem.subtasks.flatMap((sub) => sub.tests)],
    };
  });
}

function overEasy(shape: Shape): boolean {
  if (shape.k === "big") return shape.digits > 6;
  if (shape.k === "acn") return shape.max > 1_000_000;
  return primaryMax(shape) > 1_000_000;
}

export function selfCheck(): string[] {
  const errors: string[] = [];
  const push = (text: string) => {
    if (errors.length < 40) errors.push(text);
  };
  if (PROBLEMS.length < 500) push(`Kho chỉ có ${PROBLEMS.length} bài gốc`);
  if (MOLDS.length !== PROBLEMS.length) push("Mỗi bài gốc phải là một thuật toán, không nhân câu chuyện");
  const titles = new Set<string>();
  const stories = new Set<string>();
  const pyBodies = new Set<string>();
  const neg = /(^|[\s])-\d/;
  for (const mold of MOLDS) {
    const scratchError = checkScratch(mold.scratch);
    if (scratchError) push(`${mold.id}: ${scratchError}`);
    if (mold.scratch.split("\n").some((line) => line.trim() === "không thì")) push(`${mold.id}: nhánh không thì trống`);
    const pyKey = mold.python.replace(/\s+/g, "");
    if (pyBodies.has(pyKey)) push(`Trùng thuật toán: ${mold.id}`);
    pyBodies.add(pyKey);
    const storyText = (mold.story ?? []).join(" ");
    const storyWords = storyText.split(/\s+/).filter(Boolean);
    if (storyWords.length < 60 || storyWords.length > 120) push(`${mold.id}: câu chuyện ${storyWords.length} chữ`);
    const storyCount = mold.story?.length ?? 0;
    if (storyCount < 4 || storyCount > 6) push(`${mold.id}: câu chuyện ${storyCount} câu`);
    const lowStory = storyText.toLowerCase();
    for (const ban of ["đang giải bài", "gặp bài ", "mở vở", "cần làm xong"]) {
      if (lowStory.includes(ban)) push(`${mold.id}: còn câu khung`);
    }
    const bandPair = bandsFor(mold.diff, primaryMax(mold.shape));
    if (bandPair[0] && bandPair[1] && bandPair[0].cap === bandPair[1].cap && primaryMax(mold.shape) > 1) {
      push(`${mold.id}: hai subtest cùng giới hạn`);
    }
    if ((mold.diff === "de" || mold.diff === "tb") && overEasy(mold.shape)) push(`${mold.id}: dễ hoặc trung bình vượt giới hạn`);
    if (mold.diff === "nc" && bandsFor(mold.diff, primaryMax(mold.shape))[0]?.pct !== 40) push(`${mold.id}: nâng cao thiếu subtest 40%`);
  }
  for (const cat of CATS) {
    const count = MOLDS.filter((mold) => mold.cat === cat.id).length;
    const share = count / PROBLEMS.length;
    if (share < 0.1 || share > 0.2) push(`${cat.label} chiếm ${Math.round(share * 100)}%, cần 10–20%`);
    for (const diff of ["de", "tb", "nc"] as const) {
      const group = MOLDS.filter((mold) => mold.cat === cat.id && mold.diff === diff);
      if (!group.length) push(`${cat.label} thiếu mức ${diff}`);
      const hards = new Set(group.map((mold) => mold.hard));
      if (group.length >= 3 && hards.size < 3) push(`${cat.label} ${diff} chưa đủ ba nấc khó`);
    }
  }
  for (const item of PROBLEMS) {
    if (titles.has(item.title)) push(`Trùng tên bài: ${item.title}`);
    titles.add(item.title);
    const story = item.story.join("\n");
    if (stories.has(story)) push(`Trùng câu chuyện: ${item.title}`);
    stories.add(story);
  }
  for (let i = 1; i <= 100000; i++) {
    const code = examCodeOf(i);
    if (code.includes("undefined") || !/^A1-[A-Z0-9]{4}$/.test(code)) {
      push(`Mã đề hỏng ở ${i}: ${code}`);
      break;
    }
  }
  for (const meta of PROBLEMS) {
    try {
      const problem = materialize(meta, makeRng(hashId(meta.id)), 1, "Bai1", 1);
      const seen = new Set<string>();
      const bands = bandsFor(meta.mold.diff, primaryMax(meta.mold.shape));
      const checkOne = (input: string, output: string, cap: number, where: string) => {
        const key = norm(input);
        if (seen.has(key)) push(`${meta.id} ${where}: test trùng`);
        seen.add(key);
        if (!inRange(meta.mold.shape, key, cap)) push(`${meta.id} ${where}: test ngoài giới hạn`);
        const data = key.replace(/\n/g, " ");
        const result = norm(output).replace(/\n/g, " | ");
        if (neg.test(data) || neg.test(result)) push(`${meta.id} ${where}: có số âm`);
        return { data, result };
      };
      problem.samples.forEach((sample, index) => {
        const { data, result } = checkOne(sample.input, sample.output, bands[1]!.cap, `ví dụ ${index + 1}`);
        if (!sample.explain.includes(data) || !sample.explain.includes(result)) push(`${meta.id} ví dụ ${index + 1}: giải thích không khớp số liệu`);
        if (neg.test(sample.explain)) push(`${meta.id} ví dụ ${index + 1}: lời giải thích có số âm`);
        const bits = sample.explain.split(/[.!?]/).filter((part) => part.trim().length > 8);
        if (bits.length < 2) push(`${meta.id} ví dụ ${index + 1}: giải thích quá ngắn`);
      });
      if (problem.samples.length === 2 && norm(problem.samples[0]!.output) === norm(problem.samples[1]!.output)) {
        push(`${meta.id}: hai ví dụ cùng đáp án`);
      }
      const limitLine = problem.constraints.join(" ");
      if (!limitLine.includes("40%") || !limitLine.includes("60%")) push(`${meta.id}: giới hạn chưa tách 40/60`);
      if (limitLine.includes("Số chính của test không vượt quá")) push(`${meta.id}: còn câu giới hạn chung`);
      problem.subtasks.forEach((sub, index) => {
        const cap = bands[index]?.cap ?? primaryMax(meta.mold.shape);
        sub.tests.forEach((test, testIndex) => checkOne(test.input, test.output, cap, `${sub.label}.${testIndex + 1}`));
      });
    } catch (err) {
      push(err instanceof Error ? err.message : `${meta.id} lỗi khi tạo test`);
    }
  }
  for (const diff of ["de", "tb", "nc"] as const) {
    for (const khung of ["phuong", "thanhpho", "tinh"] as const) {
      try {
        const exam = createExam({ seed: 1000 + RANK[diff] * 10 + khung.length, diff, khung });
        if (exam.problems.length !== 4) push(`Đề ${diff}/${khung} không đủ 4 bài`);
        const names = new Set(exam.problems.map((problem) => problem.dang));
        if (names.size !== 4) push(`Đề ${diff}/${khung} chưa đủ 4 dạng`);
        for (let i = 1; i < exam.problems.length; i++) {
          const prev = RANK[exam.problems[i - 1]!.level ?? "de"];
          const next = RANK[exam.problems[i]!.level ?? "de"];
          if (next < prev) push(`Đề ${diff}/${khung} không tăng dần độ khó`);
        }
      } catch (err) {
        push(err instanceof Error ? err.message : `Không tạo được đề ${diff}`);
      }
    }
  }
  return errors;
}
