# Máy chạy đáp án Scratch dạng chữ, đối chiếu với Python.
import re

STEP_CAP = 2_000_000


class ScratchFail(Exception):
    pass


def _strip(src):
    return [ln for ln in src.replace("\r", "").replace("xoá", "xóa").replace("Xoá", "Xóa").split("\n") if ln.strip()]


def run_scratch(src, data):
    lines = _strip(src)
    i = 0
    while i < len(lines) and lines[i].lstrip().startswith("Tạo "):
        i += 1
    if i >= len(lines) or lines[i].strip() != "khi bấm vào lá cờ xanh":
        raise ScratchFail("thiếu lá cờ xanh")
    stmts, j = _parse_block(lines, i + 1)
    if j != len(lines):
        raise ScratchFail("còn dòng sau khối chính")
    vm = VM(data)
    vm.exec_list(stmts)
    return "\n".join(vm.out).strip()


def _parse_block(lines, i):
    stmts = []
    while i < len(lines):
        raw = lines[i].strip()
        if raw in ("(hết lặp)", "(hết nếu)"):
            return stmts, i
        if raw.startswith("lặp lại cho đến khi"):
            cond = raw[len("lặp lại cho đến khi"):].strip()
            if cond.endswith("thì"):
                cond = cond[:-3].strip()
            body, i = _parse_block(lines, i + 1)
            if i >= len(lines) or lines[i].strip() != "(hết lặp)":
                raise ScratchFail("thiếu hết lặp")
            stmts.append(("until", cond, body))
        elif raw.startswith("lặp lại"):
            expr = raw[len("lặp lại"):].strip()
            if expr.endswith("lần"):
                expr = expr[:-3].strip()
            body, i = _parse_block(lines, i + 1)
            if i >= len(lines) or lines[i].strip() != "(hết lặp)":
                raise ScratchFail("thiếu hết lặp")
            stmts.append(("repeat", expr, body))
        elif raw.startswith("nếu không"):
            cond = raw[len("nếu không"):].strip()
            if cond.endswith("thì"):
                cond = cond[:-3].strip()
            body, i = _parse_block(lines, i + 1)
            if i >= len(lines) or lines[i].strip() != "(hết nếu)":
                raise ScratchFail("thiếu hết nếu")
            stmts.append(("if", "không " + cond, body))
        elif raw.startswith("nếu"):
            cond = raw[len("nếu"):].strip()
            if cond.endswith("thì"):
                cond = cond[:-3].strip()
            body, i = _parse_block(lines, i + 1)
            if i >= len(lines) or lines[i].strip() != "(hết nếu)":
                raise ScratchFail("thiếu hết nếu")
            stmts.append(("if", cond, body))
        elif raw.startswith("hỏi"):
            m = re.search(r"\[(.*?)\]", raw)
            stmts.append(("ask", m.group(1) if m else ""))
        elif raw.startswith("đặt "):
            m = re.match(r"đặt\s+(.+?)\s+thành\s+(.+)$", raw)
            if not m:
                raise ScratchFail("đặt sai " + raw)
            stmts.append(("set", m.group(1), m.group(2).strip()))
        elif raw.startswith("thay đổi "):
            m = re.match(r"thay đổi\s+(.+?)\s+một lượng\s+(.+)$", raw)
            if not m:
                raise ScratchFail("thay đổi sai " + raw)
            stmts.append(("add", m.group(1), m.group(2).strip()))
        elif raw.startswith("nói"):
            stmts.append(("say", raw[len("nói"):].strip()))
        elif raw.startswith("thêm "):
            m = re.match(r"thêm\s+(.+?)\s+vào(?:\s+cuối)?\s+\[([^\]]+)\]", raw)
            if not m:
                raise ScratchFail("thêm sai " + raw)
            stmts.append(("push", m.group(2), m.group(1).strip()))
        elif raw.startswith("xóa hết") or raw.startswith("xóa tất cả"):
            m = re.search(r"\[([^\]]+)\]", raw)
            if not m:
                raise ScratchFail("xóa hết sai " + raw)
            stmts.append(("clear", m.group(1)))
        elif raw.startswith("xóa mục"):
            m = re.match(r"xóa mục\s+(.+?)\s+của\s+\[([^\]]+)\]", raw)
            if not m:
                raise ScratchFail("xóa mục sai " + raw)
            stmts.append(("pop", m.group(2), m.group(1).strip()))
        elif raw.startswith("Tạo "):
            pass
        else:
            raise ScratchFail("không hiểu: " + raw)
        i += 1
    return stmts, i


