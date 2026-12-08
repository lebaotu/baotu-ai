import type { Diff, Rng } from "./engine";
import { fmtInt, norm } from "./engine";

export type CatId = "sohoc" | "doisong" | "dayso" | "xau" | "demtohop" | "mophong" | "thamlam" | "hinhluoi";

export type Shape =
  | { k: "n"; min: number; max: number }
  | { k: "ab"; min: number; max: number }
  | { k: "abc"; min: number; max: number }
  | { k: "arr"; nMin: number; nMax: number; vMin: number; vMax: number }
  | { k: "arrk"; nMin: number; nMax: number; vMin: number; vMax: number; kMin: number; kMax: number }
  | { k: "str"; min: number; max: number; abc: string }
  | { k: "chstr"; min: number; max: number; abc: string }
  | { k: "grid"; min: number; max: number }
  | { k: "mat"; nMin: number; nMax: number; vMin: number; vMax: number; square?: boolean }
  | { k: "hm" }
  | { k: "hmk" }
  | { k: "dates" }
  | { k: "iv"; nMin: number; nMax: number; tMax: number }
  | { k: "cook"; nMax: number; vMax: number }
  | { k: "arrlr"; nMax: number; vMax: number }
  | { k: "load"; nMax: number; vMax: number }
  | { k: "lr"; max: number }
  | { k: "flip"; nMax: number }
  | { k: "big"; digits: number }
  | { k: "kstr"; kMin: number; kMax: number; sMin: number; sMax: number; abc: string }
  | { k: "letter"; sMin: number; sMax: number }
  | { k: "four"; min: number; max: number }
  | { k: "ab12" }
  | { k: "acn"; max: number }
  | { k: "nmx"; min: number; max: number };

export type Mold = {
  id: string;
  cat: CatId;
  diff: Diff;
  hard: 0 | 1 | 2;
  vat: string;
  goal: string;
  rule: string;
  idea: string;
  inputSpec: string;
  outputSpec: string;
  shape: Shape;
  solve: (input: string) => string;
  python: string;
  scratch: string;
  title?: string;
  story?: string[];
  explain?: (input: string, output: string) => string;
};

export function ind(level: number, text: string): string {
  return `${"    ".repeat(level)}${text}`;
}

export function S(vars: string, lines: string[]): string {
  return [`Tạo biến: ${vars}`, "khi bấm vào lá cờ xanh", ...lines].join("\n");
}

export function intsOf(input: string): number[] {
  const out: number[] = [];
  for (const tok of norm(input).split(/\s+/)) {
    if (/^-?\d+$/.test(tok)) out.push(Number(tok));
  }
  return out;
}

export function bigsOf(input: string): bigint[] {
  const out: bigint[] = [];
  for (const tok of norm(input).split(/\s+/)) {
    if (/^-?\d+$/.test(tok)) out.push(BigInt(tok));
  }
  return out;
}

export function textLines(input: string): string[] {
  return norm(input).split("\n");
}

const MD = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];

export function dayOfYear(day: number, month: number): number {
  let s = day;
  for (let m = 1; m < month; m++) s += MD[m]!;
  return s;
}

function randInt(rng: Rng, lo: number, hi: number): number {
  if (hi < lo) return lo;
  if (hi <= 1_000_000_000) return rng.int(lo, hi);
  const span = hi - lo;
  const pick = Math.floor(rng.next() * (span + 1));
  return lo + pick;
}

function randToken(rng: Rng, abc: string, len: number): string {
  let s = "";
  for (let i = 0; i < len; i++) s += abc[rng.int(0, abc.length - 1)];
  return s;
}

function randBig(rng: Rng, digits: number): string {
  let s = String(rng.int(1, 9));
  for (let i = 1; i < digits; i++) s += String(rng.int(0, 9));
  return s;
}

