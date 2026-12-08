import {
  BookOpen,
  CheckCircle2,
  Copy,
  Download,
  Eye,
  EyeOff,
  FileDown,
  Play,
  Printer,
  RefreshCw,
  Square,
  Trophy,
  XCircle,
} from "lucide-react";
import { useEffect, useMemo, useRef, useState } from "react";
import {
  BANK_TOTAL,
  CATS,
  DIFFS,
  KHUNGS,
  accepts,
  createExam,
  createPractice,
  fmtPoint,
  formatScratch,
  knownUsed,
  khungOf,
  round2,
  type CatId,
  type Diff,
  type Exam,
  type Khung,
  type Problem,
} from "@/lib/tht/engine";
import { downloadBlob, downloadWord, makeZip, testsOf } from "@/lib/tht/export-doc";
import { TEST_TIMEOUT_MS, ensurePython, runPython, stopPython } from "@/lib/tht/run-python";

const STORE = "tht-a1-studio-v1";
const USED = "tht-a1-used-v1";

function readUsed(): string[] {
  try {
    const raw = localStorage.getItem(USED);
    const parsed = raw ? (JSON.parse(raw) as unknown) : [];
    return Array.isArray(parsed) ? parsed.filter((item) => typeof item === "string") : [];
  } catch {
    return [];
  }
}

function rememberUsed(current: string[], extra: string[]): string[] {
  const next = [...new Set([...current, ...extra])];
  localStorage.setItem(USED, JSON.stringify(next));
  return next;
}

type CaseRow = {
  label: string;
  ok: boolean;
  tle: boolean;
  ms: number;
  expected: string;
  actual: string;
  input: string;
};
type SubRow = { label: string; percent: number; max: number; earned: number; cases: CaseRow[] };

function asset(file: string): string {
  if (file.startsWith("data:") || file.startsWith("http") || file.startsWith("blob:")) return file;
  const base = import.meta.env.BASE_URL || "/";
  return `${base}${file}`;
}

function highlight(code: string): string {
  const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const kw = new Set("False None True and as assert break class continue def elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield".split(" "));
  const fn = new Set(["print", "input", "int", "str", "range", "len", "sum", "max", "min", "abs", "map", "list", "sorted", "enumerate"]);
  return code.split("\n").map((line) => {
    let out = "";
    let i = 0;
    while (i < line.length) {
      const ch = line[i]!;
      if (ch === "#") {
        out += `<span class="tok-com">${esc(line.slice(i))}</span>`;
        break;
      }
      if (ch === '"' || ch === "'") {
        const q = ch;
        let j = i + 1;
        while (j < line.length && line[j] !== q) {
          if (line[j] === "\\") j += 1;
          j += 1;
        }
        out += `<span class="tok-str">${esc(line.slice(i, Math.min(line.length, j + 1)))}</span>`;
        i = j + 1;
        continue;
      }
      if (/[A-Za-z_]/.test(ch)) {
        let j = i + 1;
        while (j < line.length && /[A-Za-z0-9_]/.test(line[j]!)) j += 1;
        const word = line.slice(i, j);
        const cls = kw.has(word) ? "tok-kw" : fn.has(word) ? "tok-fn" : "";
        out += cls ? `<span class="${cls}">${esc(word)}</span>` : esc(word);
        i = j;
        continue;
      }
      if (/[0-9]/.test(ch)) {
        let j = i + 1;
        while (j < line.length && /[0-9]/.test(line[j]!)) j += 1;
        out += `<span class="tok-num">${esc(line.slice(i, j))}</span>`;
        i = j;
        continue;
      }
      out += esc(ch);
      i += 1;
    }
    return out || " ";
  }).join("\n");
}

function clip(s: string, n = 220): string {
  const t = s.replace(/\n/g, "\n");
  return t.length > n ? `${t.slice(0, n)}…` : t;
}

