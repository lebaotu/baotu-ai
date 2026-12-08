#!/usr/bin/env python3
"""Sinh kho bài gốc: mỗi bài một thuật toán, không nhân câu chuyện."""
import json, random, subprocess, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_CORE = ROOT / "src/lib/tht/goc-core.ts"
OUT_MOLDS = ROOT / "src/lib/tht/goc-molds.ts"

ACTORS = [
    "Bạn Na", "Bạn Khoa", "Bạn Hà", "Bạn My", "Bạn Tú", "Bạn Bi", "Bạn Lan", "Bạn Hùng",
    "Cô Mai", "Thầy Nam", "Ông ngoại", "Bà nội", "Mẹ của An", "Bố của Vy", "Bạn Chi", "Bạn Dũng",
    "Bạn Oanh", "Bạn Phúc", "Bạn Quân", "Bạn Trang", "Bạn Sơn", "Bạn Yến", "Bạn Khang", "Bạn Liên",
]
PLACES = [
    "thư viện trường", "sân chào cờ", "hội trường", "bếp ăn bán trú", "bãi biển Mỹ Khê",
    "chân cầu Rồng", "chợ Hàn", "sân Trung thu", "nhà ông ngoại", "phòng tin học",
    "sân thể dục", "vườn trường", "cổng trường", "nhà xe", "phòng y tế",
    "lớp năm", "lớp bốn", "lớp ba", "hành lang tầng hai", "sân khấu ngày hội",
]

problems = []

def add(pid, cat, diff, title, rule, ask, mode, shape, py_body, js_body, scratch):
    problems.append({
        "id": pid, "cat": cat, "diff": diff, "title": title, "rule": rule.strip(),
        "ask": ask.strip(), "mode": mode, "shape": shape,
        "py": py_body.strip() + "\n", "js": js_body.strip(), "scratch": scratch,
        "lock": False, "story": None,
    })

def B(*lines):
    out = ["khi bấm vào lá cờ xanh"]
    for ln in lines:
        dots = 0
        while ln.startswith("."):
            dots += 1
            ln = ln[1:]
        out.append("    " * (dots + 1) + ln)
    return "\n".join(out) + "\n"

def use_story(*lines):
    problems[-1]["story"] = list(lines)

def lock_nc():
    problems[-1]["diff"] = "nc"
    problems[-1]["lock"] = True


def sc_n(expr):
    return (
        "khi bấm vào lá cờ xanh\n"
        "    hỏi [Nhập n] và đợi\n"
        "    đặt n thành (trả lời)\n"
        f"    nói ({expr})\n"
    )

def sc_ab(expr):
    return (
        "khi bấm vào lá cờ xanh\n"
        "    hỏi [Nhập số thứ nhất] và đợi\n"
        "    đặt a thành (trả lời)\n"
        "    hỏi [Nhập số thứ hai] và đợi\n"
        "    đặt b thành (trả lời)\n"
        f"    nói ({expr})\n"
    )

def sc_abc(lines):
    head = (
        "khi bấm vào lá cờ xanh\n"
        "    hỏi [Nhập số thứ nhất] và đợi\n"
        "    đặt a thành (trả lời)\n"
        "    hỏi [Nhập số thứ hai] và đợi\n"
        "    đặt b thành (trả lời)\n"
        "    hỏi [Nhập số thứ ba] và đợi\n"
        "    đặt c thành (trả lời)\n"
    )
    return head + "".join("    " + ln + "\n" for ln in lines)

def sc_arr(inner):
    head = (
        "khi bấm vào lá cờ xanh\n"
        "    hỏi [Nhập n] và đợi\n"
        "    đặt n thành (trả lời)\n"
    )
    body = "".join("    " + ln + "\n" for ln in inner)
    return head + body

def sc_for(inner_lines, init_lines=("đặt Tong thành (0)",), say="Tong"):
    out = ["khi bấm vào lá cờ xanh", "    hỏi [Nhập n] và đợi", "    đặt n thành (trả lời)"]
    out += ["    " + x for x in init_lines]
    out += ["    đặt i thành (1)", "    lặp lại (n) lần"]
    for ln in inner_lines:
        out.append("        " + ln)
    out += ["        thay đổi i một lượng (1)", "    (hết lặp)", f"    nói ({say})"]
    return "\n".join(out) + "\n"

def arr_fold(init_lines, inner_lines, say="Tong"):
    lines = list(init_lines) + [
        "lặp lại (n) lần",
        "    hỏi [Nhập số tiếp theo] và đợi",
        "    đặt So thành (trả lời)",
        *["    " + ln for ln in inner_lines],
        "(hết lặp)",
        f"nói ({say})",
    ]
    return sc_arr(lines)


# ---------- Số học ----------
N1 = ("n", 1, 1_000_000)
N1S = ("n", 1, 20)
N60 = ("n", 1, 60)
N12 = ("n", 1, 1_000_000_000_000)
AB = ("ab", 1, 1_000_000)
AB0 = ("ab", 0, 1_000_000)
ABC = ("abc", 1, 1_000_000)
BIG8 = ("big", 8)
ACN = ("acn", 1_000_000_000_000)

add("tong-1-n", "sohoc", "de", "Ghế một dãy",
    "Ở hội trường, hàng ghế được ghi số từ 1 đến n. Cần cộng số ghế của mọi hàng trong dãy đó.",
    "tính tổng 1 + 2 + … + n", "n", N1, "print(n * (n + 1) // 2)",
    "const out = n * (n + 1n) / 2n;",
    sc_n("làm tròn xuống (((n) * ((n) + (1))) / (2))"))

