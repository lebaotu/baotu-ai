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

function spawn(kind: "file" | "blob"): Worker {
  if (kind === "file") return new Worker(new URL("pyodide/py-worker.js", document.baseURI));
  const url = URL.createObjectURL(new Blob([WORKER_SRC], { type: "text/javascript" }));
  return new Worker(url);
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
    booted = bootWith("file", onStatus).catch(() => {
      if (my !== epoch) throw new Error("Đã dừng");
      return bootWith("blob", onStatus);
    });
    void booted.catch(() => {
      if (my === epoch) booted = null;
    });
  }
  return booted;
}

export function runPython(code: string, input: string, timeoutMs: number): Promise<RunResult> {
  const w = worker ?? spawn("file");
  worker = w;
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