function Editor({ value, onChange }: { value: string; onChange: (v: string) => void }) {
  const preRef = useRef<HTMLPreElement>(null);
  const gutRef = useRef<HTMLDivElement>(null);
  const lines = Math.max(1, value.split("\n").length);
  return (
    <div className="editor">
      <div className="gutter" ref={gutRef} aria-hidden>
        {Array.from({ length: lines }, (_, i) => (
          <span key={i}>{i + 1}</span>
        ))}
      </div>
      <div className="editor-pane">
        <pre ref={preRef} className="hl" dangerouslySetInnerHTML={{ __html: highlight(value) || " " }} />
        <textarea
          value={value}
          spellCheck={false}
          aria-label="Ô soạn Python"
          onChange={(e) => onChange(e.target.value)}
          onScroll={(e) => {
            const top = e.currentTarget.scrollTop;
            const left = e.currentTarget.scrollLeft;
            if (preRef.current) {
              preRef.current.scrollTop = top;
              preRef.current.scrollLeft = left;
            }
            if (gutRef.current) gutRef.current.scrollTop = top;
          }}
          onKeyDown={(e) => {
            if (e.key !== "Tab") return;
            e.preventDefault();
            const el = e.currentTarget;
            const s = el.selectionStart;
            const next = `${value.slice(0, s)}  ${value.slice(el.selectionEnd)}`;
            onChange(next);
            requestAnimationFrame(() => {
              el.selectionStart = s + 2;
              el.selectionEnd = s + 2;
            });
          }}
        />
      </div>
    </div>
  );
}