class VM:
    def __init__(self, data):
        self.lines = str(data).replace("\r\n", "\n").split("\n")
        self.li = 0
        self.col = 0
        self.vars = {}
        self.lists = {}
        self.out = []
        self.answer = 0
        self.steps = 0

    def tick(self, n=1):
        self.steps += n
        if self.steps > STEP_CAP:
            raise ScratchFail("quá số bước")

    def read_token(self):
        while self.li < len(self.lines):
            line = self.lines[self.li]
            while self.col < len(line) and line[self.col].isspace():
                self.col += 1
            if self.col < len(line):
                j = self.col
                while j < len(line) and not line[j].isspace():
                    j += 1
                tok = line[self.col:j]
                self.col = j
                return tok
            self.li += 1
            self.col = 0
        return "0"

    def read_line(self):
        if self.li >= len(self.lines):
            return ""
        line = self.lines[self.li]
        if self.col == 0:
            self.li += 1
            self.col = 0
            return line.strip()
        rest = line[self.col:].strip()
        self.li += 1
        self.col = 0
        if rest:
            return rest
        if self.li >= len(self.lines):
            return ""
        got = self.lines[self.li].strip()
        self.li += 1
        return got

    def ask(self, prompt):
        low = prompt.lower()
        if "câu" in low or "xâu" in low:
            self.answer = self.read_line()
        else:
            tok = self.read_token()
            self.answer = int(tok) if re.fullmatch(r"-?\d+", tok or "") else tok
        return self.answer

    def exec_list(self, stmts):
        for st in stmts:
            self.exec_one(st)

    def exec_one(self, st):
        self.tick()
        kind = st[0]
        if kind == "ask":
            self.ask(st[1])
        elif kind == "set":
            self.vars[st[1]] = self.eval(st[2])
        elif kind == "add":
            cur = self.vars.get(st[1], 0)
            self.vars[st[1]] = _num(cur) + _num(self.eval(st[2]))
        elif kind == "say":
            self.out.append(_show(self.eval(st[1])))
        elif kind == "push":
            self.lists.setdefault(st[1], []).append(self.eval(st[2]))
        elif kind == "clear":
            self.lists[st[1]] = []
        elif kind == "pop":
            lst = self.lists.setdefault(st[1], [])
            idx = int(_num(self.eval(st[2]))) - 1
            if 0 <= idx < len(lst):
                del lst[idx]
        elif kind == "if":
            if _truth(self.eval(st[1])):
                self.exec_list(st[2])
        elif kind == "repeat":
            n = int(_num(self.eval(st[1])))
            if n > STEP_CAP:
                raise ScratchFail("lặp quá dài")
            for _ in range(max(0, n)):
                self.exec_list(st[2])
        elif kind == "until":
            guard = 0
            while not _truth(self.eval(st[1])):
                guard += 1
                if guard > STEP_CAP:
                    raise ScratchFail("lặp đến khi quá dài")
                self.exec_list(st[2])
        else:
            raise ScratchFail(kind)

    def eval(self, expr):
        return _eval(str(expr).strip(), self)


def _show(v):
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, float):
        if v.is_integer():
            return str(int(v))
        return str(v)
    return str(v)


def _num(v):
    if isinstance(v, bool):
        return 1 if v else 0
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, str) and re.fullmatch(r"-?\d+", v):
        return int(v)
    return 0