export function primaryMax(shape: Shape): number {
  switch (shape.k) {
    case "n":
    case "ab":
    case "abc":
    case "four":
    case "lr":
      return shape.max;
    case "arr":
    case "arrk":
      return shape.nMax;
    case "str":
    case "chstr":
      return shape.max;
    case "kstr":
      return shape.sMax;
    case "letter":
      return shape.sMax;
    case "grid":
      return shape.max;
    case "mat":
      return shape.nMax;
    case "hm":
    case "hmk":
      return shape.k === "hm" ? 59 : 300;
    case "dates":
      return 12;
    case "iv":
    case "cook":
    case "arrlr":
    case "load":
    case "flip":
      return shape.nMax;
    case "big":
      return shape.digits;
    case "ab12":
      return 1_000_000_000_000;
    case "acn":
      return shape.max;
    case "nmx":
      return shape.max;
    default:
      return 20;
  }
}

export function bandsFor(diff: Diff, max: number): { pct: number; cap: number }[] {
  const top = Math.max(1, Math.floor(max));
  let small = Math.min(30, top);
  if (small >= top) {
    small = top >= 10 ? top - 4 : Math.max(1, top - 1);
  }
  if (small >= top) small = Math.max(1, top - 1);
  if (small < 1) small = 1;
  return [
    { pct: 40, cap: small },
    { pct: 60, cap: top },
  ];
}

export function bandPhrase(shape: Shape, cap: number): string {
  const capN = Math.max(1, Math.floor(cap));
  const hi = (max: number) => fmtInt(Math.min(max, capN));
  switch (shape.k) {
    case "n":
      return `n từ ${fmtInt(shape.min)} đến ${hi(shape.max)}`;
    case "ab":
    case "abc":
    case "four":
      return `mỗi số từ ${fmtInt(shape.min)} đến ${hi(shape.max)}`;
    case "arr":
      return `số phần tử từ ${fmtInt(shape.nMin)} đến ${hi(shape.nMax)}, mỗi phần tử từ ${fmtInt(shape.vMin)} đến ${fmtInt(shape.vMax)}`;
    case "arrk":
      return `n từ ${fmtInt(shape.nMin)} đến ${hi(shape.nMax)}`;
    case "str":
    case "chstr":
      return `độ dài xâu từ ${fmtInt(shape.min)} đến ${hi(shape.max)}`;
    case "kstr":
      return `xâu dài từ ${fmtInt(shape.sMin)} đến ${hi(shape.sMax)}`;
    case "letter":
      return `câu dài từ ${fmtInt(shape.sMin)} đến ${hi(shape.sMax)}`;
    case "grid":
      return `mỗi chiều từ ${fmtInt(shape.min)} đến ${hi(shape.max)}`;
    case "mat":
      return `số dòng và số cột từ ${fmtInt(shape.nMin)} đến ${hi(shape.nMax)}`;
    case "hm":
      return `giờ từ 0 đến 23 và phút từ 0 đến ${Math.min(59, capN)}`;
    case "hmk":
      return `giờ từ 0 đến 23, phút từ 0 đến 59, số phút cộng thêm từ 0 đến ${Math.min(300, capN)}`;
    case "dates":
      return `tháng từ 1 đến ${Math.min(12, capN)}, ngày hợp lệ trong năm không nhuận`;
    case "iv":
      return `số đoạn từ ${fmtInt(shape.nMin)} đến ${hi(shape.nMax)}`;
    case "cook":
      return `mỗi dãy có từ 1 đến ${hi(shape.nMax)} số`;
    case "arrlr":
      return `n từ 1 đến ${hi(shape.nMax)}`;
    case "lr":
      return `R từ 1 đến ${hi(shape.max)}`;
    case "big":
      return `số có từ 1 đến ${Math.min(shape.digits, capN)} chữ số`;
    case "acn":
      return `n từ 1 đến ${hi(shape.max)}, với a và c từ 2 đến 9`;
    case "nmx":
      return `n và m từ ${fmtInt(shape.min)} đến ${hi(shape.max)}`;
    default:
      return `miền dữ liệu thu hẹp theo mức ${fmtInt(capN)}`;
  }
}