function Paper({ exam, withAnswers }: { exam: Exam; withAnswers: boolean }) {
  const diff = DIFFS.find((d) => d.id === exam.diff)?.label ?? "";
  return (
    <article className="sheet" id="de-in">
      <p style={{ textAlign: "center" }}>
        <b>TRƯỜNG TIỂU HỌC HUỲNH NGỌC HUỆ</b>
        <br />
        Phường Thanh Khê · Thành phố Đà Nẵng
        <br />
        158 Hà Huy Tập
        <br />
        Giáo viên: Lê Bảo Tú
      </p>
      <h1>{exam.org}</h1>
      <h2>{exam.headline}</h2>
      <p style={{ textAlign: "center" }}>
        Thời gian làm bài: {exam.minutes} phút (không kể thời gian giao đề)
        <br />
        Mã đề luyện tập: {exam.id} · Mức {diff} · Khung {khungOf(exam.khung).label}
        <br />
        <b>Bản luyện tập — số liệu soạn mới, không phải đề thi chính thức.</b>
      </p>
      <h2>TỔNG QUAN BÀI THI</h2>
      <table>
        <thead>
          <tr>
            <th>Bài</th>
            <th>Tên bài</th>
            <th>Tệp</th>
            <th>Thời gian/test</th>
            <th>Điểm</th>
          </tr>
        </thead>
        <tbody>
          {exam.problems.map((p) => (
            <tr key={p.fileStem}>
              <td>{p.index}</td>
              <td>{p.title}</td>
              <td>{p.fileStem}.*</td>
              <td>2 giây</td>
              <td>{fmtPoint(p.points)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <ul>
        <li>Làm bằng Python. Đáp án Scratch chỉ để xem và gõ lại, không nộp file .sb3.</li>
        <li>Python đọc bằng input() và in bằng print().</li>
        <li>Scratch bắt đầu bằng “khi bấm vào lá cờ xanh”, nhập bằng “hỏi … và đợi”, in bằng “nói”.</li>
      </ul>
      {exam.problems.map((p) => (
        <section key={p.fileStem}>
          <h2>
            Bài {p.index}. {p.title} ({fmtPoint(p.points)} điểm)
          </h2>
          {p.story.map((para) => (
            <p key={para}>{para}</p>
          ))}
          <p>
            <b>Dữ liệu vào:</b> {p.inputSpec}
          </p>
          <p>
            <b>Kết quả:</b> {p.outputSpec}
          </p>
          <p>
            <b>Giới hạn:</b> {p.constraints.join(" ")}
          </p>
          <h3>Ví dụ</h3>
          <table>
            <thead>
              <tr>
                <th>Dữ liệu vào</th>
                <th>Dữ liệu ra</th>
                <th>Giải thích</th>
              </tr>
            </thead>
            <tbody>
              {p.samples.map((s, i) => (
                <tr key={i}>
                  <td>
                    <pre>{s.input}</pre>
                  </td>
                  <td>
                    <pre>{s.output}</pre>
                  </td>
                  <td>{s.explain}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <h3>Subtest</h3>
          <ul>
            {p.subtasks.map((s) => (
              <li key={s.label}>
                <b>
                  {s.label} ({s.percent}% điểm):
                </b>{" "}
                {s.note}
              </li>
            ))}
          </ul>
        </section>
      ))}
      <p style={{ textAlign: "center" }}>— HẾT —</p>
      {withAnswers ? (
        <section>
          <h2>ĐÁP ÁN CHO GIÁO VIÊN</h2>
          {exam.problems.map((p) => (
            <section key={`${p.fileStem}-ans`}>
              <h3>
                Bài {p.index}. {p.title}
              </h3>
              <p>{p.idea}</p>
              <pre>{p.python}</pre>
              <pre className="scratch-print">{formatScratch(p.scratch)}</pre>
            </section>
          ))}
        </section>
      ) : null}
      <p>Họ và tên thí sinh: ..................................... SBD: .......... Phòng thi: ..........</p>
    </article>
  );
}

const FIRST = createExam({ seed: 20260324, diff: "tb", khung: "phuong" });
const FIRST_CODES = Object.fromEntries(FIRST.problems.map((p) => [p.fileStem, p.starter]));

export function Studio() {
  const [diff, setDiff] = useState<Diff>("tb");
  const [khung, setKhung] = useState<Khung>("phuong");
  const [mode, setMode] = useState<"de4" | "luyen">("de4");
  const [category, setCategory] = useState<CatId>("sohoc");
  const [usedIds, setUsedIds] = useState<string[]>([]);
  const [printAns, setPrintAns] = useState(false);
  const [exam, setExam] = useState<Exam>(FIRST);
  const [active, setActive] = useState(0);
  const [codes, setCodes] = useState<Record<string, string>>(FIRST_CODES);
  const [openAns, setOpenAns] = useState<Record<string, boolean>>({});
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState("");
  const [sampleRows, setSampleRows] = useState<Record<string, CaseRow[]>>({});
  const [grades, setGrades] = useState<Record<string, SubRow[]>>({});
  const [full, setFull] = useState<number | null>(null);
  const [booted, setBooted] = useState(false);
  const [entered, setEntered] = useState(false);
  const stopRef = useRef(false);

  useEffect(() => {
    try {
      const raw = localStorage.getItem(STORE);
      if (raw) {
        const saved = JSON.parse(raw) as { exam?: Exam; codes?: Record<string, string>; diff?: Diff; khung?: Khung };
        if (saved.exam && saved.exam.problems?.length >= 1 && saved.exam.problems.length <= 4) {
          setExam(saved.exam);
          setCodes(saved.codes ?? {});
          if (saved.diff) setDiff(saved.diff);
          if (saved.khung) setKhung(saved.khung);
          if (saved.exam.mode === "luyen" || saved.exam.mode === "de4") setMode(saved.exam.mode);
          if (saved.exam.category && CATS.some((cat) => cat.id === saved.exam?.category)) {
            setCategory(saved.exam.category as CatId);
          }
        }
      }
    } catch {
      /* đề cũ hỏng thì giữ đề đang hiện */
    }
    try {
      const savedRaw = localStorage.getItem(STORE);
      const savedExam = savedRaw ? (JSON.parse(savedRaw) as { exam?: Exam }).exam : undefined;
      const shown = savedExam?.problems?.length ? savedExam.problems : FIRST.problems;
      const ids = shown.map((item) => item.bankId).filter((id): id is string => !!id);
      setUsedIds(rememberUsed(readUsed(), ids));
    } catch {
      setUsedIds(readUsed());
    }
    setBooted(true);
    setEntered(sessionStorage.getItem("tht-a1-hello") === "1");
  }, []);

  useEffect(() => {
    if (!booted) return;
    localStorage.setItem(STORE, JSON.stringify({ exam, codes, diff, khung }));
  }, [booted, exam, codes, diff, khung]);

  const problem = exam?.problems[active] ?? null;
  const code = problem ? (codes[problem.fileStem] ?? problem.starter) : "";

  function fresh(nextDiff = diff, nextKhung = khung, nextMode = mode, nextCat = category) {
    const seed = (Date.now() ^ Math.floor(Math.random() * 1e9)) >>> 0;
    const avoid = readUsed();
    const next =
      nextMode === "luyen"
        ? createPractice({ seed, category: nextCat, diff: nextDiff, avoid })
        : createExam({ seed, diff: nextDiff, khung: nextKhung, avoid });
    const nextCodes: Record<string, string> = {};
    for (const p of next.problems) nextCodes[p.fileStem] = p.starter;
    setExam(next);
    setCodes(nextCodes);
    setActive(0);
    setOpenAns({});
    setSampleRows({});
    setGrades({});
    setFull(null);
    const ids = next.problems.map((p) => p.bankId).filter((id): id is string => !!id);
    setUsedIds(rememberUsed(avoid, ids));
    setStatus(nextMode === "luyen" ? `Đã soạn bài luyện ${next.id}.` : `Đã soạn đề ${next.id}.`);
  }

  async function copyScratch(text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setStatus("Đã sao chép đáp án Scratch.");
    } catch {
      const area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "true");
      area.style.position = "fixed";
      area.style.left = "-9999px";
      document.body.appendChild(area);
      area.select();
      document.execCommand("copy");
      area.remove();
      setStatus("Đã sao chép đáp án Scratch.");
    }
  }

  function clearUsed() {
    localStorage.removeItem(USED);
    setUsedIds([]);
    setStatus("Đã xóa lịch sử đề đã ra.");
  }

  function writeCode(stem: string, value: string) {
    setCodes((old) => ({ ...old, [stem]: value }));
    setGrades((old) => {
      if (!old[stem]) return old;
      const next = { ...old };
      delete next[stem];
      return next;
    });
    setSampleRows((old) => {
      if (!old[stem]) return old;
      const next = { ...old };
      delete next[stem];
      return next;
    });
    setFull(null);
  }

  function stopGrade() {
    stopRef.current = true;
    stopPython();
    setStatus("Đã dừng.");
  }

  async function runList(p: Problem, tests: { label: string; input: string; output: string }[]) {
    await ensurePython(setStatus);
    const rows: CaseRow[] = [];
    for (const test of tests) {
      setStatus(`${p.title}: ${test.label}`);
      let res = await runPython(codes[p.fileStem] ?? p.starter, test.input, TEST_TIMEOUT_MS);
      if (res.stopped || stopRef.current) break;
      if (res.tle) {
        await ensurePython(setStatus);
        if (stopRef.current) break;
      }
      const actual = res.tle ? "Quá thời gian" : res.error ? res.error : res.output;
      const ok = !res.tle && !res.error && accepts(p.family, test.input, res.output, test.output);
      rows.push({
        label: test.label,
        ok,
        tle: res.tle,
        ms: res.ms,
        expected: test.output,
        actual,
        input: test.input,
      });
    }
    return rows;
  }

  async function runSamples() {
    if (!problem || busy) return;
    stopRef.current = false;
    setBusy(true);
    try {
      const rows = await runList(
        problem,
        problem.samples.map((s, i) => ({ label: `Ví dụ ${i + 1}`, input: s.input, output: s.output })),
      );
      setSampleRows((old) => ({ ...old, [problem.fileStem]: rows }));
      const ok = rows.filter((r) => r.ok).length;
      setStatus(stopRef.current ? "Đã dừng." : `Ví dụ: đúng ${ok}/${rows.length}.`);
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Không chạy được Python.");
    } finally {
      setBusy(false);
    }
  }

  async function gradeProblem(p: Problem): Promise<SubRow[]> {
    const subs: SubRow[] = [];
    for (const sub of p.subtasks) {
      if (stopRef.current) break;
      const cases = await runList(
        p,
        sub.tests.map((t, i) => ({ label: `${sub.label} · test ${i + 1}`, input: t.input, output: t.output })),
      );
      const passed = cases.filter((c) => c.ok).length;
      const max = round2((p.points * sub.percent) / 100);
      subs.push({
        label: sub.label,
        percent: sub.percent,
        max,
        earned: round2(max * (cases.length ? passed / cases.length : 0)),
        cases,
      });
    }
    return subs;
  }

  async function gradeOne() {
    if (!problem || busy) return;
    stopRef.current = false;
    setBusy(true);
    try {
      const subs = await gradeProblem(problem);
      setGrades((old) => ({ ...old, [problem.fileStem]: subs }));
      const earned = round2(subs.reduce((s, x) => s + x.earned, 0));
      setStatus(stopRef.current ? "Đã dừng chấm." : `${problem.title}: ${fmtPoint(earned)} / ${fmtPoint(problem.points)} điểm.`);
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Không chấm được.");
    } finally {
      setBusy(false);
    }
  }

  async function gradeAll() {
    if (!exam || busy) return;
    stopRef.current = false;
    setBusy(true);
    try {
      const next: Record<string, SubRow[]> = {};
      let total = 0;
        for (const p of exam.problems) {
        if (stopRef.current) break;
        const subs = await gradeProblem(p);
        next[p.fileStem] = subs;
        total += subs.reduce((s, x) => s + x.earned, 0);
      }
      setGrades(next);
      setFull(round2(total));
      setStatus(stopRef.current ? "Đã dừng chấm." : `Tổng điểm: ${fmtPoint(round2(total))} / ${fmtPoint(exam.total)}.`);
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Không chấm được cả đề.");
    } finally {
      setBusy(false);
    }
  }

  async function saveWord(withAnswer: boolean) {
    try {
      setStatus("Đang tạo file Word…");
      await downloadWord(exam, withAnswer);
      setStatus(withAnswer ? "Đã tải Word kèm đáp án." : "Đã tải file Word.");
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Không tạo được file Word.");
    }
  }

  async function saveTests() {
    try {
      setStatus("Đang đóng gói bộ test…");
      const blob = await makeZip(testsOf(exam));
      downloadBlob(`${exam.id}-tests.zip`, blob);
      setStatus("Đã tải bộ test.");
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Không tạo được bộ test.");
    }
  }

  const earnedNow = useMemo(() => {
    if (!problem) return null;
    const subs = grades[problem.fileStem];
    if (!subs) return null;
    return round2(subs.reduce((s, x) => s + x.earned, 0));
  }, [grades, problem]);

  if (!problem) {
    return (
      <main className="wrap">
        <p className="status">Đang soạn một đề mẫu…</p>
      </main>
    );
  }

  const diffMeta = DIFFS.find((d) => d.id === exam.diff);
  const dirty =
    mode !== (exam.mode ?? "de4") ||
    diff !== exam.diff ||
    (mode === "de4" && khung !== exam.khung) ||
    (mode === "luyen" && category !== (exam.category ?? "sohoc"));

  return (
    <>
      {!entered ? (
        <div className="hello" role="dialog" aria-modal="true" aria-label="Chào mừng">
          <div className="hello-card">
            <img className="hello-logo" src={asset("logo-hnh.png")} alt="Logo Trường Tiểu học Huỳnh Ngọc Huệ" />
            <p className="hello-kicker">TRƯỜNG TIỂU HỌC</p>
            <h2>HUỲNH NGỌC HUỆ</h2>
            <p>Tác giả: Lê Bảo Tú</p>
            <p>Chức vụ: Giáo viên Tin học</p>
            <p className="hello-addr">158 Hà Huy Tập, Phường Thanh Khê, Thành phố Đà Nẵng</p>
            <img className="hello-qr" src={asset("qr-truong.png")} alt="Mã QR, bên dưới ghi TRƯỜNG TH HUỲNH NGỌC HUỆ" />
            <button
              className="btn primary"
              type="button"
              onClick={() => {
                sessionStorage.setItem("tht-a1-hello", "1");
                setEntered(true);
              }}
            >
              Vào phòng soạn đề
            </button>
          </div>
        </div>
      ) : null}
      <div className="shell">
        <header className="topbar">
          <div className="topbar-inner">
            <img className="logo" src={asset("logo-hnh.png")} alt="Logo Trường Tiểu học Huỳnh Ngọc Huệ" />
            <div className="wordmark">
              <strong>TRƯỜNG TIỂU HỌC</strong>
              <span>HUỲNH NGỌC HUỆ</span>
            </div>
            <div className="brand-mark">
              <strong>Lê Bảo Tú</strong>
              Giáo viên Tin học
            </div>
            {busy ? (
              <button className="btn stop" type="button" onClick={stopGrade}>
                <Square /> Dừng
              </button>
            ) : null}
          </div>
        </header>

        <main className="wrap">
          <section className="hero">
            <p className="eyebrow">
              <span className="dot" /> Phòng soạn đề
            </p>
            <h1>
              Soạn đề Tin học trẻ
              <br />
              <span className="accent">bảng A1</span>
            </h1>
            <p className="lede">
              Bốn bài khác dạng, tăng dần độ khó, hoặc luyện riêng một dạng. Kho bài viết mới, không chép đề thi thật.
            </p>
            <div className="features">
              <span>Đề 4 bài hoặc luyện 1 dạng</span>
              <span>Chấm Python trên web</span>
              <span>Đáp án Scratch có thụt lề</span>
              <span>Xuất Word và PDF</span>
            </div>
          </section>

          <section className="panel controls">
            <h2>Chọn mức và khung đề</h2>
            <div className="mode-row">
              <button className={mode === "de4" ? "choice on" : "choice"} onClick={() => setMode("de4")} type="button">
                <b>Đề 4 bài</b>
                <span>Bốn dạng khác nhau, bài 1 dễ hơn bài 4</span>
              </button>
              <button className={mode === "luyen" ? "choice on" : "choice"} onClick={() => setMode("luyen")} type="button">
                <b>Luyện một dạng</b>
                <span>Một bài của dạng đã chọn, 10 điểm, 30 phút</span>
              </button>
            </div>
            <div className="choice-row">
              {DIFFS.map((item) => (
                <button key={item.id} className={diff === item.id ? "choice on" : "choice"} onClick={() => setDiff(item.id)} type="button">
                  <b>{item.label}</b>
                  <span>{item.hint}</span>
                </button>
              ))}
            </div>
            {mode === "luyen" ? (
              <div className="cat-row">
                {CATS.map((item) => (
                  <button key={item.id} className={category === item.id ? "cat on" : "cat"} onClick={() => setCategory(item.id)} type="button">
                    {item.label}
                  </button>
                ))}
              </div>
            ) : (
              <div className="khung-row">
                {KHUNGS.map((item) => (
                  <button key={item.id} className={khung === item.id ? "khung on" : "khung"} onClick={() => setKhung(item.id)} type="button">
                    <b>{item.label}</b>
                    <span>
                      {item.minutes} phút · {item.points.map(fmtPoint).join(" + ")} điểm
                    </span>
                  </button>
                ))}
              </div>
            )}
            <p className="used-line">
              Đã dùng {knownUsed(usedIds)}/{BANK_TOTAL} bài gốc
            </p>
            <div className="actions">
              <button className="btn primary" type="button" onClick={() => fresh()} disabled={busy}>
                <RefreshCw /> Tạo đề mới
              </button>
              <button className="btn" type="button" onClick={() => window.print()}>
                <Printer /> Xuất PDF
              </button>
              <label className="print-opt">
                <input type="checkbox" checked={printAns} onChange={(e) => setPrintAns(e.target.checked)} />
                In PDF kèm đáp án
              </label>
              <button className="btn" type="button" onClick={clearUsed}>
                Xóa lịch sử đề đã ra
              </button>
              <button className="btn" type="button" onClick={() => void saveWord(false)} disabled={busy}>
                <FileDown /> Tải Word
              </button>
              <button className="btn" type="button" onClick={() => void saveWord(true)} disabled={busy}>
                <BookOpen /> Word kèm đáp án
              </button>
              <button className="btn" type="button" onClick={() => void saveTests()} disabled={busy}>
                <Download /> Tải bộ test
              </button>
              <a className="btn" href={asset("tht-a1-offline.zip")}>
                <Download /> Tải bản offline
              </a>
              <button className="btn gold" type="button" onClick={() => void gradeAll()} disabled={busy}>
                <Trophy /> Chấm toàn bộ đề
              </button>
              {busy ? (
                <button className="btn stop" type="button" onClick={stopGrade}>
                  <Square /> Dừng
                </button>
              ) : null}
            </div>
            {dirty ? <p className="remind">Bấm Tạo đề mới để áp dụng</p> : null}
            {status ? <p className="status">{status}</p> : null}
            {full !== null ? (
              <p className="score-banner">
                Tổng điểm cả đề: {fmtPoint(full)} / {fmtPoint(exam.total)}
              </p>
            ) : null}
          </section>

          <section className="panel overview">
            <h2>Tổng quan bài thi</h2>
            <div className="meta">
              <span className="pill">Mã {exam.id}</span>
              <span className="pill">{exam.minutes} phút</span>
              <span className="pill">Mức {diffMeta?.label}</span>
              <span className="pill">{khungOf(exam.khung).label}</span>
              <span className="pill">Tổng {fmtPoint(exam.total)} điểm</span>
            </div>
            <div className="overview-cards">
              {exam.problems.map((p, i) => (
                <button key={p.fileStem} className={i === active ? "ov-card on" : "ov-card"} type="button" onClick={() => setActive(i)}>
                  <span>Bài {p.index}</span>
                  <b>{p.title}</b>
                  <small>
                    {p.dang ?? "Bài luyện"}
                    {p.level ? ` · ${DIFFS.find((d) => d.id === p.level)?.label ?? ""}` : ""} · {p.fileStem}.* · 2 giây/test ·{" "}
                    {fmtPoint(p.points)} điểm · {p.subtasks.map((s) => `${s.percent}%`).join(" · ")}
                  </small>
                </button>
              ))}
            </div>
            <div className="table-wrap overview-table">
              <table>
                <thead>
                  <tr>
                    <th>Bài</th>
                    <th>Tên bài</th>
                    <th>Tệp</th>
                    <th>Thời gian</th>
                    <th>Điểm</th>
                    <th>Subtest</th>
                  </tr>
                </thead>
                <tbody>
                  {exam.problems.map((p, i) => (
                    <tr key={p.fileStem}>
                      <td>{p.index}</td>
                      <td>
                        <button className="chip" type="button" onClick={() => setActive(i)}>
                          {p.title}
                        </button>
                      </td>
                      <td>{p.fileStem}.*</td>
                      <td>2 giây/test</td>
                      <td>{fmtPoint(p.points)}</td>
                      <td>{p.subtasks.map((s) => `${s.percent}%`).join(" · ")}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <div className="work">
            <aside className="panel nav">
              {exam.problems.map((p, i) => (
                <button key={p.fileStem} className={i === active ? "nav-item on" : "nav-item"} type="button" onClick={() => setActive(i)}>
                  <small>
                    Bài {p.index} · {fmtPoint(p.points)} điểm
                  </small>
                  <b>{p.title}</b>
                </button>
              ))}
            </aside>

            <article className="panel detail" key={problem.fileStem}>
              <p className="kicker">
                Bài {problem.index} · {problem.dang ?? "Đề"} · {problem.fileStem}.* · {fmtPoint(problem.points)} điểm
                {earnedNow !== null ? ` · đã chấm ${fmtPoint(earnedNow)}` : ""}
              </p>
              <h2>{problem.title}</h2>
              <div className="story">
                {problem.story.map((para) => (
                  <p key={para}>{para}</p>
                ))}
              </div>
              {problem.ask ? (
                <p>
                  <b>Yêu cầu.</b> {problem.ask}
                </p>
              ) : null}
              <div className="spec">
                <div>
                  <b>Dữ liệu vào</b>
                  {problem.inputSpec}
                </div>
                <div>
                  <b>Kết quả</b>
                  {problem.outputSpec}
                </div>
              </div>
              <div className="subs">
                {problem.subtasks.map((s) => (
                  <div className="sub-card" key={s.label}>
                    <div>
                      <b>
                        {s.label} · {s.percent}% · {fmtPoint((problem.points * s.percent) / 100)} điểm
                      </b>
                      <div>{s.note}</div>
                    </div>
                  </div>
                ))}
              </div>
              <p>
                <b>Giới hạn.</b> {problem.constraints.join(" ")} Trên web, mỗi test được {TEST_TIMEOUT_MS / 1000} giây
                để code lặp vô hạn không làm đơ trang.
              </p>

              <h3>Ví dụ</h3>
              <div className="table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>Dữ liệu vào</th>
                      <th>Dữ liệu ra</th>
                      <th>Giải thích</th>
                    </tr>
                  </thead>
                  <tbody>
                    {problem.samples.map((s, i) => (
                      <tr key={i}>
                        <td className="mono">{s.input}</td>
                        <td className="mono">{s.output}</td>
                        <td>{s.explain}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div className="editor-head">
                <p className="editor-label">Ô soạn Python</p>
                <div className="actions">
                  <button className="btn primary" type="button" onClick={runSamples} disabled={busy}>
                    <Play /> Chạy thử
                  </button>
                  <button className="btn gold" type="button" onClick={gradeOne} disabled={busy}>
                    <Trophy /> Chấm subtest
                  </button>
                  {busy ? (
                    <button className="btn stop" type="button" onClick={stopGrade}>
                      <Square /> Dừng
                    </button>
                  ) : null}
                  <button
                    className="btn"
                    type="button"
                    onClick={() => setOpenAns((old) => ({ ...old, [problem.fileStem]: !old[problem.fileStem] }))}
                  >
                    {openAns[problem.fileStem] ? <EyeOff /> : <Eye />}
                    {openAns[problem.fileStem] ? "Ẩn đáp án" : "Xem đáp án"}
                  </button>
                </div>
              </div>

              <Editor value={code} onChange={(value) => writeCode(problem.fileStem, value)} />

              {sampleRows[problem.fileStem]?.length ? (
                <div className="result" style={{ marginTop: 12 }}>
                  <b>Kết quả chạy thử</b>
                  {sampleRows[problem.fileStem]!.map((row) => (
                    <CaseView key={row.label} row={row} />
                  ))}
                </div>
              ) : null}

              {grades[problem.fileStem]?.length ? (
                <div className="subs" style={{ marginTop: 12 }}>
                  {grades[problem.fileStem]!.map((sub) => (
                    <div className="result" key={sub.label}>
                      <b>
                        {sub.label}: {fmtPoint(sub.earned)} / {fmtPoint(sub.max)} điểm
                      </b>
                      {sub.cases.map((row) => (
                        <CaseView key={row.label} row={row} />
                      ))}
                    </div>
                  ))}
                </div>
              ) : null}

              {openAns[problem.fileStem] ? (
                <div className="answer">
                  <h3>Cách làm</h3>
                  <p>{problem.idea}</p>
                  <h3>Đáp án Python</h3>
                  <pre className="mono">{problem.python}</pre>
                  <button
                    className="btn"
                    type="button"
                    onClick={() => writeCode(problem.fileStem, problem.python + "\n")}
                  >
                    Chép đáp án vào ô code
                  </button>
                  <h3>Đáp án Scratch</h3>
                  <p className="hint">
                    Dòng thụt vào nằm trong khối phía trên. Cô xem rồi gõ lại trong Scratch để chạy thử — trang không chấm file .sb3.
                  </p>
                  <pre className="scratch-script">{formatScratch(problem.scratch)}</pre>
                  <button className="btn" type="button" onClick={() => void copyScratch(formatScratch(problem.scratch))}>
                    <Copy /> Sao chép đáp án Scratch
                  </button>
                </div>
              ) : null}
            </article>
          </div>

          <footer className="foot">
            <img className="foot-qr" src={asset("qr-truong.png")} alt="Mã QR Trường Tiểu học Huỳnh Ngọc Huệ" />
            <p>TRƯỜNG TH HUỲNH NGỌC HUỆ</p>
            <p>158 Hà Huy Tập, Phường Thanh Khê, Thành phố Đà Nẵng</p>
            <p>Tác giả: Lê Bảo Tú · Giáo viên Tin học</p>
            <p>
              Đề luyện tập theo cấu trúc hội thi Tin học trẻ bảng A năm học 2025–2026. Điểm subtest = số test đúng chia số
              test của subtest, rồi nhân với điểm của subtest. Mỗi test được 2 giây.
            </p>
          </footer>
        </main>
      </div>
      <Paper exam={exam} withAnswers={printAns} />
    </>
  );
}

function CaseView({ row }: { row: CaseRow }) {
  return (
    <div className="case">
      <span className={row.ok ? "tag ok" : "tag bad"}>
        {row.ok ? <CheckCircle2 size={14} /> : <XCircle size={14} />}
        {row.ok ? "Đúng" : row.tle ? "Quá giờ" : "Sai"}
      </span>{" "}
      {row.label} · {row.ms} ms
      <div className="mono">Vào: {clip(row.input)}</div>
      <div className="mono">Ra đúng: {clip(row.expected)}</div>
      <div className="mono">Em in: {clip(row.actual || "(trống)")}</div>
    </div>
  );
}
