import { DIFFS, fmtPoint, formatScratch, type Exam, type Problem, khungOf } from "./engine";

function esc(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function pre(s: string): string {
  return `<pre>${esc(s)}</pre>`;
}

const CRC = (() => {
  const table = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[i] = c >>> 0;
  }
  return table;
})();

function crc32(data: Uint8Array): number {
  let c = 0xffffffff;
  for (let i = 0; i < data.length; i++) c = CRC[(c ^ data[i]!) & 0xff]! ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

function part(bytes: Uint8Array): ArrayBuffer {
  return bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) as ArrayBuffer;
}

function dosNow(): { time: number; date: number } {
  const d = new Date();
  const time = ((d.getHours() & 31) << 11) | ((d.getMinutes() & 63) << 5) | (Math.floor(d.getSeconds() / 2) & 31);
  const date = (((d.getFullYear() - 1980) & 127) << 9) | (((d.getMonth() + 1) & 15) << 5) | (d.getDate() & 31);
  return { time, date };
}

export async function makeZip(files: { name: string; text?: string; data?: Uint8Array }[]): Promise<Blob> {
  const enc = new TextEncoder();
  const stamp = dosNow();
  const parts: Uint8Array[] = [];
  const central: Uint8Array[] = [];
  let offset = 0;
  for (const file of files) {
    const name = enc.encode(file.name);
    const raw = file.data ?? enc.encode(file.text ?? "");
    const data = await deflateRaw(raw);
    const crc = crc32(raw);
    const local = new Uint8Array(30 + name.length + data.length);
    const view = new DataView(local.buffer);
    view.setUint32(0, 0x04034b50, true);
    view.setUint16(4, 20, true);
    view.setUint16(6, 0x0800, true);
    view.setUint16(8, 8, true);
    view.setUint16(10, stamp.time, true);
    view.setUint16(12, stamp.date, true);
    view.setUint32(14, crc, true);
    view.setUint32(18, data.length, true);
    view.setUint32(22, raw.length, true);
    view.setUint16(26, name.length, true);
    local.set(name, 30);
    local.set(data, 30 + name.length);
    parts.push(local);

    const cen = new Uint8Array(46 + name.length);
    const cview = new DataView(cen.buffer);
    cview.setUint32(0, 0x02014b50, true);
    cview.setUint16(4, 20, true);
    cview.setUint16(6, 20, true);
    cview.setUint16(8, 0x0800, true);
    cview.setUint16(10, 8, true);
    cview.setUint16(12, stamp.time, true);
    cview.setUint16(14, stamp.date, true);
    cview.setUint32(16, crc, true);
    cview.setUint32(20, data.length, true);
    cview.setUint32(24, raw.length, true);
    cview.setUint16(28, name.length, true);
    cview.setUint32(42, offset, true);
    cen.set(name, 46);
    central.push(cen);
    offset += local.length;
  }
  let cenSize = 0;
  for (const c of central) cenSize += c.length;
  const end = new Uint8Array(22);
  const eview = new DataView(end.buffer);
  eview.setUint32(0, 0x06054b50, true);
  eview.setUint16(8, files.length, true);
  eview.setUint16(10, files.length, true);
  eview.setUint32(12, cenSize, true);
  eview.setUint32(16, offset, true);
  return new Blob([...parts.map(part), ...central.map(part), part(end)], { type: "application/zip" });
}

async function deflateRaw(raw: Uint8Array): Promise<Uint8Array> {
  const stream = new Blob([part(raw)]).stream().pipeThrough(new CompressionStream("deflate-raw"));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

export function downloadBlob(filename: string, blob: Blob) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1500);
}

