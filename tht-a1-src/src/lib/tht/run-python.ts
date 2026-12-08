export type RunResult = { output: string; error: string | null; tle: boolean; ms: number; stopped?: boolean };

const WORKER_SRC = `let pyodide=null;
function joinBase(base){return String(base).endsWith("/")?String(base):String(base)+"/";}
async function boot(bases){
  if(pyodide)return;
  const own=new URL("./", self.location.href).href;
  const list=[own].concat(bases||[],["https://cdn.jsdelivr.net/pyodide/v0.26.4/full/"]);
  let last="Không tải được Python";
  const seen=new Set();
  for(const raw of list){
    const base=joinBase(raw);
    if(seen.has(base)||base.startsWith("blob:"))continue;
    seen.add(base);
    try{
      importScripts(base+"pyodide.js");
      pyodide=await loadPyodide({indexURL:base});
      return;
    }catch(err){
      last=String(err&&err.message?err.message:err);
    }
  }
  throw new Error(last);
}
self.onmessage=async(ev)=>{
  const msg=ev.data||{};
  if(msg.type==="boot"){
    try{await boot(msg.bases||[]);self.postMessage({type:"ready"});}
    catch(err){self.postMessage({type:"boot-error",error:String(err&&err.message?err.message:err)});}
    return;
  }
  if(msg.type!=="run")return;
  try{
    await boot(msg.bases||[]);
    pyodide.globals.set("USER_CODE", String(msg.code??""));
    pyodide.globals.set("USER_INPUT", String(msg.input??""));
    const output=pyodide.runPython(["import sys, io","sys.stdin = io.StringIO(USER_INPUT)","sys.stdout = io.StringIO()","_err = ''","try:","    exec(compile(USER_CODE, '<bai>', 'exec'), {'__name__': '__main__'})","except SystemExit:","    pass","except Exception as ex:","    _err = 'LỖI: ' + type(ex).__name__ + ': ' + str(ex)","sys.stdout.getvalue() + (('\\\\n' + _err) if _err else '')"].join("\\n"));
    self.postMessage({id:msg.id,output:String(output),error:null});
  }catch(err){
    self.postMessage({id:msg.id,output:"",error:String(err&&err.message?err.message:err)});
  }
};`;

let worker: Worker | null = null;
let booted: Promise<void> | null = null;
let seq = 0;
let pendingStop: (() => void) | null = null;
let bootReject: ((err: Error) => void) | null = null;
let epoch = 0;

export function pyodideBases(): string[] {
  const local = new URL("pyodide/", document.baseURI).href;
  return [local, "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/"];
}

function isFilePage(): boolean {
  return typeof location !== "undefined" && location.protocol === "file:";
}

type MainPy = {
  runPython: (code: string) => string;
  globals: { set: (key: string, value: string) => void };
};

let mainPy: MainPy | null = null;

function injectScript(src: string): Promise<void> {
  return new Promise((resolve, reject) => {
    const el = document.createElement("script");
    el.src = src;
    el.async = true;
    el.onload = () => resolve();
    el.onerror = () => reject(new Error(`Không tải được ${src}`));
    document.head.appendChild(el);
  });
}