def _truth(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    if isinstance(v, str):
        return v not in ("", "0")
    return bool(v)


def _eval(expr, vm):
    expr = expr.strip()
    if not expr:
        return 0
    if expr.startswith("(") and _match(expr, 0) == len(expr) - 1:
        return _eval_inner(expr[1:-1].strip(), vm)
    if expr.startswith("[") and expr.endswith("]") and _match(expr, 0) == len(expr) - 1:
        return expr[1:-1]
    if re.fullmatch(r"-?\d+", expr):
        return int(expr)
    if expr == "trả lời":
        return vm.answer
    if re.fullmatch(r"[0-9A-Za-zÀ-ỹ_]+", expr):
        return vm.vars.get(expr, 0)
    return _eval_inner(expr, vm)


def _match(s, i):
    open_ch = s[i]
    close = ")" if open_ch == "(" else "]"
    depth = 0
    j = i
    while j < len(s):
        if open_ch == "(" and s[j] == "[":
            k = s.find("]", j + 1)
            if k < 0:
                raise ScratchFail("thiếu ngoặc " + s[:48])
            j = k + 1
            continue
        if s[j] == open_ch:
            depth += 1
        elif s[j] == close:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ScratchFail("thiếu ngoặc " + s[:48])


def _atoms(s):
    items = []
    i = 0
    n = len(s)
    keys = ("chia lấy dư", "lũy thừa", "hoặc", "và", "của")
    while i < n:
        if s[i].isspace():
            i += 1
            continue
        if s[i] in "()[]":
            j = _match(s, i)
            items.append(s[i:j + 1])
            i = j + 1
            continue
        hit = None
        for key in keys:
            if s.startswith(key, i) and (i + len(key) == n or not s[i + len(key)].isalnum()):
                hit = key
                break
        if hit:
            items.append(hit)
            i += len(hit)
            continue
        if s[i] in "+-*/=<>":
            op = s[i]
            if i + 1 < n and s[i + 1] == "=" and s[i] in "<>":
                op += "="
            items.append(op)
            i += len(op)
            continue
        j = i
        while j < n and not s[j].isspace() and s[j] not in "()[]+-*/=<>":
            j += 1
        items.append(s[i:j])
        i = j
    return items


def _eval_inner(s, vm):
    if s.startswith("không ") or s == "không":
        return not _truth(_eval(s[len("không"):].strip() or "0", vm))
    if s.startswith("làm tròn xuống"):
        return _floor(_eval(s[len("làm tròn xuống"):].strip(), vm))
    if s.startswith("độ dài của"):
        return _length(_eval(s[len("độ dài của"):].strip(), vm), s, vm)
    if s.startswith("chữ thứ"):
        return _char_at(s, vm)
    if s.startswith("nối"):
        return _join(s[len("nối"):].strip(), vm)
    if s.startswith("mục"):
        return _item(s, vm)
    if s in ("trả lời",):
        return vm.answer
    items = _atoms(s)
    if items and all(re.fullmatch(r"[A-Za-zÀ-ỹ_]+", it) for it in items):
        name = " ".join(items)
        if name == "trả lời":
            return vm.answer
        return vm.vars.get(name, 0)
    if len(items) == 1:
        return _eval(items[0], vm)
    return _fold(items, vm)


def _floor(v):
    import math
    return int(math.floor(_num(v)))


def _length(val, raw, vm):
    m = re.search(r"\[([^\]]+)\]", raw)
    if m and raw.strip().endswith("[" + m.group(1) + "]"):
        return len(vm.lists.get(m.group(1), []))
    if isinstance(val, list):
        return len(val)
    return len(str(val))


def _char_at(s, vm):
    # chữ thứ (i) của (text)
    rest = s[len("chữ thứ"):].strip()
    items = _atoms(rest)
    if "của" not in items:
        raise ScratchFail("chữ thứ thiếu của")
    k = items.index("của")
    idx = int(_num(_eval(" ".join(items[:k]), vm)))
    text = _eval(" ".join(items[k + 1:]), vm)
    text = str(text)
    if 1 <= idx <= len(text):
        return text[idx - 1]
    return ""


def _join(rest, vm):
    items = _atoms(rest)
    if "và" not in items:
        return _show(_eval(rest, vm))
    k = items.index("và")
    left = _show(_eval(" ".join(items[:k]), vm))
    right = _show(_eval(" ".join(items[k + 1:]), vm))
    return left + right


def _item(s, vm):
    rest = s[len("mục"):].strip()
    items = _atoms(rest)
    if "của" not in items:
        raise ScratchFail("mục thiếu của")
    k = items.index("của")
    idx = int(_num(_eval(" ".join(items[:k]), vm)))
    name = " ".join(items[k + 1:]).strip()
    m = re.search(r"\[([^\]]+)\]", name)
    key = m.group(1) if m else name
    lst = vm.lists.get(key, [])
    if 1 <= idx <= len(lst):
        return lst[idx - 1]
    return 0


def _fold(items, vm):
    for ops in (("hoặc",), ("và",), ("=", ">", "<", ">=", "<="), ("+", "-"), ("*", "/"), ("chia lấy dư", "lũy thừa")):
        depth_ops = [i for i, it in enumerate(items) if it in ops]
        if not depth_ops:
            continue
        i = depth_ops[-1]
        if items[i] in ("và", "hoặc"):
            left = _fold(items[:i], vm) if i else 0
            if items[i] == "và" and not _truth(left):
                return False
            if items[i] == "hoặc" and _truth(left):
                return True
            right = _fold(items[i + 1:], vm) if i + 1 < len(items) else 0
            return _truth(right)
        left = _fold(items[:i], vm) if i else 0
        right = _fold(items[i + 1:], vm) if i + 1 < len(items) else 0
        return _apply(items[i], left, right)
    if len(items) == 1:
        return _eval(items[0], vm)
    raise ScratchFail("biểu thức " + " ".join(items)[:80])


def _apply(op, left, right):
    if op == "hoặc":
        return _truth(left) or _truth(right)
    if op == "và":
        return _truth(left) and _truth(right)
    if op in ("=", ">", "<", ">=", "<="):
        return _cmp(op, left, right)
    ln, rn = _num(left), _num(right)
    if op == "+":
        return ln + rn
    if op == "-":
        return ln - rn
    if op == "*":
        return ln * rn
    if op == "/":
        if rn == 0:
            raise ScratchFail("chia 0")
        if int(ln) == ln and int(rn) == rn and int(ln) % int(rn) == 0:
            return int(ln) // int(rn)
        return ln / rn
    if op == "chia lấy dư":
        if rn == 0:
            raise ScratchFail("chia dư 0")
        return int(ln) % int(rn)
    if op == "lũy thừa":
        exp = int(rn)
        base = int(ln)
        if exp < 0:
            raise ScratchFail("mũ âm")
        if exp > 12 and abs(base) > 1:
            raise ScratchFail("mũ quá lớn")
        return base ** exp
    raise ScratchFail(op)


def _cmp(op, left, right):
    if isinstance(left, str) or isinstance(right, str):
        if not (isinstance(left, str) and re.fullmatch(r"-?\d+", left) and isinstance(right, (int, float))):
            if isinstance(left, str) and not re.fullmatch(r"-?\d+", str(left)):
                ls, rs = str(left), str(right)
                if op == "=":
                    return ls == rs
                if op == ">":
                    return ls > rs
                if op == "<":
                    return ls < rs
                if op == ">=":
                    return ls >= rs
                return ls <= rs
    ln, rn = _num(left), _num(right)
    if op == "=":
        return ln == rn
    if op == ">":
        return ln > rn
    if op == "<":
        return ln < rn
    if op == ">=":
        return ln >= rn
    return ln <= rn