add("tong-chan-den-n", "sohoc", "de", "Bút chì số chẵn",
    "Hộp bút được đánh số từ 1 đến n. Chỉ cộng các số chẵn. Nếu n lẻ thì số chẵn lớn nhất là n trừ 1. Nếu không có số chẵn thì kết quả là 0.",
    "tính tổng các số chẵn từ 1 đến n", "n", N1, "k = n // 2\nprint(k * (k + 1))",
    "const k = n / 2n; const out = k * (k + 1n);",
    sc_n("((làm tròn xuống ((n) / (2))) * ((làm tròn xuống ((n) / (2))) + (1)))"))

add("bi-van-le", "sohoc", "de", "Bi các ván lẻ",
    "Bạn Bi chơi bắn bi. Ván 1 được 1 điểm, ván 3 được 3 điểm, ván 5 được 5 điểm. Chỉ cộng các ván lẻ không vượt quá n. Mọi điểm đều không âm.",
    "tính tổng điểm các ván lẻ từ 1 đến n", "n", N1, "k = (n + 1) // 2\nprint(k * k)",
    "const k = (n + 1n) / 2n; const out = k * k;",
    sc_n("((làm tròn xuống (((n) + (1)) / (2))) * (làm tròn xuống (((n) + (1)) / (2))))"))
problems[-1]["story"] = [
    "Bạn Bi chơi bắn bi trên sân thể dục.",
    "Ván thứ nhất được 1 điểm, rồi chỉ tính các ván lẻ 3, 5, 7 cho đến khi không vượt quá n.",
    "Số ván lẻ bằng phần nguyên của n cộng 1 rồi chia 2.",
    "Tổng điểm bằng số ván lẻ nhân với chính nó, nên không bao giờ âm.",
    "Em hãy viết chương trình tính tổng điểm các ván lẻ đó.",
]
problems[-1]["lock"] = True

add("tong-binh-phuong", "sohoc", "tb", "Ô vuông xếp chồng",
    "Bình phương của một số là số đó nhân với chính nó. Cần cộng 1² + 2² + … + n².",
    "tính tổng các bình phương từ 1 đến n", "n", ("n", 1, 100_000),
    "print(n * (n + 1) * (2 * n + 1) // 6)",
    "const out = n * (n + 1n) * (2n * n + 1n) / 6n;",
    sc_n("làm tròn xuống ((((n) * ((n) + (1))) * (((2) * (n)) + (1))) / (6))"))

add("tong-lap-phuong", "sohoc", "tb", "Khối lập phương",
    "Lập phương của một số là số đó nhân ba lần. Tổng 1³ + 2³ + … + n³ bằng bình phương của tổng 1 + 2 + … + n.",
    "tính tổng các lập phương từ 1 đến n", "n", ("n", 1, 100_000),
    "s = n * (n + 1) // 2\nprint(s * s)",
    "const s = n * (n + 1n) / 2n; const out = s * s;",
    sc_n("((làm tròn xuống (((n) * ((n) + (1))) / (2))) * (làm tròn xuống (((n) * ((n) + (1))) / (2))))"))

add("giai-thua", "sohoc", "de", "Cách xếp hàng",
    "Có n bạn xếp thành một hàng dọc. Số cách xếp bằng tích 1 × 2 × … × n. Với n bằng 1 thì có đúng 1 cách.",
    "tính số cách xếp n bạn", "n", N1S, "p = 1\nfor i in range(1, n + 1):\n    p *= i\nprint(p)",
    "let p = 1n; for (let i = 1n; i <= n; i++) p *= i; const out = p;",
    "khi bấm vào lá cờ xanh\n    hỏi [Nhập n] và đợi\n    đặt n thành (trả lời)\n    đặt p thành (1)\n    đặt i thành (1)\n    lặp lại (n) lần\n        đặt p thành ((p) * (i))\n        thay đổi i một lượng (1)\n    (hết lặp)\n    nói (p)\n")

add("uoc-chung-lon", "sohoc", "de", "Chia kẹo đều",
    "Có a viên kẹo và b cái túi. Ước chung là số chia hết cả hai số. Cần tìm ước chung lớn nhất. Nếu một số là 0 thì kết quả là số còn lại.",
    "tính ước chung lớn nhất của a và b", "ab", AB0,
    "x, y = a, b\nwhile y:\n    x, y = y, x % y\nprint(x)",
    "let x = a, y = b; while (y) { const t = x % y; x = y; y = t; } const out = x;",
    "khi bấm vào lá cờ xanh\n    hỏi [Nhập a] và đợi\n    đặt a thành (trả lời)\n    hỏi [Nhập b] và đợi\n    đặt b thành (trả lời)\n    lặp lại cho đến khi ((b) = (0))\n        đặt t thành ((a) chia lấy dư (b))\n        đặt a thành (b)\n        đặt b thành (t)\n    (hết lặp)\n    nói (a)\n")

