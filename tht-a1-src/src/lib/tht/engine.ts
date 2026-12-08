export type Diff = "de" | "tb" | "nc";
export type Khung = "phuong" | "thanhpho" | "tinh";

export type Sample = { input: string; output: string; explain: string };
export type TestCase = { input: string; output: string };
export type Subtask = { label: string; percent: number; note: string; tests: TestCase[] };
export type Block = { k: "hat" | "ask" | "set" | "say" | "if" | "rep" | "note"; t: string };

export type Built = {
  family: string;
  title: string;
  story: string[];
  ask?: string;
  inputSpec: string;
  outputSpec: string;
  constraints: string[];
  samples: Sample[];
  subtasks: Subtask[];
  python: string;
  scratch: string | Block[];
  idea: string;
  starter: string;
  bankId?: string;
  dang?: string;
  level?: Diff;
};

export type Problem = Built & { index: number; points: number; fileStem: string };

/** Lời giải Scratch: mỗi khối một dòng, thân khối thụt 4 dấu cách. */
export function formatScratch(src: string | Block[] | undefined): string {
  if (!src) return "";
  if (typeof src === "string") return src.endsWith("\n") ? src : `${src}\n`;
  const out: string[] = [];
  const emit = (text: string, level: number) => {
    const pad = "    ".repeat(level);
    const branch = text.match(/^(nếu .+?) thì (.+)$/);
    if (branch) {
      out.push(`${pad}${branch[1]} thì`);
      emit(branch[2]!, level + 1);
      return;
    }
    const loop = text.match(/^(lặp [^:]+):\s*(.+)$/);
    if (loop) {
      out.push(`${pad}${loop[1]}`);
      emit(loop[2]!, level + 1);
      return;
    }
    out.push(`${pad}${text}`);
  };
  for (const block of src) {
    if (block.k === "note") continue;
    if (block.k === "hat") {
      out.push(block.t);
      continue;
    }
    emit(block.t, 1);
  }
  return `${out.join("\n").replace(/\n{3,}/g, "\n\n").replace(/^\n+|\n+$/g, "")}\n`;
}

export type Exam = {
  id: string;
  seed: number;
  diff: Diff;
  khung: Khung;
  minutes: number;
  headline: string;
  org: string;
  total: number;
  problems: Problem[];
  mode?: "de4" | "luyen";
  category?: string | null;
};

export type Rng = {
  next: () => number;
  int: (lo: number, hi: number) => number;
  pick: <T>(xs: readonly T[]) => T;
  shuffle: <T>(xs: readonly T[]) => T[];
};

const PAD = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";

export function makeRng(seed: number): Rng {
  let a = seed >>> 0 || 1;
  const next = () => {
    a = (Math.imul(a, 1664525) + 1013904223) >>> 0;
    return a / 4294967296;
  };
  return {
    next,
    int(lo, hi) {
      return lo + Math.floor(next() * (hi - lo + 1));
    },
    pick(xs) {
      return xs[Math.floor(next() * xs.length)]!;
    },
    shuffle(xs) {
      const arr = [...xs];
      for (let i = arr.length - 1; i > 0; i--) {
        const j = Math.floor(next() * (i + 1));
        const t = arr[i]!;
        arr[i] = arr[j]!;
        arr[j] = t;
      }
      return arr;
    },
  };
}

export function norm(s: string): string {
  return s
    .replace(/\r\n/g, "\n")
    .replace(/\r/g, "\n")
    .split("\n")
    .map((line) => line.trimEnd())
    .join("\n")
    .trim();
}

export function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

export function fmtInt(n: number | bigint): string {
  const raw = typeof n === "bigint" ? n.toString() : String(Math.trunc(n));
  const neg = raw.startsWith("-");
  const digits = neg ? raw.slice(1) : raw;
  return `${neg ? "-" : ""}${digits.replace(/\B(?=(\d{3})+(?!\d))/g, " ")}`;
}

export function fmtPoint(n: number): string {
  const rounded = round2(Math.abs(n));
  const text = Number.isInteger(rounded) ? String(rounded) : String(rounded).replace(".", ",");
  const [whole, frac] = text.split(",");
  const body = `${whole!.replace(/\B(?=(\d{3})+(?!\d))/g, " ")}${frac ? `,${frac}` : ""}`;
  return n < 0 ? `-${body}` : body;
}

export const DIFFS: { id: Diff; label: string; hint: string }[] = [
  { id: "de", label: "Dễ", hint: "Vòng lặp và rẽ nhánh, số nhỏ, làm tay được" },
  { id: "tb", label: "Trung bình", hint: "Vài bước xử lý, dữ liệu vừa, có subtest khó hơn" },
  { id: "nc", label: "Nâng cao", hint: "Subtest cuối số rất lớn, cần công thức" },
];

export const KHUNGS: { id: Khung; label: string; minutes: number; points: number[]; org: string; headline: string }[] = [
  {
    id: "phuong",
    label: "Cấp phường",
    minutes: 90,
    points: [2.5, 2.5, 2.5, 2.5],
    org: "HỘI THI TIN HỌC TRẺ CẤP PHƯỜNG",
    headline: "ĐỀ THI BẢNG A1 – KHỐI TIỂU HỌC",
  },
  {
    id: "thanhpho",
    label: "Cấp thành phố",
    minutes: 100,
    points: [2.5, 2.5, 2.5, 2.5],
    org: "HỘI THI TIN HỌC TRẺ THÀNH PHỐ ĐÀ NẴNG",
    headline: "ĐỀ THI BẢNG A1 – CẤP TIỂU HỌC",
  },
  {
    id: "tinh",
    label: "Cấp tỉnh",
    minutes: 100,
    points: [20, 20, 30, 30],
    org: "HỘI THI TIN HỌC TRẺ CẤP TỈNH",
    headline: "ĐỀ THI BẢNG A1 – TIỂU HỌC",
  },
];

export function khungOf(id: Khung) {
  return KHUNGS.find((k) => k.id === id) ?? KHUNGS[0]!;
}

function examCode(seed: number): string {
  let x = seed >>> 0 || 1;
  let s = "";
  for (let i = 0; i < 4; i++) {
    s += PAD[x % PAD.length];
    x = (Math.floor(x / PAD.length) ^ (x * 17 + 9)) >>> 0;
  }
  return `A1-${s}`;
}

export function examCodeOf(seed: number): string {
  return examCode(seed);
}

export function accepts(_family: string, _input: string, actual: string, expected: string): boolean {
  const tidy = (s: string) =>
    s
      .replace(/\r\n/g, "\n")
      .replace(/\r/g, "\n")
      .split("\n")
      .map((line) => line.trimEnd())
      .join("\n")
      .trim();
  return tidy(actual) === tidy(expected);
}

export {
  CATS,
  BANK_TOTAL,
  bankStats,
  knownUsed,
  createExam,
  createPractice,
  selfCheck,
  checkScratch,
  type CatId,
} from "./bank";