function problemBody(p: Problem, withAnswer: boolean): string {
  const subs = p.subtasks
    .map((s) => `<li><b>${esc(s.label)}</b> (${s.percent}% điểm): ${esc(s.note)}</li>`)
    .join("");
  const samples = p.samples
    .map(
      (s, i) => `<tr>
        <td>${pre(s.input)}</td>
        <td>${pre(s.output)}</td>
        <td>${esc(s.explain)}</td>
      </tr>`,
    )
    .join("");
  const answer = withAnswer
    ? `<h3>Đáp án Python</h3>${pre(p.python)}<p>${esc(p.idea)}</p>
       <h3>Đáp án Scratch</h3>${pre(formatScratch(p.scratch))}`
    : "";
  return `<h2>Bài ${p.index}. ${esc(p.title)} (${fmtPoint(p.points)} điểm)</h2>
    ${p.story.map((para) => `<p>${esc(para)}</p>`).join("")}
    ${p.ask ? `<p><b>Yêu cầu:</b> ${esc(p.ask)}</p>` : ""}
    <p><b>Dữ liệu vào:</b> ${esc(p.inputSpec)}</p>
    <p><b>Kết quả:</b> ${esc(p.outputSpec)}</p>
    <p><b>Giới hạn:</b> ${p.constraints.map(esc).join(" ")}</p>
    <p><b>Tệp:</b> ${esc(p.fileStem)}.py. Mỗi test tối đa 2 giây. Đáp án Scratch chỉ để xem, không chấm file .sb3.</p>
    <h3>Ví dụ</h3>
    <table><tr><th>Dữ liệu vào</th><th>Dữ liệu ra</th><th>Giải thích</th></tr>${samples}</table>
    <h3>Các subtest</h3><ul>${subs}</ul>
    ${answer}`;
}

export function examDocument(exam: Exam, withAnswer: boolean): string {
  const diff = DIFFS.find((d) => d.id === exam.diff)?.label ?? exam.diff;
  const khung = khungOf(exam.khung).label;
  const rows = exam.problems
    .map(
      (p) => `<tr>
        <td>${p.index}</td>
        <td>${esc(p.title)}</td>
        <td>${esc(p.fileStem)}.*</td>
        <td>2 giây</td>
        <td>${fmtPoint(p.points)}</td>
      </tr>`,
    )
    .join("");
  return `<!DOCTYPE html><html><head><meta charset="utf-8">
    <title>${esc(exam.id)}</title>
    <style>
      body { font-family: "Times New Roman", Times, serif; color: #1c3154; }
      table { border-collapse: collapse; width: 100%; }
      td, th { border: 1px solid #8aa0bd; padding: 6px; vertical-align: top; }
      pre { white-space: pre-wrap; font-family: Consolas, monospace; }
      h1, h2 { text-align: center; }
    </style></head><body>
    <p style="text-align:center"><b>TRƯỜNG TIỂU HỌC HUỲNH NGỌC HUỆ</b><br>158 Hà Huy Tập, Phường Thanh Khê, Thành phố Đà Nẵng<br>Giáo viên Lê Bảo Tú</p>
    <h1>${esc(exam.org)}</h1>
    <h2>${esc(exam.headline)}</h2>
    <p style="text-align:center">Thời gian: ${exam.minutes} phút (không kể thời gian giao đề)<br>
    Mã đề luyện tập: ${esc(exam.id)} · Mức ${esc(diff)} · Khung ${esc(khung)}<br>
    <b>Tài liệu luyện tập — số liệu soạn mới, không phải đề thi chính thức.</b></p>
    <h2>TỔNG QUAN BÀI THI</h2>
    <table><tr><th>Bài</th><th>Tên bài</th><th>Tệp</th><th>Thời gian/test</th><th>Điểm</th></tr>${rows}</table>
    <ul>
      <li>Làm bằng Python. Đáp án Scratch chỉ để xem và gõ lại.</li>
      <li>Python: đọc bằng input(), in bằng print().</li>
      <li>Scratch: xem đáp án các khối tiếng Việt, dòng đầu là “khi bấm vào lá cờ xanh”. Không nộp file .sb3, app chỉ chấm Python.</li>
      <li>Mỗi bài chấm theo subtest. Điểm subtest = tỉ lệ số test đúng trong subtest đó.</li>
    </ul>
    ${exam.problems.map((p) => problemBody(p, withAnswer)).join("<hr>")}
    <p style="text-align:center">— HẾT —</p>
    <p>Họ và tên: ..................................... &nbsp; SBD: .......... &nbsp; Phòng: ..........</p>
    </body></html>`;
}