export function makeInput(shape: Shape, rng: Rng, cap: number): string {
  const lim = (max: number, min = 1) => Math.max(min, Math.min(max, cap));
  switch (shape.k) {
    case "n":
      return `${randInt(rng, shape.min, lim(shape.max, shape.min))}\n`;
    case "ab":
      return `${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))}\n`;
    case "abc":
      return `${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))}\n`;
    case "four":
      return `${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))}\n`;
    case "arr": {
      const n = randInt(rng, shape.nMin, lim(shape.nMax, shape.nMin));
      const nums = Array.from({ length: n }, () => randInt(rng, shape.vMin, shape.vMax));
      return `${n}\n${nums.join(" ")}\n`;
    }
    case "arrk": {
      const n = randInt(rng, shape.nMin, lim(shape.nMax, shape.nMin));
      const k = randInt(rng, shape.kMin, shape.kMax);
      const nums = Array.from({ length: n }, () => randInt(rng, shape.vMin, shape.vMax));
      return `${n} ${k}\n${nums.join(" ")}\n`;
    }
    case "str":
    case "chstr": {
      const n = randInt(rng, shape.min, lim(shape.max, shape.min));
      const abc = shape.abc;
      let s = randToken(rng, abc, n);
      if (shape.k === "chstr") {
        const words = Math.max(1, Math.floor(n / 4));
        const parts: string[] = [];
        let left = n;
        const letters = abc.replace(/ /g, "") || "abcdefghijklmnopqrstuvwxyz";
        for (let i = 0; i < words && left > 0; i++) {
          const take = Math.max(1, Math.min(left, rng.int(1, 4)));
          parts.push(randToken(rng, letters, take));
          left -= take;
          if (left > 0 && i < words - 1) left -= 1;
        }
        s = parts.join(" ");
        if (s.length > lim(shape.max, shape.min)) s = s.slice(0, lim(shape.max, shape.min));
        if (s.length < shape.min) s = randToken(rng, letters, shape.min);
      }
      return `${s}\n`;
    }
    case "kstr": {
      const n = randInt(rng, shape.sMin, Math.max(shape.sMin, Math.min(shape.sMax, cap)));
      const k = randInt(rng, shape.kMin, Math.min(shape.kMax, n));
      return `${k}\n${randToken(rng, shape.abc, n)}\n`;
    }
    case "letter": {
      const letters = "abcdefghijklmnopqrstuvwxyz";
      const ch = letters[rng.int(0, 25)];
      const n = randInt(rng, shape.sMin, Math.max(shape.sMin, Math.min(shape.sMax, cap)));
      const words = Math.max(1, Math.floor(n / 4));
      const parts: string[] = [];
      for (let i = 0; i < words; i++) parts.push(randToken(rng, letters, rng.int(1, 4)));
      let s = parts.join(" ");
      if (s.length > n) s = s.slice(0, n);
      if (s.length < shape.sMin) s = randToken(rng, letters, shape.sMin);
      return `${ch}\n${s}\n`;
    }
    case "grid":
      return `${randInt(rng, shape.min, lim(shape.max, shape.min))} ${randInt(rng, shape.min, lim(shape.max, shape.min))}\n`;
    case "mat": {
      const n = randInt(rng, shape.nMin, lim(shape.nMax, shape.nMin));
      const m = shape.square ? n : randInt(rng, shape.nMin, lim(shape.nMax, shape.nMin));
      const rows = Array.from({ length: n }, () =>
        Array.from({ length: m }, () => randInt(rng, shape.vMin, shape.vMax)).join(" "),
      );
      return `${n} ${m}\n${rows.join("\n")}\n`;
    }
    case "hm": {
      const mmax = Math.min(59, Math.max(0, cap));
      return `${rng.int(0, 23)} ${rng.int(0, mmax)}\n`;
    }
    case "hmk": {
      const kmax = Math.min(300, Math.max(0, cap));
      return `${rng.int(0, 23)} ${rng.int(0, 59)} ${rng.int(0, kmax)}\n`;
    }
    case "dates": {
      const mcap = Math.min(12, Math.max(1, cap));
      const m1 = rng.int(1, mcap);
      const d1 = rng.int(1, MD[m1]!);
      let m2 = rng.int(m1, mcap);
      let d2 = rng.int(1, MD[m2]!);
      if (m2 === m1 && d2 < d1) d2 = d1;
      return `${d1} ${m1} ${d2} ${m2}\n`;
    }
    case "iv": {
      const n = randInt(rng, shape.nMin, lim(shape.nMax, shape.nMin));
      const rows = Array.from({ length: n }, () => {
        const l = rng.int(0, shape.tMax - 1);
        const r = rng.int(l + 1, shape.tMax);
        return `${l} ${r}`;
      });
      return `${n}\n${rows.join("\n")}\n`;
    }
    case "cook": {
      const n = randInt(rng, 1, lim(shape.nMax, 1));
      const m = randInt(rng, 1, lim(shape.nMax, 1));
      const g = Array.from({ length: n }, () => randInt(rng, 1, shape.vMax)).join(" ");
      const s = Array.from({ length: m }, () => randInt(rng, 1, shape.vMax)).join(" ");
      return `${n}\n${g}\n${m}\n${s}\n`;
    }
    case "arrlr": {
      const n = randInt(rng, 1, lim(shape.nMax, 1));
      const nums = Array.from({ length: n }, () => randInt(rng, 0, shape.vMax));
      const l = rng.int(1, n);
      const r = rng.int(l, n);
      return `${n}\n${nums.join(" ")}\n${l} ${r}\n`;
    }
    case "load": {
      const n = randInt(rng, 1, lim(shape.nMax, 1));
      const rows = Array.from({ length: n }, () => `${rng.int(0, shape.vMax)} ${rng.int(0, shape.vMax)}`);
      return `${n} ${rng.int(1, shape.vMax)}\n${rows.join("\n")}\n`;
    }
    case "lr": {
      const hi = lim(shape.max, 1);
      const l = randInt(rng, 1, hi);
      const r = randInt(rng, l, hi);
      return `${l} ${r}\n`;
    }
    case "flip": {
      const n = randInt(rng, 1, lim(shape.nMax, 1));
      const s = randToken(rng, "01", n);
      const l = rng.int(1, n);
      const r = rng.int(l, n);
      return `${s}\n${l} ${r}\n`;
    }
    case "big": {
      const d = randInt(rng, 1, lim(shape.digits, 1));
      return `${randBig(rng, d)}\n`;
    }
    case "ab12": {
      const hi = Math.min(1_000_000_000_000, Math.max(1, cap));
      const one = () => {
        for (let t = 0; t < 30; t++) {
          const digits = String(hi).length;
          const raw = randBig(rng, rng.int(1, digits));
          if (BigInt(raw) <= BigInt(hi)) return raw;
        }
        return String(hi);
      };
      return `${one()} ${one()}\n`;
    }
    case "acn": {
      const n = randInt(rng, 1, lim(shape.max, 1));
      return `${rng.int(2, 9)} ${rng.int(2, 9)} ${n}\n`;
    }
    case "nmx": {
      const n = randInt(rng, shape.min, lim(shape.max, shape.min));
      const m = randInt(rng, shape.min, lim(shape.max, shape.min));
      const x = randInt(rng, 1, m);
      return `${n} ${m} ${x}\n`;
    }
    default:
      return "1\n";
  }
}

