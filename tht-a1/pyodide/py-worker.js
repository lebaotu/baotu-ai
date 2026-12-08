/* Python trong trình duyệt. Thử thư mục pyodide cạnh trang, rồi mới tới mạng. */
let pyodide = null;

function joinBase(base) {
  return String(base).endsWith("/") ? String(base) : String(base) + "/";
}

async function boot(bases) {
  if (pyodide) return;
  const own = new URL("./", self.location.href).href;
  const list = [own].concat(bases || [], ["https://cdn.jsdelivr.net/pyodide/v0.26.4/full/"]);
  let last = "Không tải được Python";
  const seen = new Set();
  for (const raw of list) {
    const base = joinBase(raw);
    if (seen.has(base) || base.startsWith("blob:")) continue;
    seen.add(base);
    try {
      importScripts(base + "pyodide.js");
      pyodide = await loadPyodide({ indexURL: base });
      return;
    } catch (err) {
      last = String(err && err.message ? err.message : err);
    }
  }
  throw new Error(last);
}

self.onmessage = async (ev) => {
  const msg = ev.data || {};
  if (msg.type === "boot") {
    try {
      await boot(msg.bases || []);
      self.postMessage({ type: "ready" });
    } catch (err) {
      self.postMessage({ type: "boot-error", error: String(err && err.message ? err.message : err) });
    }
    return;
  }
  if (msg.type !== "run") return;
  try {
    await boot(msg.bases || []);
    pyodide.globals.set("USER_CODE", String(msg.code ?? ""));
    pyodide.globals.set("USER_INPUT", String(msg.input ?? ""));
    const output = pyodide.runPython(
      [
        "import sys, io",
        "sys.stdin = io.StringIO(USER_INPUT)",
        "sys.stdout = io.StringIO()",
        "_err = ''",
        "try:",
        "    exec(compile(USER_CODE, '<bai>', 'exec'), {'__name__': '__main__'})",
        "except SystemExit:",
        "    pass",
        "except Exception as ex:",
        "    _err = 'LỖI: ' + type(ex).__name__ + ': ' + str(ex)",
        "sys.stdout.getvalue() + (('\\n' + _err) if _err else '')",
      ].join("\n"),
    );
    self.postMessage({ id: msg.id, output: String(output), error: null });
  } catch (err) {
    self.postMessage({ id: msg.id, output: "", error: String(err && err.message ? err.message : err) });
  }
};