export async function buildDocx(exam: Exam, withAnswer: boolean): Promise<Blob> {
  const xml = docxDocument(exam, withAnswer);
  return makeZip([
    { name: "[Content_Types].xml", text: contentTypes },
    { name: "_rels/.rels", text: rootRels },
    { name: "word/document.xml", text: xml },
    { name: "word/styles.xml", text: stylesXml },
    { name: "word/_rels/document.xml.rels", text: docRels },
  ]);
}

export async function downloadWord(exam: Exam, withAnswer: boolean) {
  const blob = await buildDocx(exam, withAnswer);
  downloadBlob(`${exam.id}${withAnswer ? "-dap-an" : ""}.docx`, blob);
}

export function testsOf(exam: Exam): { name: string; text: string }[] {
  const files: { name: string; text: string }[] = [];
  const readme = [
    `Bộ test ${exam.id}`,
    "Mỗi thư mục bài có ví dụ và các subtest.",
    "File .in là dữ liệu vào, file .out là kết quả đúng.",
    "So sánh sau khi bỏ khoảng trắng thừa ở cuối dòng.",
  ];
  files.push({ name: "HUONG-DAN.txt", text: readme.join("\n") });
  for (const p of exam.problems) {
    const dir = p.fileStem;
    p.samples.forEach((s, i) => {
      files.push({ name: `${dir}/vi-du-${i + 1}.in`, text: s.input.endsWith("\n") ? s.input : s.input + "\n" });
      files.push({ name: `${dir}/vi-du-${i + 1}.out`, text: s.output.endsWith("\n") ? s.output : s.output + "\n" });
      files.push({ name: `${dir}/vi-du-${i + 1}.txt`, text: s.explain + "\n" });
    });
    p.subtasks.forEach((sub, si) => {
      sub.tests.forEach((t, ti) => {
        const stem = `${dir}/Subtest${si + 1}-${String(ti + 1).padStart(2, "0")}`;
        files.push({ name: `${stem}.in`, text: t.input.endsWith("\n") ? t.input : t.input + "\n" });
        files.push({ name: `${stem}.out`, text: t.output.endsWith("\n") ? t.output : t.output + "\n" });
      });
    });
  }
  return files;
}

const contentTypes = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>`;

const rootRels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>`;

const docRels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>`;

const stylesXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults><w:rPrDefault><w:rPr>
    <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>
    <w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="vi-VN"/>
  </w:rPr></w:rPrDefault></w:docDefaults>
</w:styles>`;