add("boi-chung-nho", "sohoc", "de", "Lịch trùng tiết",
    "Tiết học của tổ một lặp lại sau a ngày, tổ hai sau b ngày. Bội chung nhỏ nhất là ngày sớm nhất cả hai cùng có tiết, tính bằng a nhân b rồi chia cho ước chung lớn nhất. Nếu a hoặc b bằng 0 thì kết quả là 0.",
    "tính bội chung nhỏ nhất của a và b", "ab", AB0,
    "x, y = a, b\nwhile y:\n    x, y = y, x % y\nprint(0 if a == 0 or b == 0 else a // x * b)",
    "let x = a, y = b; while (y) { const t = x % y; x = y; y = t; } const out = (a === 0n || b === 0n) ? 0n : (a / x) * b;",
    "khi bấm vào lá cờ xanh\n    hỏi [Nhập a] và đợi\n    đặt a thành (trả lời)\n    hỏi [Nhập b] và đợi\n    đặt b thành (trả lời)\n    đặt x thành (a)\n    đặt y thành (b)\n    lặp lại cho đến khi ((y) = (0))\n        đặt t thành ((x) chia lấy dư (y))\n        đặt x thành (y)\n        đặt y thành (t)\n    (hết lặp)\n    nếu (((a) = (0)) hoặc ((b) = (0))) thì\n        nói (0)\n    (hết nếu)\n    nếu không (((a) = (0)) hoặc ((b) = (0))) thì\n        nói (làm tròn xuống (((a) / (x)) * (b)))\n    (hết nếu)\n")


PRE_PY = {
    "n": "n = int(input())\n",
    "ab": "a, b = map(int, input().split())\n",
    "abc": "a, b, c = map(int, input().split())\n",
    "four": "a, b, c, d = map(int, input().split())\n",
    "arr": "n = int(input())\na = list(map(int, input().split()))\n",
    "arrk": "n, k = map(int, input().split())\na = list(map(int, input().split()))\n",
    "arrlr": "n = int(input())\na = list(map(int, input().split()))\nl, r = map(int, input().split())\n",
    "str": "s = input().strip()\n",
    "chstr": "s = input().strip()\n",
    "grid": "a, b = map(int, input().split())\n",
    "mat": "n, m = map(int, input().split())\ng = [list(map(int, input().split())) for _ in range(n)]\n",
    "hm": "h, m = map(int, input().split())\n",
    "hmk": "h, m, k = map(int, input().split())\n",
    "dates": "d1, m1, d2, m2 = map(int, input().split())\n",
    "lr": "l, r = map(int, input().split())\n",
    "big": "s = input().strip()\nn = int(s)\n",
    "acn": "a, c, n = map(int, input().split())\n",
    "nmx": "n, m, x = map(int, input().split())\n",
    "letter": "ch = input().strip()\ns = input().strip()\n",
    "kstr": "k = int(input())\ns = input().strip()\n",
    "iv": "n = int(input())\nseg = [tuple(map(int, input().split())) for _ in range(n)]\n",
    "cook": "n = int(input())\ng = list(map(int, input().split()))\nm = int(input())\nsz = list(map(int, input().split()))\n",
}
PRE_JS = {
    "n": "const n = BigInt((input.trim().split(/\\s+/)[0]) || '0');",
    "ab": "const ps = input.trim().split(/\\s+/).map(BigInt); const a = ps[0], b = ps[1];",
    "abc": "const ps = input.trim().split(/\\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];",
    "four": "const ps = input.trim().split(/\\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];",
    "arr": "const ls = input.trim().split(/\\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\\s+/).filter(Boolean).map(BigInt);",
    "arrk": "const ls = input.trim().split(/\\n/); const hk = ls[0].trim().split(/\\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\\s+/).filter(Boolean).map(BigInt);",
    "arrlr": "const ls = input.trim().split(/\\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\\s+/).filter(Boolean).map(BigInt); const lr = ls[2].trim().split(/\\s+/).map(BigInt); const l = lr[0], r = lr[1];",
    "str": "const s = input.trim();",
    "chstr": "const s = input.trim();",
    "grid": "const ps = input.trim().split(/\\s+/).map(BigInt); const a = ps[0], b = ps[1];",
    "mat": "const ls = input.trim().split(/\\n/); const nm = ls[0].trim().split(/\\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\\s+/).filter(Boolean).map(BigInt));",
    "hm": "const ps = input.trim().split(/\\s+/).map(BigInt); const h = ps[0], m = ps[1];",
    "hmk": "const ps = input.trim().split(/\\s+/).map(BigInt); const h = ps[0], m = ps[1], k = ps[2];",
    "dates": "const ps = input.trim().split(/\\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];",
    "lr": "const ps = input.trim().split(/\\s+/).map(BigInt); const l = ps[0], r = ps[1];",
    "big": "const s = input.trim(); const n = BigInt(s);",
    "acn": "const ps = input.trim().split(/\\s+/).map(BigInt); const a = ps[0], c = ps[1], n = ps[2];",
    "nmx": "const ps = input.trim().split(/\\s+/).map(BigInt); const n = ps[0], m = ps[1], x = ps[2];",
    "letter": "const ls = input.trim().split(/\\n/); const ch = ls[0].trim(); const s = (ls[1] ?? '').trim();",
    "kstr": "const ls = input.trim().split(/\\n/); const k = Number(ls[0]); const s = (ls[1] ?? '').trim();",
    "iv": "const ls = input.trim().split(/\\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\\s+/).map(Number));",
    "cook": "const ls = input.trim().split(/\\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\\s+/).map(Number);",
}
SPEC = {
    "n": ("Một dòng ghi số tự nhiên n.", "Một dòng ghi một số tự nhiên."),
    "ab": ("Một dòng ghi hai số tự nhiên a và b, cách nhau bởi một dấu cách.", "Một dòng ghi một số tự nhiên."),
    "abc": ("Một dòng ghi ba số tự nhiên, cách nhau bởi một dấu cách.", "Một dòng ghi một số tự nhiên."),
    "four": ("Một dòng ghi bốn số tự nhiên, cách nhau bởi một dấu cách.", "Một dòng ghi một số tự nhiên."),
    "arr": ("Dòng 1 ghi số phần tử n. Dòng 2 ghi n số tự nhiên, cách nhau bởi một dấu cách.", "Một dòng ghi một số tự nhiên."),
    "arrk": ("Dòng 1 ghi n và k, cách nhau bởi một dấu cách. Dòng 2 ghi n số tự nhiên.", "Một dòng ghi một số tự nhiên."),
    "arrlr": ("Dòng 1 ghi n. Dòng 2 ghi n số tự nhiên. Dòng 3 ghi hai chỉ số L và R, tính từ 1.", "Một dòng ghi một số tự nhiên."),
    "str": ("Một dòng ghi xâu chỉ gồm các chữ cái thường được nêu trong đề.", "Một dòng ghi một số tự nhiên."),
    "chstr": ("Một dòng ghi một câu gồm chữ cái thường và dấu cách.", "Một dòng ghi một số tự nhiên."),
    "grid": ("Một dòng ghi hai số tự nhiên là số hàng và số cột.", "Một dòng ghi một số tự nhiên."),
    "mat": ("Dòng 1 ghi số dòng n và số cột m. n dòng sau, mỗi dòng m số tự nhiên.", "Một dòng ghi một số tự nhiên."),
    "hm": ("Một dòng ghi giờ h và phút m, cách nhau bởi một dấu cách.", "Một dòng ghi một số tự nhiên."),
    "hmk": ("Một dòng ghi giờ h, phút m và số phút cộng thêm k.", "Một dòng ghi kết quả."),
    "dates": ("Một dòng ghi ngày, tháng của mốc đầu rồi ngày, tháng của mốc sau, trong năm không nhuận. Mốc sau không đứng trước mốc đầu.", "Một dòng ghi một số tự nhiên."),
    "lr": ("Một dòng ghi hai số L và R, với L không lớn hơn R.", "Một dòng ghi một số tự nhiên."),
    "big": ("Một dòng ghi một số tự nhiên, không có chữ số 0 ở đầu.", "Một dòng ghi một số tự nhiên."),
    "acn": ("Một dòng ghi ba số a, c và n. a và c từ 2 đến 9.", "Một dòng ghi một chữ số."),
    "nmx": ("Một dòng ghi n, m và x. x không lớn hơn m.", "Một dòng ghi một số tự nhiên."),
    "letter": ("Dòng 1 ghi một chữ cái thường. Dòng 2 ghi một câu chữ thường, có thể có dấu cách.", "Một dòng ghi một số tự nhiên."),
    "kstr": ("Dòng 1 ghi số tự nhiên k. Dòng 2 ghi một xâu chữ thường.", "Một dòng ghi một số tự nhiên."),
    "iv": ("Dòng 1 ghi n. n dòng sau, mỗi dòng hai số L và R là đầu và cuối một đoạn, L nhỏ hơn R.", "Một dòng ghi một số tự nhiên."),
    "cook": ("Dòng 1 ghi n. Dòng 2 ghi n số. Dòng 3 ghi m. Dòng 4 ghi m số.", "Một dòng ghi một số tự nhiên."),
}

