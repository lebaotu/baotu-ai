import json
import sys
import io
from contextlib import redirect_stdout

data = json.load(sys.stdin)
bad = {}
checked = 0
for item in data:
    code = item["python"]
    mold = item["id"]
    if mold in bad:
        continue
    for i, t in enumerate(item["tests"]):
        checked += 1
        buf = io.StringIO()
        old = sys.stdin
        sys.stdin = io.StringIO(t["input"])
        err = None
        try:
            with redirect_stdout(buf):
                exec(code, {"__name__": "__main__"})
        except Exception as e:
            err = f"{type(e).__name__}: {e}"
        finally:
            sys.stdin = old
        if err:
            bad[mold] = f"{item['id']} #{i} {err}\nIN {t['input'][:120]!r}"
            break
        got = buf.getvalue().replace("\r\n", "\n").strip()
        exp = t["output"].replace("\r\n", "\n").strip()
        if got != exp:
            bad[mold] = (
                f"{item['id']} #{i}\nIN {t['input'][:160]!r}\nGOT {got[:200]!r}\nEXP {exp[:200]!r}"
            )
            break
print("MOLDS_BAD", len(bad))
print("TESTS_TOUCHED", checked)
for key, value in bad.items():
    print("\n==", key)
    print(value)
sys.exit(1 if bad else 0)