export function inRange(shape: Shape, input: string, cap: number): boolean {
  const lim = Math.max(1, cap);
  const raw = norm(input);
  if (!raw) return false;
  try {
    switch (shape.k) {
      case "n": {
        if (!/^-?\d+$/.test(raw)) return false;
        const n = Number(raw);
        return n >= shape.min && n <= shape.max && n <= cap;
      }
      case "ab":
      case "abc":
      case "four": {
        const xs = raw.split(/\s+/).map(Number);
        const need = shape.k === "ab" ? 2 : shape.k === "abc" ? 3 : 4;
        return xs.length === need && xs.every((n) => n >= shape.min && n <= shape.max && n <= cap);
      }
      case "arr": {
        const lines = raw.split("\n");
        const n = Number(lines[0]);
        const xs = (lines[1] ?? "").split(/\s+/).filter(Boolean).map(Number);
        return n >= shape.nMin && n <= shape.nMax && n <= cap && xs.length === n && xs.every((v) => v >= shape.vMin && v <= shape.vMax);
      }
      case "arrk": {
        const lines = raw.split("\n");
        const [n, k] = (lines[0] ?? "").split(/\s+/).map(Number);
        const xs = (lines[1] ?? "").split(/\s+/).filter(Boolean).map(Number);
        return n! >= shape.nMin && n! <= shape.nMax && n! <= cap && k! >= shape.kMin && k! <= shape.kMax && xs.length === n && xs.every((v) => v >= shape.vMin && v <= shape.vMax);
      }
      case "str":
      case "chstr":
        return raw.length >= shape.min && raw.length <= shape.max && raw.length <= cap && [...raw].every((c) => shape.abc.includes(c) || (shape.k === "chstr" && c === " "));
      case "kstr": {
        const lines = raw.split("\n");
        const k = Number(lines[0]);
        const s = lines[1] ?? "";
        return lines.length === 2 && k >= shape.kMin && k <= shape.kMax && k <= s.length && s.length >= shape.sMin && s.length <= shape.sMax && s.length <= cap && [...s].every((c) => shape.abc.includes(c));
      }
      case "letter": {
        const lines = raw.split("\n");
        const ch = lines[0] ?? "";
        const s = lines[1] ?? "";
        return lines.length === 2 && /^[a-z]$/.test(ch) && s.length >= shape.sMin && s.length <= shape.sMax && s.length <= cap && [...s].every((c) => c === " " || (c >= "a" && c <= "z"));
      }
      case "grid": {
        const [a, b] = raw.split(/\s+/).map(Number);
        return a! >= shape.min && b! >= shape.min && a! <= shape.max && b! <= shape.max && a! <= cap && b! <= cap;
      }
      case "mat": {
        const lines = raw.split("\n");
        const [n, m] = (lines[0] ?? "").split(/\s+/).map(Number);
        if (n! < shape.nMin || m! < shape.nMin || n! > shape.nMax || m! > shape.nMax || n! > cap || m! > cap) return false;
        if (shape.square && n !== m) return false;
        if (lines.length !== n! + 1) return false;
        for (let i = 1; i <= n!; i++) {
          const xs = lines[i]!.split(/\s+/).filter(Boolean).map(Number);
          if (xs.length !== m || xs.some((v) => v < shape.vMin || v > shape.vMax)) return false;
        }
        return true;
      }
      case "hm": {
        const [h, m] = raw.split(/\s+/).map(Number);
        return h! >= 0 && h! <= 23 && m! >= 0 && m! <= Math.min(59, cap);
      }
      case "hmk": {
        const [h, m, k] = raw.split(/\s+/).map(Number);
        return h! >= 0 && h! <= 23 && m! >= 0 && m! <= 59 && k! >= 0 && k! <= Math.min(300, cap);
      }
      case "dates": {
        const [d1, m1, d2, m2] = raw.split(/\s+/).map(Number);
        const mcap = Math.min(12, Math.max(1, cap));
        if (m1! < 1 || m1! > mcap || m2! < 1 || m2! > mcap) return false;
        if (d1! < 1 || d1! > MD[m1!]! || d2! < 1 || d2! > MD[m2!]!) return false;
        return dayOfYear(d2!, m2!) >= dayOfYear(d1!, m1!);
      }
      case "iv": {
        const lines = raw.split("\n");
        const n = Number(lines[0]);
        if (n < shape.nMin || n > shape.nMax || n > cap || lines.length !== n + 1) return false;
        return lines.slice(1).every((line) => {
          const [l, r] = line.split(/\s+/).map(Number);
          return l! >= 0 && r! > l! && r! <= shape.tMax;
        });
      }
      case "cook": {
        const lines = raw.split("\n");
        const n = Number(lines[0]);
        const g = (lines[1] ?? "").split(/\s+/).filter(Boolean).map(Number);
        const m = Number(lines[2]);
        const s = (lines[3] ?? "").split(/\s+/).filter(Boolean).map(Number);
        return n >= 1 && n <= shape.nMax && n <= cap && m >= 1 && m <= shape.nMax && m <= cap && g.length === n && s.length === m && [...g, ...s].every((v) => v >= 1 && v <= shape.vMax);
      }
      case "arrlr": {
        const lines = raw.split("\n");
        const n = Number(lines[0]);
        const xs = (lines[1] ?? "").split(/\s+/).filter(Boolean).map(Number);
        const [l, r] = (lines[2] ?? "").split(/\s+/).map(Number);
        return n >= 1 && n <= shape.nMax && n <= cap && xs.length === n && xs.every((v) => v >= 0 && v <= shape.vMax) && l! >= 1 && r! >= l! && r! <= n;
      }
      case "load": {
        const lines = raw.split("\n");
        const [n, cap0] = (lines[0] ?? "").split(/\s+/).map(Number);
        if (n! < 1 || n! > shape.nMax || n! > cap || cap0! < 1 || cap0! > shape.vMax || lines.length !== n! + 1) return false;
        return lines.slice(1).every((line) => {
          const [a, b] = line.split(/\s+/).map(Number);
          return a! >= 0 && b! >= 0 && a! <= shape.vMax && b! <= shape.vMax;
        });
      }
      case "lr": {
        const [l, r] = raw.split(/\s+/).map(Number);
        return l! >= 1 && r! >= l! && r! <= shape.max && r! <= cap;
      }
      case "flip": {
        const lines = raw.split("\n");
        const s = lines[0] ?? "";
        const [l, r] = (lines[1] ?? "").split(/\s+/).map(Number);
        return s.length >= 1 && s.length <= shape.nMax && s.length <= cap && /^[01]+$/.test(s) && l! >= 1 && r! >= l! && r! <= s.length;
      }
      case "big":
        return /^[1-9]\d*$/.test(raw) && raw.length <= shape.digits && raw.length <= cap;
      case "ab12": {
        const parts = raw.split(/\s+/);
        const hi = BigInt(Math.min(1_000_000_000_000, Math.max(1, cap)));
        return parts.length === 2 && parts.every((p) => /^[1-9]\d*$/.test(p) && BigInt(p) <= hi && p.length <= 12);
      }
      case "acn": {
        const xs = raw.split(/\s+/).map(Number);
        return xs.length === 3 && xs[0]! >= 2 && xs[0]! <= 9 && xs[1]! >= 2 && xs[1]! <= 9 && xs[2]! >= 1 && xs[2]! <= shape.max && xs[2]! <= cap;
      }
      case "nmx": {
        const [n, m, x] = raw.split(/\s+/).map(Number);
        return n! >= shape.min && m! >= shape.min && n! <= shape.max && m! <= shape.max && n! <= cap && m! <= cap && x! >= 1 && x! <= m!;
      }
      default:
        return false;
    }
  } catch {
    return false;
  }
}