def shape_ts(sh):
    k = sh[0]
    if k in ("n", "ab", "abc", "four", "grid"):
        return '{ k: "%s", min: %d, max: %d }' % (k, sh[1], sh[2])
    if k == "arr":
        return '{ k: "arr", nMin: %d, nMax: %d, vMin: %d, vMax: %d }' % sh[1:]
    if k == "arrk":
        return '{ k: "arrk", nMin: %d, nMax: %d, vMin: %d, vMax: %d, kMin: %d, kMax: %d }' % sh[1:]
    if k == "str":
        return '{ k: "str", min: %d, max: %d, abc: %s }' % (sh[1], sh[2], json.dumps(sh[3], ensure_ascii=False))
    if k == "chstr":
        return '{ k: "chstr", min: %d, max: %d, abc: %s }' % (sh[1], sh[2], json.dumps(sh[3], ensure_ascii=False))
    if k == "mat":
        return '{ k: "mat", nMin: %d, nMax: %d, vMin: %d, vMax: %d }' % sh[1:]
    if k == "hm":
        return '{ k: "hm" }'
    if k == "hmk":
        return '{ k: "hmk" }'
    if k == "dates":
        return '{ k: "dates" }'
    if k == "lr":
        return '{ k: "lr", max: %d }' % sh[1]
    if k == "big":
        return '{ k: "big", digits: %d }' % sh[1]
    if k == "acn":
        return '{ k: "acn", max: %d }' % sh[1]
    if k == "nmx":
        return '{ k: "nmx", min: %d, max: %d }' % (sh[1], sh[2])
    if k == "arrlr":
        return '{ k: "arrlr", nMax: %d, vMax: %d }' % (sh[1], sh[2])
    if k == "letter":
        return '{ k: "letter", sMin: %d, sMax: %d }' % (sh[1], sh[2])
    if k == "kstr":
        return '{ k: "kstr", kMin: %d, kMax: %d, sMin: %d, sMax: %d, abc: %s }' % (sh[1], sh[2], sh[3], sh[4], json.dumps(sh[5], ensure_ascii=False))
    if k == "iv":
        return '{ k: "iv", nMin: %d, nMax: %d, tMax: %d }' % sh[1:]
    if k == "cook":
        return '{ k: "cook", nMax: %d, vMax: %d }' % (sh[1], sh[2])
    raise ValueError(sh)

