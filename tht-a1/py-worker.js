/* Python trong trình duyệt — Pyodide. Mỗi test có hạn giờ do trang chính canh. */
let pyodide = null;

async function boot() {
  if (pyodide) return;
  importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");
  pyodide = await loadPyodide({
    indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/",
  });
}

self.onmessage = async (ev) => {
  const msg = ev.data || {};
  if (msg.type === "boot") {
    try {
      await boot();
      self.postMessage({ type: "ready" });
    } catch (err) {
      self.postMessage({ type: "boot-error", error: String(err && err.message ? err.message : err) });
    }
    return;
  }
  if (msg.type !== "run") return;
  try {
    await boot();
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
    self.postMessage({
      id: msg.id,
      output: "",
      error: String(err && err.message ? err.message : err),
    });
  }
};