function xml(s: string): string {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function para(text: string, opts?: { bold?: boolean; center?: boolean; keepNext?: boolean; mono?: boolean }): string {
  const fonts = opts?.mono
    ? `w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"`
    : `w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"`;
  const lines = text.split("\n");
  const runs = lines
    .map(
      (line, i) =>
        `<w:r><w:rPr><w:rFonts ${fonts}/>${opts?.bold ? "<w:b/>" : ""}<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="vi-VN"/></w:rPr><w:t xml:space="preserve">${xml(line || " ")}</w:t></w:r>${i < lines.length - 1 ? "<w:r><w:br/></w:r>" : ""}`,
    )
    .join("");
  return `<w:p><w:pPr>${opts?.center ? `<w:jc w:val="center"/>` : ""}${opts?.keepNext ? "<w:keepNext/>" : ""}</w:pPr>${runs}</w:p>`;
}

function cell(text: string, width: number, header: boolean, keepNext: boolean): string {
  return `<w:tc><w:tcPr><w:tcW w:w="${width}" w:type="dxa"/>${header ? `<w:shd w:val="clear" w:color="auto" w:fill="F7F1EA"/>` : ""}</w:tcPr>${para(text, { bold: header, keepNext })}</w:tc>`;
}

function gridTable(widths: number[], rows: string[][], together: boolean): string {
  const total = widths.reduce((s, n) => s + n, 0);
  const grid = widths.map((w) => `<w:gridCol w:w="${w}"/>`).join("");
  const body = rows
    .map((cols, ri) => {
      const keepNext = together && ri < rows.length - 1;
      const cells = cols.map((col, i) => cell(col, widths[i] ?? 1000, ri === 0, keepNext)).join("");
      return `<w:tr><w:trPr><w:cantSplit/></w:trPr>${cells}</w:tr>`;
    })
    .join("");
  return `<w:tbl><w:tblPr><w:tblW w:w="${total}" w:type="dxa"/><w:tblLayout w:type="fixed"/>
    <w:tblBorders>
      <w:top w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
      <w:left w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
      <w:bottom w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
      <w:right w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
      <w:insideH w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
      <w:insideV w:val="single" w:sz="4" w:space="0" w:color="8AA0BD"/>
    </w:tblBorders></w:tblPr><w:tblGrid>${grid}</w:tblGrid>${body}</w:tbl>`;
}

function docxDocument(exam: Exam, withAnswer: boolean): string {
  const diff = DIFFS.find((d) => d.id === exam.diff)?.label ?? exam.diff;
  const khung = khungOf(exam.khung).label;
  const wide = [1100, 4020, 1900, 1884, 1300];
  const overview = [
    ["Bài", "Tên bài", "Tệp", "Thời gian/test", "Điểm"],
    ...exam.problems.map((p) => [String(p.index), p.title, `${p.fileStem}.*`, "2 giây", fmtPoint(p.points)]),
  ];
  const blocks = exam.problems.map((p) => {
    const sampleWidths = [2800, 2200, 5204];
    const samples = [
      ["Dữ liệu vào", "Dữ liệu ra", "Giải thích"],
      ...p.samples.map((s) => [s.input.trim(), s.output.trim(), s.explain]),
    ];
    const subs = p.subtasks.map((s) => `${s.label} (${s.percent}%): ${s.note}`).join("\n");
    const answer = withAnswer
      ? `${para("Đáp án Python", { bold: true })}${para(p.python.trimEnd(), { mono: true })}${para(p.idea)}${para("Đáp án Scratch", { bold: true })}${para(formatScratch(p.scratch).trimEnd(), { mono: true })}`
      : "";
    return [
      para(`Bài ${p.index}. ${p.title} (${fmtPoint(p.points)} điểm)`, { bold: true, keepNext: true }),
      ...p.story.map((line) => para(line)),
      ...(p.ask ? [para(`Yêu cầu: ${p.ask}`)] : []),
      para(`Dữ liệu vào: ${p.inputSpec}`),
      para(`Kết quả: ${p.outputSpec}`),
      para(`Giới hạn: ${p.constraints.join(" ")}`),
      para(`Tệp: ${p.fileStem}.* · mỗi test tối đa 2 giây.`),
      para("Ví dụ", { bold: true, keepNext: true }),
      gridTable(sampleWidths, samples, true),
      para("Các subtest", { bold: true }),
      para(subs),
      answer,
    ].join("");
  });
  const body = [
    para("TRƯỜNG TIỂU HỌC HUỲNH NGỌC HUỆ", { bold: true, center: true }),
    para("158 Hà Huy Tập, Phường Thanh Khê, Thành phố Đà Nẵng", { center: true }),
    para("Tác giả: Lê Bảo Tú · Giáo viên Tin học", { center: true }),
    para(exam.org, { bold: true, center: true }),
    para(exam.headline, { center: true }),
    para(`Thời gian: ${exam.minutes} phút · Mã ${exam.id} · Mức ${diff} · ${khung}`, { center: true }),
    para("Tài liệu luyện tập — số liệu soạn mới, không phải đề thi chính thức.", { center: true }),
    para("TỔNG QUAN BÀI THI", { bold: true, center: true, keepNext: true }),
    gridTable(wide, overview, true),
    para("Dùng Scratch 3 hoặc Python. Mỗi test trên trang web được 2 giây."),
    ...blocks,
    para("— HẾT —", { center: true }),
    para("Họ và tên: .....................................    SBD: ..........    Phòng: .........."),
    `<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="851" w:right="851" w:bottom="851" w:left="851" w:header="454" w:footer="454" w:gutter="0"/></w:sectPr>`,
  ].join("");
  return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>${body}</w:body></w:document>`;
}