def story_of(p, index):
    if p.get("story"):
        return p["story"]
    actor = ACTORS[index % len(ACTORS)]
    place = PLACES[(index * 5 + 3) % len(PLACES)]
    bits = [x.strip() for x in p["rule"].replace("?", ".").split(".") if x.strip()]
    rules = [b + "." for b in bits[:4]]
    if len(bits) > 4:
        rules = [bits[0] + ".", bits[1] + ".", " ".join(bits[2:-1]) + ".", bits[-1] + "."]
    openers = [
        f"{actor} đang giải bài {p['title']} ở {place}.",
        f"Ở {place}, {actor} gặp bài {p['title']}.",
        f"{p['title']} là việc {actor} cần làm xong tại {place}.",
        f"{actor} mở vở ở {place} và đọc đề {p['title']}.",
    ]
    return [openers[index % 4], *rules, f"Em hãy viết chương trình {p['ask']}."][:6]

def shape_limit(sh):
    k = sh[0]
    if k in ("n", "ab", "abc", "four", "grid"):
        return sh[2]
    if k == "lr":
        return sh[1]
    if k == "acn":
        return sh[1]
    if k == "nmx":
        return sh[2]
    if k == "arr":
        return max(sh[2], sh[4])
    if k == "arrk":
        return max(sh[2], sh[4], sh[6])
    if k == "arrlr":
        return max(sh[1], sh[2])
    if k in ("str", "chstr"):
        return sh[2]
    if k == "mat":
        return max(sh[2], sh[4])
    if k == "big":
        return 10 ** 12 if sh[1] > 6 else 10 ** sh[1]
    if k == "kstr":
        return sh[4]
    if k == "letter":
        return sh[2]
    if k == "iv":
        return max(sh[2], sh[3])
    if k == "cook":
        return max(sh[1], sh[2])
    return 300

def balance():
    for p in problems:
        if shape_limit(p["shape"]) > 1_000_000:
            p["diff"] = "nc"
            p["lock"] = True
    cats = ["sohoc", "doisong", "dayso", "xau", "demtohop", "mophong", "thamlam", "hinhluoi"]
    for cat in cats:
        items = [p for p in problems if p["cat"] == cat]
        by = {"de": [], "tb": [], "nc": []}
        for p in items:
            by[p["diff"]].append(p)
        guard = 0
        while guard < 80:
            guard += 1
            small = [d for d in ("de", "tb", "nc") if len(by[d]) < 8]
            if not small:
                break
            target = small[0]
            donor = max(("de", "tb", "nc"), key=lambda d: len(by[d]) if d != target else -1)
            movable = [p for p in by[donor] if not p.get("lock")]
            if not movable:
                break
            p = movable[-1]
            by[donor].remove(p)
            p["diff"] = target
            by[target].append(p)

def check_scratch_py(src, pid):
    body = [ln for ln in src.replace("\r", "").split("\n") if ln.strip()]
    index = 0
    while index < len(body) and body[index].lstrip().startswith("Tạo "):
        index += 1
    if index >= len(body) or body[index] != "khi bấm vào lá cờ xanh":
        return f"{pid}: Chưa bắt đầu bằng khi bấm vào lá cờ xanh"
    depth = 1
    said = False
    bare = False
    for raw in body[index + 1:]:
        spaces = len(raw) - len(raw.lstrip(" "))
        if spaces % 4:
            return f"{pid}: thụt lề {raw!r}"
        level = spaces // 4
        text = raw.strip()
        if text == "không thì":
            bare = True
        if text in ("(hết lặp)", "(hết nếu)"):
            if depth <= 0 or level != depth - 1:
                return f"{pid}: kết thúc sai {text}"
            depth -= 1
            continue
        if text == "không thì":
            if depth <= 0 or level != depth - 1:
                return f"{pid}: không thì sai"
            continue
        if level != depth:
            return f"{pid}: lệch {text} level {level} depth {depth}"
        if text.startswith("lặp") or text.startswith("nếu"):
            depth += 1
        if text.startswith("nói"):
            said = True
    if depth != 1:
        return f"{pid}: còn khối depth {depth}"
    if not said:
        return f"{pid}: thiếu nói"
    if bare:
        return f"{pid}: cấm nhánh không thì trống"
    if "\nnói (n)\n" in "\n" + src and "lặp" not in src and "chia" not in src and "×" not in src and "*" not in src:
        return f"{pid}: scratch chỉ nói n"
    return ""


EXPECT = {
    "den-long-trung-thu\t2 3 4": "2",
    "den-long-trung-thu\t7 7 3": "1",
    "so-bao-danh\t6": "13",
    "so-bao-danh\t11": "27",
    "bi-van-le\t4": "4",
    "bi-van-le\t5": "9",
    "vung-nghe-loa\t1": "9",
    "vung-nghe-loa\t3": "49",
    "chia-cam\t12": "6",
    "chia-cam\t13": "0",
    "tong-ghe-mot-cot\t3 4 2": "18",
    "tong-ghe-mot-cot\t2 3 3": "9",
    "doan-co-hai-mau\taab": "2",
    "doan-co-hai-mau\tabca": "3",
    "ban-cuoi-vong-tron\t5 2": "3",
    "ban-cuoi-vong-tron\t4 3": "1",
    "lech-hai-nua\t1992": "1",
    "lech-hai-nua\t1221": "0",
    "chu-so-day-lien\t11": "0",
    "chu-so-day-lien\t15": "2",
}