function bytesFromB64(b64: string): Uint8Array {
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

async function bootPacked(onStatus?: (s: string) => void): Promise<void> {
  const base = new URL("pyodide/", document.baseURI).href;
  const packed = (window as unknown as { PYODIDE_FILES?: Record<string, string> }).PYODIDE_FILES;
  if (!packed) throw new Error("Thiếu dữ liệu Python nhúng");
  onStatus?.("Đang mở Python ngay trên trang, vì trình duyệt không cho Worker khi bấm đúp file.");
  const orig = window.fetch.bind(window);
  window.fetch = ((input: RequestInfo | URL, init?: RequestInit) => {
    const url = String(input instanceof Request ? input.url : input);
    const name = url.split("/").pop()?.split("?")[0] ?? "";
    const b64 = packed[name];
    if (b64) {
      const type = name.endsWith(".wasm")
        ? "application/wasm"
        : name.endsWith(".zip")
          ? "application/zip"
          : "application/json";
      return Promise.resolve(new Response(bytesFromB64(b64), { status: 200, headers: { "Content-Type": type } }));
    }
    return orig(input, init);
  }) as typeof window.fetch;
  try {
    await injectScript(base + "pyodide.js");
    const loadPyodide = (window as unknown as { loadPyodide?: (opts: { indexURL: string }) => Promise<MainPy> }).loadPyodide;
    if (!loadPyodide) throw new Error("Không có loadPyodide");
    mainPy = await loadPyodide({ indexURL: base });
    onStatus?.("Python đã sẵn sàng.");
  } catch (err) {
    window.fetch = orig;
    mainPy = null;
    throw err;
  }
}

function runOnMain(code: string, input: string): RunResult {
  const t0 = performance.now();
  try {
    mainPy!.globals.set("USER_CODE", code);
    mainPy!.globals.set("USER_INPUT", input);
    const output = mainPy!.runPython(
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
    return { output: String(output), error: null, tle: false, ms: Math.round(performance.now() - t0) };
  } catch (err) {
    return {
      output: "",
      error: String(err instanceof Error ? err.message : err),
      tle: false,
      ms: Math.round(performance.now() - t0),
    };
  }
}

function spawn(kind: "file" | "blob"): Worker {
  const blob = () => {
    const url = URL.createObjectURL(new Blob([WORKER_SRC], { type: "text/javascript" }));
    return new Worker(url);
  };
  if (kind === "blob" || isFilePage()) return blob();
  try {
    return new Worker(new URL("pyodide/py-worker.js", document.baseURI));
  } catch {
    return blob();
  }
}

function bootWith(kind: "file" | "blob", onStatus?: (s: string) => void): Promise<void> {
  if (worker) {
    worker.terminate();
    worker = null;
  }
  const w = spawn(kind);
  worker = w;
  onStatus?.(
    kind === "file"
      ? "Đang tải Python. Nếu có thư mục pyodide cạnh trang thì không cần mạng."
      : "Đang tải Python từ mạng. Lần đầu khoảng 10 giây.",
  );
  return new Promise((resolve, reject) => {
    const timer = window.setTimeout(() => {
      cleanup();
      reject(new Error("Tải Python quá lâu. Em kiểm tra thư mục pyodide hoặc mạng rồi bấm chạy lại."));
    }, 90000);
    const fail = (err: Error) => {
      cleanup();
      w.terminate();
      if (worker === w) worker = null;
      reject(err);
    };
    const cleanup = () => {
      window.clearTimeout(timer);
      w.removeEventListener("message", onMsg);
      w.removeEventListener("error", onErr);
      if (bootReject === fail) bootReject = null;
    };
    const onErr = () => fail(new Error("Không mở được trình chạy Python."));
    const onMsg = (ev: MessageEvent) => {
      if (ev.data?.type === "ready") {
        cleanup();
        onStatus?.("Python đã sẵn sàng.");
        resolve();
      } else if (ev.data?.type === "boot-error") {
        fail(new Error(String(ev.data.error || "Không tải được Python")));
      }
    };
    bootReject = fail;
    w.addEventListener("message", onMsg);
    w.addEventListener("error", onErr);
    w.postMessage({ type: "boot", bases: pyodideBases() });
  });
}

export function stopPython() {
  epoch += 1;
  const finish = pendingStop;
  pendingStop = null;
  const rejectBoot = bootReject;
  bootReject = null;
  if (worker) {
    worker.terminate();
    worker = null;
  }
  booted = null;
  finish?.();
  rejectBoot?.(new Error("Đã dừng"));
}

export function ensurePython(onStatus?: (s: string) => void): Promise<void> {
  if (!booted) {
    const my = epoch;
    const start = async () => {
      if (isFilePage()) {
        try {
          await injectScript(new URL("pyodide/boot-data.js", document.baseURI).href);
        } catch {
          /* không có gói nhúng thì dùng Worker dạng Blob và mạng */
        }
        const packed = (window as unknown as { PYODIDE_FILES?: unknown }).PYODIDE_FILES;
        if (packed) return bootPacked(onStatus);
        onStatus?.("Mở bằng file. Đang tải Python từ mạng bằng Worker dạng Blob.");
        return bootWith("blob", onStatus);
      }
      try {
        return await bootWith("file", onStatus);
      } catch {
        if (my !== epoch) throw new Error("Đã dừng");
        return bootWith("blob", onStatus);
      }
    };
    booted = start();
    void booted.catch(() => {
      if (my === epoch) booted = null;
    });
  }
  return booted;
}

export function runPython(code: string, input: string, timeoutMs: number): Promise<RunResult> {
  if (mainPy) return Promise.resolve(runOnMain(code, input));
  let w = worker;
  if (!w) {
    try {
      w = spawn(isFilePage() ? "blob" : "file");
    } catch {
      w = spawn("blob");
    }
    worker = w;
  }
  const id = ++seq;
  const t0 = performance.now();
  return new Promise((resolve) => {
    const finish = (result: RunResult) => {
      if (pendingStop === finishStopped) pendingStop = null;
      window.clearTimeout(timer);
      w.removeEventListener("message", onMsg);
      resolve(result);
    };
    const finishStopped = () => finish({ output: "", error: "Đã dừng", tle: false, ms: 0, stopped: true });
    pendingStop = finishStopped;
    const timer = window.setTimeout(() => {
      w.removeEventListener("message", onMsg);
      w.terminate();
      if (worker === w) worker = null;
      booted = null;
      pendingStop = null;
      resolve({ output: "", error: "Quá thời gian cho phép", tle: true, ms: timeoutMs });
    }, timeoutMs);
    const onMsg = (ev: MessageEvent) => {
      if (ev.data?.id !== id) return;
      finish({
        output: String(ev.data.output ?? ""),
        error: ev.data.error ? String(ev.data.error) : null,
        tle: false,
        ms: Math.round(performance.now() - t0),
      });
    };
    w.addEventListener("message", onMsg);
    w.postMessage({ type: "run", id, code, input, bases: pyodideBases() });
  });
}

export const TEST_TIMEOUT_MS = 2000;