export function limitText(shape: Shape): string {
  switch (shape.k) {
    case "n":
      return `${fmtInt(shape.min)} ≤ N ≤ ${fmtInt(shape.max)}.`;
    case "ab":
      return `Mỗi số nguyên từ ${fmtInt(shape.min)} đến ${fmtInt(shape.max)}.`;
    case "abc":
      return `Mỗi số nguyên từ ${fmtInt(shape.min)} đến ${fmtInt(shape.max)}.`;
    case "four":
      return `Mỗi số nguyên từ ${fmtInt(shape.min)} đến ${fmtInt(shape.max)}.`;
    case "arr":
      return `${fmtInt(shape.nMin)} ≤ N ≤ ${fmtInt(shape.nMax)}. Mỗi phần tử từ ${fmtInt(shape.vMin)} đến ${fmtInt(shape.vMax)}.`;
    case "arrk":
      return `${fmtInt(shape.nMin)} ≤ N ≤ ${fmtInt(shape.nMax)}. ${fmtInt(shape.kMin)} ≤ K ≤ ${fmtInt(shape.kMax)}. Mỗi phần tử từ ${fmtInt(shape.vMin)} đến ${fmtInt(shape.vMax)}.`;
    case "str":
    case "chstr":
      return `Độ dài xâu từ ${fmtInt(shape.min)} đến ${fmtInt(shape.max)}.`;
    case "kstr":
      return `1 ≤ K ≤ độ dài xâu. Xâu dài từ ${fmtInt(shape.sMin)} đến ${fmtInt(shape.sMax)}.`;
    case "letter":
      return `Dòng 1 là một chữ thường. Dòng 2 dài từ ${fmtInt(shape.sMin)} đến ${fmtInt(shape.sMax)}.`;
    case "grid":
      return `Mỗi chiều từ ${fmtInt(shape.min)} đến ${fmtInt(shape.max)}.`;
    case "mat":
      return `Số dòng và số cột từ ${fmtInt(shape.nMin)} đến ${fmtInt(shape.nMax)}. Mỗi ô từ ${fmtInt(shape.vMin)} đến ${fmtInt(shape.vMax)}.`;
    case "hm":
      return `Giờ từ 0 đến 23, phút từ 0 đến 59.`;
    case "hmk":
      return `Giờ từ 0 đến 23, phút từ 0 đến 59, số phút cộng thêm từ 0 đến 300.`;
    case "dates":
      return `Ngày tháng hợp lệ trong năm không nhuận. Ngày sau không đứng trước ngày trước.`;
    case "iv":
      return `${fmtInt(shape.nMin)} ≤ N ≤ ${fmtInt(shape.nMax)}. Mỗi đoạn có 0 ≤ L < R ≤ ${fmtInt(shape.tMax)}.`;
    case "cook":
      return `Mỗi dãy có từ 1 đến ${fmtInt(shape.nMax)} số, mỗi số từ 1 đến ${fmtInt(shape.vMax)}.`;
    case "arrlr":
      return `1 ≤ N ≤ ${fmtInt(shape.nMax)}. Mỗi số từ 0 đến ${fmtInt(shape.vMax)}. 1 ≤ L ≤ R ≤ N.`;
    case "load":
      return `1 ≤ N ≤ ${fmtInt(shape.nMax)}. Mỗi số từ 0 đến ${fmtInt(shape.vMax)}.`;
    case "lr":
      return `1 ≤ L ≤ R ≤ ${fmtInt(shape.max)}.`;
    case "flip":
      return `Xâu nhị phân dài từ 1 đến ${fmtInt(shape.nMax)}. 1 ≤ L ≤ R ≤ độ dài xâu.`;
    case "big":
      return `Số có từ 1 đến ${fmtInt(shape.digits)} chữ số, không có số 0 ở đầu.`;
    case "ab12":
      return `Mỗi số có từ 1 đến 12 chữ số.`;
    case "acn":
      return `2 ≤ a, c ≤ 9 và 1 ≤ n ≤ ${fmtInt(shape.max)}.`;
    case "nmx":
      return `${fmtInt(shape.min)} ≤ n, m ≤ ${fmtInt(shape.max)}. 1 ≤ x ≤ m.`;
    default:
      return "Dữ liệu nằm trong giới hạn của đề.";
  }
}

export function starterFor(shape: Shape): string {
  switch (shape.k) {
    case "str":
    case "chstr":
    case "big":
      return "s = input().strip()\nprint(0)\n";
    case "flip":
      return "s = input().strip()\na, b = map(int, input().split())\nprint(s)\n";
    case "mat":
      return "m, n = map(int, input().split())\nprint(0)\n";
    default:
      return "n = int(input().split()[0])\nprint(0)\n";
  }
}

export function explainOf(idea: string, input: string, output: string): string {
  const data = norm(input).replace(/\n/g, " ");
  const result = norm(output).replace(/\n/g, " | ");
  return `${idea} Với dữ liệu ${data}, kết quả là ${result}.`;
}