def cross_check(cases):
    import sys
    rng = random.Random(1)
    jobs = []
    by_id = {c["id"]: c for c in cases}
    for c in cases:
        for sample in sample_inputs(c, rng):
            jobs.append({"id": c["id"], "py": c["py"], "input": sample})
    for key in EXPECT:
        pid, sample = key.split("\t", 1)
        if pid in by_id:
            jobs.append({"id": pid, "py": by_id[pid]["py"], "input": sample})
    Path("/tmp/goc-jobs.json").write_text(json.dumps(jobs), encoding="utf-8")
    runner = r'''
import json, io, sys
from contextlib import redirect_stdout
jobs = json.load(open("/tmp/goc-jobs.json", encoding="utf-8"))
out = []
for j in jobs:
    buf = io.StringIO()
    old = sys.stdin
    sys.stdin = io.StringIO(j["input"] if str(j["input"]).endswith("\n") else j["input"] + "\n")
    err = None
    try:
        with redirect_stdout(buf):
            exec(j["py"], {"__name__": "__main__"})
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    finally:
        sys.stdin = old
    text = buf.getvalue().replace("\r\n", "\n").strip()
    out.append({"id": j["id"], "input": j["input"], "output": ("PYERR " + err) if err else text})
json.dump(out, open("/tmp/goc-check.json", "w", encoding="utf-8"), ensure_ascii=False)
print("PYCASES", len(out))
'''
    proc = subprocess.run([sys.executable, "-c", runner], text=True, capture_output=True, timeout=180)
    print(proc.stdout)
    if proc.returncode:
        print(proc.stderr[-800:])
        raise SystemExit(proc.returncode)
    bundle = json.loads(Path("/tmp/goc-check.json").read_text(encoding="utf-8"))
    bad_expect = 0
    for row in bundle:
        key = row["id"] + "\t" + str(row["input"]).strip()
        if key in EXPECT and row["output"] != EXPECT[key]:
            bad_expect += 1
            if bad_expect <= 15:
                print("EXPECT", key, "got", row["output"], "want", EXPECT[key])
        if str(row["output"]).startswith("PYERR"):
            print("PY FAIL", row["id"], row["output"][:200], "IN", str(row["input"])[:80])
            bad_expect += 1
        elif re_neg(str(row["input"])) or re_neg(str(row["output"])):
            print("NEG", row["id"], row["input"], row["output"])
            bad_expect += 1
    if bad_expect:
        raise SystemExit(1)
    script = r'''
import { solveGoc } from "CORE_TS";
import { readFileSync } from "fs";
const cases = JSON.parse(readFileSync("/tmp/goc-check.json", "utf8"));
let bad = 0;
for (const c of cases) {
  let got = "";
  try { got = String(solveGoc(c.id, c.input)).trim(); }
  catch (e) { got = "ERR " + e; }
  if (got !== String(c.output).trim()) {
    bad++;
    if (bad <= 20) console.log("BAD", c.id, JSON.stringify(c.input), "GOT", got, "EXP", c.output);
  }
}
console.log("CROSS", bad, "of", cases.length);
process.exit(bad ? 1 : 0);
'''
    Path("/tmp/goc-cross.mts").write_text(script.replace("CORE_TS", (ROOT / "src/lib/tht/goc-core.ts").as_posix()), encoding="utf-8")
    proc = subprocess.run(["node", "--experimental-strip-types", "/tmp/goc-cross.mts"], text=True, capture_output=True, timeout=180)
    print(proc.stdout)
    if proc.returncode:
        print(proc.stderr[-800:])
        raise SystemExit(proc.returncode)


def re_neg(text):
    import re
    return re.search(r"(^|[\s])-\d", text or "") is not None

def sample_inputs(c, rng):
    sh = tuple(c["shape"])
    k = sh[0]
    out = []
    def one():
        if k == "n":
            hi = min(sh[2], 40)
            return str(rng.randint(sh[1], max(sh[1], hi)))
        if k in ("ab", "abc", "four", "grid"):
            cnt = {"ab": 2, "abc": 3, "four": 4, "grid": 2}[k]
            hi = min(sh[2], 30)
            lo = sh[1]
            return " ".join(str(rng.randint(lo, max(lo, hi))) for _ in range(cnt))
        if k == "arr":
            n = rng.randint(sh[1], min(sh[2], 8))
            vals = [str(rng.randint(sh[3], min(sh[4], 20))) for _ in range(n)]
            return f"{n}\n{' '.join(vals)}"
        if k == "arrk":
            n = rng.randint(sh[1], min(sh[2], 8))
            kmax = min(sh[6], n)
            kk = rng.randint(sh[5], max(sh[5], kmax))
            vals = [str(rng.randint(sh[3], min(sh[4], 15))) for _ in range(n)]
            return f"{n} {kk}\n{' '.join(vals)}"
        if k == "arrlr":
            n = rng.randint(1, min(sh[1], 8))
            vals = [str(rng.randint(0, min(sh[2], 15))) for _ in range(n)]
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            return f"{n}\n{' '.join(vals)}\n{l} {r}"
        if k == "str":
            abc = sh[3]
            n = rng.randint(sh[1], min(sh[2], 8))
            return "".join(rng.choice(abc) for _ in range(n))
        if k == "chstr":
            abc = sh[3].replace(" ", "") or "abc"
            n = rng.randint(max(1, sh[1]), min(sh[2], 10))
            chars = [rng.choice(abc) for _ in range(n)]
            if n > 3:
                chars[n // 2] = " "
            return "".join(chars)
        if k == "mat":
            n = rng.randint(sh[1], min(sh[2], 4))
            m = rng.randint(sh[1], min(sh[2], 4))
            rows = [" ".join(str(rng.randint(sh[3], min(sh[4], 9))) for _ in range(m)) for _ in range(n)]
            return f"{n} {m}\n" + "\n".join(rows)
        if k == "hm":
            return f"{rng.randint(0, 23)} {rng.randint(0, 59)}"
        if k == "hmk":
            return f"{rng.randint(0, 23)} {rng.randint(0, 59)} {rng.randint(0, 300)}"
        if k == "dates":
            return "1 1 28 2"
        if k == "lr":
            r = rng.randint(1, min(sh[1], 30))
            l = rng.randint(1, r)
            return f"{l} {r}"
        if k == "big":
            d = rng.randint(1, sh[1])
            s = str(rng.randint(1, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(d - 1))
            return s
        if k == "acn":
            return f"{rng.randint(2, 9)} {rng.randint(2, 9)} {rng.randint(1, 12)}"
        if k == "nmx":
            n = rng.randint(sh[1], min(sh[2], 8))
            m = rng.randint(sh[1], min(sh[2], 8))
            x = rng.randint(1, m)
            return f"{n} {m} {x}"
        if k == "letter":
            n = rng.randint(sh[1], min(sh[2], 8))
            s = "".join(rng.choice("abc") for _ in range(n))
            return "a\n" + s
        if k == "kstr":
            n = rng.randint(sh[3], min(sh[4], 8))
            s = "".join(rng.choice(sh[5]) for _ in range(n))
            kk = rng.randint(sh[1], min(sh[2], n))
            return f"{kk}\n{s}"
        if k == "iv":
            n = rng.randint(sh[1], min(sh[2], 5))
            rows = []
            for _ in range(n):
                l = rng.randint(0, max(0, sh[3] - 2))
                r = rng.randint(l + 1, sh[3])
                rows.append(f"{l} {r}")
            return str(n) + "\n" + "\n".join(rows)
        if k == "cook":
            n = rng.randint(1, min(sh[1], 5))
            m = rng.randint(1, min(sh[1], 5))
            g = " ".join(str(rng.randint(1, min(sh[2], 9))) for _ in range(n))
            s = " ".join(str(rng.randint(1, min(sh[2], 9))) for _ in range(m))
            return f"{n}\n{g}\n{m}\n{s}"
        return "1"
    for _ in range(4):
        out.append(one())
    return out

TRACE_JS = r'''
function modPow(base: bigint, exp: bigint, mod: bigint): bigint {
  let r = 1n;
  base %= mod;
  while (exp > 0n) {
    if (exp & 1n) r = (r * base) % mod;
    base = (base * base) % mod;
    exp >>= 1n;
  }
  return r;
}
function doy(day: number, month: number): number {
  const md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  let s = day;
  for (let m = 1; m < month; m++) s += md[m];
  return s;
}
function traceGoc(id: string, input: string): string {
  try {
    if (id === "den-long-trung-thu") {
      const ps = input.trim().split(/\s+/).map(BigInt);
      const a = ps[0] ?? 0n;
      const c = ps[1] ?? 0n;
      const n = ps[2] ?? 0n;
      if (n > 8n) return `Giữ chữ số hàng đơn vị, bắt đầu từ ${a} rồi nhân với ${c} đúng ${n} lần. `;
      let x = a % 10n;
      const bits: string[] = [];
      for (let i = 0n; i < n; i++) {
        const prod = x * (c % 10n);
        const nxt = prod % 10n;
        bits.push(`${x}×${c % 10n}=${prod} nên chữ số tạm là ${nxt}`);
        x = nxt;
      }
      return `Bắt đầu từ ${a}, không bắt đầu từ 1. ` + bits.join(", ") + ". ";
    }
    if (id === "lech-hai-nua") {
      const s = input.trim();
      const h = Math.floor(s.length / 2);
      let trai = 0;
      let phai = 0;
      for (let i = 0; i < h; i++) trai += Number(s[i]);
      for (let i = s.length - h; i < s.length; i++) phai += Number(s[i]);
      const lon = Math.max(trai, phai);
      const nho = Math.min(trai, phai);
      return `Tổng nửa trái là ${trai}, tổng nửa phải là ${phai}, lấy ${lon} trừ ${nho}. `;
    }
    if (id === "vung-nghe-loa") {
      const n = BigInt(input.trim().split(/\s+/)[0] || "0");
      const side = 2n * n + 1n;
      return `Mỗi phía ${n} ô, cộng ô giữa, mỗi chiều có ${side} ô. Số ô là ${side}×${side}. `;
    }
    if (id === "bi-van-le") {
      const n = BigInt(input.trim().split(/\s+/)[0] || "0");
      const k = (n + 1n) / 2n;
      return `Có ${k} ván lẻ, tổng điểm bằng ${k}×${k}. `;
    }
    if (id === "tong-ghe-mot-cot") {
      const ps = input.trim().split(/\s+/).map(BigInt);
      const n = ps[0] ?? 0n;
      const m = ps[1] ?? 0n;
      const x = ps[2] ?? 0n;
      return `Cột ${x} của bảng ${n} hàng ${m} cột, ghế đánh số từ 1 theo từng hàng. `;
    }
  } catch {
    return "";
  }
  return "";
}

'''

def emit():
    from collections import Counter
    balance()
    ids = [p["id"] for p in problems]
    titles = [p["title"] for p in problems]
    pys = ["".join(p["py"].split()) for p in problems]
    assert len(ids) == len(set(ids)), "trùng id " + str([i for i in ids if ids.count(i) > 1][:8])
    assert len(titles) == len(set(titles)), "trùng tên " + str([t for t in titles if titles.count(t) > 1][:8])
    dup_py = [p["id"] for p in problems if pys.count("".join(p["py"].split())) > 1]
    assert len(pys) == len(set(pys)), "trùng thuật toán " + str(dup_py[:12])
    scratch_bad = []
    for p in problems:
        err = check_scratch_py(p["scratch"], p["id"])
        if err:
            scratch_bad.append(err)
        if "Việc hôm nay" in " ".join(p.get("story") or []):
            scratch_bad.append(p["id"] + ": câu chuyện cấm")
        if (p["diff"] in ("de", "tb")) and shape_limit(p["shape"]) > 1_000_000:
            scratch_bad.append(p["id"] + ": dễ/tb vượt 10^6")
    if scratch_bad:
        print("SCRATCH", len(scratch_bad))
        print("\n".join(scratch_bad[:30]))
        raise SystemExit(1)
    cats = Counter(p["cat"] for p in problems)
    diffs = Counter((p["cat"], p["diff"]) for p in problems)
    print("TOTAL", len(problems), dict(cats))
    print("DIFF", {k[0] + ":" + k[1]: v for k, v in sorted(diffs.items())})
    need = ["sohoc", "doisong", "dayso", "xau", "demtohop", "mophong", "thamlam", "hinhluoi"]
    for cat in need:
        n = cats[cat]
        if n < 64 or n > 80:
            raise SystemExit(f"thiếu bài {cat} {n}")
    if len(problems) < 500:
        raise SystemExit("chưa đủ 500")
    cases = []
    core = []
    core.append("// @ts-nocheck\n")
    core.append(TRACE_JS)
    core.append("const IDEA: Record<string, string> = {\n")
    for p in problems:
        core.append(f"  {json.dumps(p['id'])}: {json.dumps(p['rule'], ensure_ascii=False)},\n")
    core.append("};\n\n")
    core.append("export function explainGoc(id: string, input: string, output: string): string {\n")
    core.append("  const data = input.trim().replace(/\\n/g, ' ');\n")
    core.append("  const result = output.trim().replace(/\\n/g, ' | ');\n")
    core.append("  const extra = traceGoc(id, input);\n")
    core.append("  return `${extra}${IDEA[id] ?? ''} Với dữ liệu ${data}, kết quả là ${result}.`;\n}\n\n")
    core.append("export function solveGoc(id: string, input: string): string {\n  switch (id) {\n")
    molds = []
    molds.append('import { explainGoc, solveGoc } from "./goc-core";\n')
    molds.append('import type { Mold } from "./mold-kit";\n\n')
    molds.append("export const GOC_MOLDS: Mold[] = [\n")
    for i, p in enumerate(problems):
        py = PRE_PY[p["mode"]] + p["py"]
        if not py.endswith("\n"):
            py += "\n"
        js = PRE_JS[p["mode"]] + "\n" + p["js"] + "\nreturn String(out);"
        core.append(f"    case {json.dumps(p['id'])}: {{\n{js}\n    }}\n")
        story = story_of(p, i)
        inp, outp = SPEC[p["mode"]]
        molds.append("  {\n")
        molds.append(f"    id: {json.dumps(p['id'])},\n")
        molds.append(f"    cat: {json.dumps(p['cat'])},\n")
        molds.append(f"    diff: {json.dumps(p['diff'])},\n")
        molds.append("    hard: 0,\n")
        molds.append(f"    vat: {json.dumps(p['id'])},\n")
        molds.append(f"    goal: {json.dumps(p['ask'], ensure_ascii=False)},\n")
        molds.append(f"    rule: {json.dumps(p['rule'], ensure_ascii=False)},\n")
        molds.append(f"    idea: {json.dumps(p['rule'], ensure_ascii=False)},\n")
        molds.append(f"    title: {json.dumps(p['title'], ensure_ascii=False)},\n")
        molds.append(f"    story: {json.dumps(story, ensure_ascii=False)},\n")
        molds.append(f"    inputSpec: {json.dumps(inp, ensure_ascii=False)},\n")
        molds.append(f"    outputSpec: {json.dumps(outp, ensure_ascii=False)},\n")
        molds.append(f"    shape: {shape_ts(p['shape'])},\n")
        molds.append(f"    solve: (input) => solveGoc({json.dumps(p['id'])}, input),\n")
        molds.append(f"    explain: (input, output) => explainGoc({json.dumps(p['id'])}, input, output),\n")
        molds.append(f"    python: {json.dumps(py, ensure_ascii=False)},\n")
        molds.append(f"    scratch: {json.dumps(p['scratch'], ensure_ascii=False)},\n")
        molds.append("  },\n")
        cases.append({"id": p["id"], "py": py, "mode": p["mode"], "shape": p["shape"], "diff": p["diff"]})
    core.append("    default: return '0';\n  }\n}\n")
    molds.append("];\n")
    OUT_CORE.write_text("".join(core), encoding="utf-8")
    OUT_MOLDS.write_text("".join(molds), encoding="utf-8")
    Path("/tmp/goc-meta.json").write_text(json.dumps(cases), encoding="utf-8")
    print("wrote", OUT_CORE, OUT_MOLDS)
    cross_check(cases)

def load(name):
    path = Path(__file__).resolve().parent / name
    exec(path.read_text(encoding="utf-8"), globals())

for _name in ("goc_fill.py", "goc_doisong.py", "goc_dayso.py", "goc_xau.py", "goc_dem.py", "goc_mo.py", "goc_tham.py", "goc_hinh.py"):
    load(_name)
emit()




