# 64 bài dãy số. Mảng không âm.
A = ("arr", 1, 400, 0, 1000)
AS = ("arr", 1, 80, 0, 20)
ABIG = ("arr", 1, 1500, 0, 1_000_000)
K = ("arrk", 1, 400, 0, 1000, 1, 80)
KS = ("arrk", 1, 80, 0, 30, 1, 40)
LR = ("arrlr", 300, 1000)

def Y(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "dayso", diff, title, rule, ask, mode, shape, py, js, sc)

def fold(inner, init=("đặt Tong thành (0)",), say="Tong"):
    return arr_fold(list(init), list(inner), say)

def nap(*lines):
    return "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        *lines)

def napk(*lines):
    return "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
        "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)",
        "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        *lines)

def naplr(*lines):
    return "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        "hỏi [Nhập L] và đợi", "đặt L thành (trả lời)",
        "hỏi [Nhập R] và đợi", "đặt R thành (trả lời)",
        *lines)

Y("tong-day-so", "de", "Tổng dãy số",
  "Dòng thứ hai có n số tự nhiên. Cộng hết các số đó.",
  "tính tổng các số trong dãy", "arr", A, "print(sum(a))",
  "let s = 0n; for (const x of a) s += x; const out = s;",
  fold(["thay đổi Tong một lượng (So)"]))

Y("so-lon-nhat-day", "de", "Số lớn nhất của dãy",
  "Trong n số tự nhiên, chọn số lớn nhất.",
  "cho biết số lớn nhất", "arr", A, "print(max(a))",
  "let m = a[0]; for (const x of a) if (x > m) m = x; const out = m;",
  fold(["nếu ((So) > (Tong)) thì", "    đặt Tong thành (So)", "(hết nếu)"], ("đặt Tong thành (0)",)))

Y("so-nho-nhat-day", "de", "Số nhỏ nhất của dãy",
  "Trong n số tự nhiên, chọn số nhỏ nhất.",
  "cho biết số nhỏ nhất", "arr", A, "print(min(a))",
  "let m = a[0]; for (const x of a) if (x < m) m = x; const out = m;",
  fold(["nếu ((So) < (Tong)) thì", "    đặt Tong thành (So)", "(hết nếu)"], ("đặt Tong thành (1000000000)",), "Tong"))

Y("dem-so-chan-day", "de", "Đếm số chẵn trong dãy",
  "Đếm trong dãy có bao nhiêu số chẵn. Số 0 cũng là số chẵn.",
  "đếm số chẵn", "arr", A, "print(sum(x % 2 == 0 for x in a))",
  "let c = 0n; for (const x of a) if (x % 2n === 0n) c++; const out = c;",
  fold(["nếu (((So) chia lấy dư (2)) = (0)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"]))

Y("dem-so-le-day", "de", "Đếm số lẻ trong dãy",
  "Đếm trong dãy có bao nhiêu số lẻ.",
  "đếm số lẻ", "arr", A, "print(sum(x % 2 == 1 for x in a))",
  "let c = 0n; for (const x of a) if (x % 2n === 1n) c++; const out = c;",
  fold(["nếu (((So) chia lấy dư (2)) = (1)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"]))

Y("tong-so-chan-day", "de", "Tổng số chẵn trong dãy",
  "Chỉ cộng các số chẵn trong dãy. Nếu không có số chẵn thì kết quả là 0.",
  "tính tổng các số chẵn", "arr", A, "print(sum(x for x in a if x % 2 == 0))",
  "let s = 0n; for (const x of a) if (x % 2n === 0n) s += x; const out = s;",
  fold(["nếu (((So) chia lấy dư (2)) = (0)) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)"]))

Y("tong-so-le-day", "de", "Tổng số lẻ trong dãy",
  "Chỉ cộng các số lẻ trong dãy. Nếu không có số lẻ thì kết quả là 0.",
  "tính tổng các số lẻ", "arr", A, "print(sum(x for x in a if x % 2 == 1))",
  "let s = 0n; for (const x of a) if (x % 2n === 1n) s += x; const out = s;",
  fold(["nếu (((So) chia lấy dư (2)) = (1)) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)"]))

Y("hieu-lon-nho", "de", "Hiệu lớn nhỏ",
  "Lấy số lớn nhất trong dãy trừ số nhỏ nhất.",
  "tính hiệu số lớn nhất và số nhỏ nhất", "arr", A,
  "print(max(a) - min(a))",
  "let hi = a[0]; let lo = a[0]; for (const x of a) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;",
  fold(["nếu ((So) > (Hi)) thì", "    đặt Hi thành (So)", "(hết nếu)", "nếu ((So) < (Lo)) thì", "    đặt Lo thành (So)", "(hết nếu)"], ("đặt Hi thành (0)", "đặt Lo thành (1000000000)"), "((Hi) - (Lo))"))

Y("day-tang-chat", "de", "Dãy tăng chặt",
  "Dãy tăng chặt khi mỗi số sau lớn hơn số liền trước. In 1 nếu đúng, in 0 nếu không. Dãy một số luôn đúng.",
  "cho biết dãy có tăng chặt hay không", "arr", A,
  "ok = 1\nfor i in range(1, len(a)):\n    if a[i] <= a[i - 1]:\n        ok = 0\nprint(ok)",
  "let ok = 1n; for (let i = 1; i < a.length; i++) if (a[i] <= a[i - 1]) ok = 0n; const out = ok;",
  fold(["nếu (((seen) = (1)) và ((So) < ((pre) + (1)))) thì", "    đặt ok thành (0)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt ok thành (1)", "đặt pre thành (0)", "đặt seen thành (0)"), "ok"))

Y("day-khong-giam", "de", "Dãy không giảm",
  "Dãy không giảm khi mỗi số sau không nhỏ hơn số liền trước. In 1 nếu đúng, in 0 nếu không.",
  "cho biết dãy có không giảm hay không", "arr", A,
  "ok = 1\nfor i in range(1, len(a)):\n    if a[i] < a[i - 1]:\n        ok = 0\nprint(ok)",
  "let ok = 1n; for (let i = 1; i < a.length; i++) if (a[i] < a[i - 1]) ok = 0n; const out = ok;",
  fold(["nếu (((seen) = (1)) và ((So) < (pre))) thì", "    đặt ok thành (0)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt ok thành (1)", "đặt pre thành (0)", "đặt seen thành (0)"), "ok"))

Y("dem-cap-tang-ke", "de", "Cặp tăng kề nhau",
  "Đếm số vị trí mà số sau lớn hơn số liền trước.",
  "đếm số cặp kề tăng", "arr", A,
  "print(sum(a[i] > a[i - 1] for i in range(1, len(a))))",
  "let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] > a[i - 1]) c++; const out = c;",
  fold(["nếu (((seen) = (1)) và ((So) > (pre))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("dem-cap-giam-ke", "de", "Cặp giảm kề nhau",
  "Đếm số vị trí mà số sau nhỏ hơn số liền trước.",
  "đếm số cặp kề giảm", "arr", A,
  "print(sum(a[i] < a[i - 1] for i in range(1, len(a))))",
  "let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] < a[i - 1]) c++; const out = c;",
  fold(["nếu (((seen) = (1)) và ((So) < (pre))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("dem-cap-bang-ke", "de", "Cặp bằng kề nhau",
  "Đếm số vị trí mà hai số liền nhau bằng nhau.",
  "đếm số cặp kề bằng nhau", "arr", A,
  "print(sum(a[i] == a[i - 1] for i in range(1, len(a))))",
  "let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] === a[i - 1]) c++; const out = c;",
  fold(["nếu (((seen) = (1)) và ((So) = (pre))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("doan-bang-dai-nhat", "tb", "Đoạn bằng dài nhất",
  "Một đoạn bằng là nhiều số giống nhau đứng liền. Tìm độ dài đoạn bằng dài nhất.",
  "cho biết độ dài đoạn bằng dài nhất", "arr", A,
  "best = cur = 1\nfor i in range(1, len(a)):\n    cur = cur + 1 if a[i] == a[i - 1] else 1\n    if cur > best:\n        best = cur\nprint(best)",
  "let best = 1n; let cur = 1n; for (let i = 1; i < a.length; i++) { cur = a[i] === a[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;",
  fold(["nếu (((seen) = (1)) và ((So) = (pre))) thì", "    thay đổi cur một lượng (1)", "(hết nếu)", "nếu (((seen) = (1)) và (không ((So) = (pre)))) thì", "    đặt cur thành (1)", "(hết nếu)", "nếu ((cur) > (best)) thì", "    đặt best thành (cur)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt best thành (1)", "đặt cur thành (1)", "đặt pre thành (0)", "đặt seen thành (0)"), "best"))

Y("dem-doan-bang", "tb", "Đếm đoạn bằng",
  "Mỗi cụm số giống nhau đứng liền được tính là một đoạn. Đếm số đoạn.",
  "đếm số đoạn bằng nhau", "arr", A,
  "c = 1\nfor i in range(1, len(a)):\n    if a[i] != a[i - 1]:\n        c += 1\nprint(c)",
  "let c = 1n; for (let i = 1; i < a.length; i++) if (a[i] !== a[i - 1]) c++; const out = c;",
  fold(["nếu (((seen) = (1)) và (không ((So) = (pre)))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (1)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("tong-lech-ke", "tb", "Tổng lệch kề",
  "Với mỗi cặp số liền nhau, lấy số lớn hơn trừ số nhỏ hơn, rồi cộng các hiệu đó.",
  "tính tổng độ lệch của các cặp kề", "arr", ABIG,
  "s = 0\nfor i in range(1, len(a)):\n    s += a[i] - a[i - 1] if a[i] > a[i - 1] else a[i - 1] - a[i]\nprint(s)",
  "let s = 0n; for (let i = 1; i < a.length; i++) s += a[i] > a[i - 1] ? a[i] - a[i - 1] : a[i - 1] - a[i]; const out = s;",
  fold(["nếu (((seen) = (1)) và ((So) > (pre))) thì", "    thay đổi Tong một lượng ((So) - (pre))", "(hết nếu)", "nếu (((seen) = (1)) và ((pre) > (So))) thì", "    thay đổi Tong một lượng ((pre) - (So))", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("loi-ban-ve", "tb", "Lời bán vé",
  "Giá vé từng ngày là các số trong dãy. Mua một ngày và bán một ngày sau đó. Lời là giá bán trừ giá mua. Nếu không có lời thì in 0.",
  "tính lời lớn nhất", "arr", A,
  "best = 0\nlow = a[0]\nfor x in a[1:]:\n    if x > low and x - low > best:\n        best = x - low\n    if x < low:\n        low = x\nprint(best)",
  "let best = 0n; let low = a[0]; for (let i = 1; i < a.length; i++) { const x = a[i]; if (x > low && x - low > best) best = x - low; if (x < low) low = x; } const out = best;",
  fold(["nếu (((seen) = (1)) và ((So) > (low)) và (((So) - (low)) > (best))) thì", "    đặt best thành ((So) - (low))", "(hết nếu)", "nếu (((seen) = (0)) hoặc ((So) < (low))) thì", "    đặt low thành (So)", "(hết nếu)", "đặt seen thành (1)"], ("đặt best thành (0)", "đặt low thành (0)", "đặt seen thành (0)"), "best"))

Y("ky-luc-cao", "tb", "Kỷ lục cao",
  "Đi từ trái sang phải. Mỗi lần gặp số lớn hơn mọi số đứng trước thì tính một kỷ lục. Số đầu tiên luôn là kỷ lục.",
  "đếm số kỷ lục", "arr", A,
  "best = -1\nc = 0\nfor x in a:\n    if x > best:\n        c += 1\n        best = x\nprint(c)",
  "let best = -1n; let c = 0n; for (const x of a) if (x > best) { c++; best = x; } const out = c;",
  fold(["nếu ((So) > (best)) thì", "    thay đổi Tong một lượng (1)", "    đặt best thành (So)", "(hết nếu)"], ("đặt Tong thành (0)", "đặt best thành (0)")))

Y("co-so-trung", "de", "Có số trùng",
  "In 1 nếu có ít nhất một số xuất hiện từ hai lần, in 0 nếu mọi số đều khác nhau.",
  "cho biết dãy có số bị trùng hay không", "arr", AS,
  "print(1 if len(a) != len(set(a)) else 0)",
  "const seen = new Set(); let ok = 0n; for (const x of a) { const t = String(x); if (seen.has(t)) ok = 1n; seen.add(t); } const out = ok;",
  fold(["nếu ((So) = (pre)) thì", "    đặt ok thành (1)", "(hết nếu)", "đặt pre thành (So)"], ("đặt ok thành (0)", "đặt pre thành (0)"), "ok"))

Y("dem-so-khac-nhau", "tb", "Đếm số khác nhau",
  "Đếm có bao nhiêu giá trị khác nhau trong dãy.",
  "đếm số giá trị khác nhau", "arr", AS,
  "print(len(set(a)))",
  "const seen = new Set(a.map((x) => String(x))); const out = BigInt(seen.size);",
  fold(["thay đổi Tong một lượng (1)"]))

Y("gia-tri-xuat-hien-nhieu", "tb", "Giá trị xuất hiện nhiều",
  "Chọn số xuất hiện nhiều lần nhất. Nếu nhiều số cùng số lần thì chọn số nhỏ hơn.",
  "cho biết số xuất hiện nhiều nhất", "arr", AS,
  "from collections import Counter\ncnt = Counter(a)\nbest = None\nfreq = 0\nfor x, f in cnt.items():\n    if f > freq or (f == freq and (best is None or x < best)):\n        best = x\n        freq = f\nprint(best)",
  "const cnt = new Map(); for (const x of a) cnt.set(String(x), (cnt.get(String(x)) ?? 0n) + 1n); let best = a[0]; let freq = 0n; for (const x of a) { const f = cnt.get(String(x)) ?? 0n; if (f > freq || (f === freq && x < best)) { freq = f; best = x; } } const out = best;",
  nap(
"đặt best thành (mục (1) của [A])",
"đặt freq thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt dem thành (0)",
".đặt j thành (1)",
".lặp lại (n) lần",
"..nếu ((mục (j) của [A]) = (mục (i) của [A])) thì",
"...thay đổi dem một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".nếu ((dem) > (freq)) thì",
"..đặt freq thành (dem)",
"..đặt best thành (mục (i) của [A])",
".(hết nếu)",
".nếu (((dem) = (freq)) và ((mục (i) của [A]) < (best))) thì",
"..đặt best thành (mục (i) của [A])",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (best)"))

Y("so-lan-nhieu-nhat", "tb", "Số lần nhiều nhất",
  "Tìm số lần xuất hiện lớn nhất của một giá trị trong dãy.",
  "cho biết số lần xuất hiện nhiều nhất", "arr", AS,
  "from collections import Counter\nprint(max(Counter(a).values()))",
  "const cnt = new Map(); let best = 0n; for (const x of a) { const f = (cnt.get(String(x)) ?? 0n) + 1n; cnt.set(String(x), f); if (f > best) best = f; } const out = best;",
  nap(
"đặt freq thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt dem thành (0)",
".đặt j thành (1)",
".lặp lại (n) lần",
"..nếu ((mục (j) của [A]) = (mục (i) của [A])) thì",
"...thay đổi dem một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".nếu ((dem) > (freq)) thì",
"..đặt freq thành (dem)",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (freq)"))

Y("tong-binh-moi-so", "tb", "Tổng bình mỗi số",
  "Bình phương từng số trong dãy rồi cộng lại.",
  "tính tổng bình phương các số", "arr", ("arr", 1, 400, 0, 1000),
  "print(sum(x * x for x in a))",
  "let s = 0n; for (const x of a) s += x * x; const out = s;",
  fold(["thay đổi Tong một lượng ((So) * (So))"]))

Y("tich-khac-khong", "tb", "Tích khác không",
  "Nhân mọi số khác 0 trong dãy. Nếu mọi số đều là 0 thì in 0.",
  "tính tích các số khác 0", "arr", AS,
  "p = 1\nseen = 0\nfor x in a:\n    if x:\n        p *= x\n        seen = 1\nprint(p if seen else 0)",
  "let p = 1n; let seen = 0n; for (const x of a) if (x !== 0n) { p *= x; seen = 1n; } const out = seen ? p : 0n;",
  fold(["nếu không ((So) = (0)) thì", "    đặt p thành ((p) * (So))", "    đặt seen thành (1)", "(hết nếu)"], ("đặt p thành (1)", "đặt seen thành (0)"), "((seen) * (p))"))

Y("vi-tri-dau-tien", "de", "Vị trí đầu tiên",
  "Tìm vị trí đầu tiên, tính từ 1, của số k. Nếu không có thì in 0. Nếu k lớn hơn n thì vẫn tìm theo giá trị, không phải theo vị trí.",
  "cho biết vị trí đầu tiên của k", "arrk", K,
  "ans = 0\nfor i, x in enumerate(a):\n    if x == k:\n        ans = i + 1\n        break\nprint(ans)",
  "let ans = 0n; for (let i = 0; i < a.length; i++) if (a[i] === k) { ans = BigInt(i + 1); break; } const out = ans;",
  fold(["nếu (((So) = (k)) và ((ans) = (0))) thì", "    đặt ans thành (i)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt ans thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"), "ans"))

Y("vi-tri-cuoi-cung", "de", "Vị trí cuối cùng",
  "Tìm vị trí cuối cùng, tính từ 1, của số k. Nếu không có thì in 0.",
  "cho biết vị trí cuối cùng của k", "arrk", K,
  "ans = 0\nfor i, x in enumerate(a):\n    if x == k:\n        ans = i + 1\nprint(ans)",
  "let ans = 0n; for (let i = 0; i < a.length; i++) if (a[i] === k) ans = BigInt(i + 1); const out = ans;",
  fold(["nếu ((So) = (k)) thì", "    đặt ans thành (i)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt ans thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"), "ans"))

Y("phan-tu-thu-k", "de", "Phần tử thứ k",
  "Lấy số đứng ở vị trí k, tính từ 1. Nếu k lớn hơn số phần tử thì in 0.",
  "cho biết phần tử thứ k", "arrk", K,
  "print(a[k - 1] if 1 <= k <= len(a) else 0)",
  "const out = k >= 1n && k <= BigInt(a.length) ? a[Number(k) - 1] : 0n;",
  fold(["nếu ((i) = (k)) thì", "    đặt ans thành (So)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt ans thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"), "ans"))

Y("dem-lon-hon-k", "de", "Đếm lớn hơn k",
  "Đếm số phần tử lớn hơn k.",
  "đếm số phần tử lớn hơn k", "arrk", K,
  "print(sum(x > k for x in a))",
  "let c = 0n; for (const x of a) if (x > k) c++; const out = c;",
  fold(["nếu ((So) > (k)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"], ("đặt Tong thành (0)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)")))

Y("dem-bang-k", "de", "Đếm bằng k",
  "Đếm số phần tử bằng k.",
  "đếm số phần tử bằng k", "arrk", K,
  "print(sum(x == k for x in a))",
  "let c = 0n; for (const x of a) if (x === k) c++; const out = c;",
  fold(["nếu ((So) = (k)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"], ("đặt Tong thành (0)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)")))

Y("dem-chia-het-k", "tb", "Đếm chia hết cho k",
  "Đếm số phần tử chia hết cho k. Nếu k bằng 0 thì in 0.",
  "đếm số phần tử chia hết cho k", "arrk", K,
  "print(0 if k == 0 else sum(x % k == 0 for x in a))",
  "let c = 0n; if (k !== 0n) for (const x of a) if (x % k === 0n) c++; const out = c;",
  fold(["nếu (((k) > (0)) và (((So) chia lấy dư (k)) = (0))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"], ("đặt Tong thành (0)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)")))

Y("so-lon-thu-hai", "tb", "Số lớn thứ hai",
  "Tìm số lớn thứ hai trong các giá trị khác số lớn nhất. Nếu mọi số bằng nhau thì in 0.",
  "cho biết số lớn thứ hai", "arr", A,
  "best = second = None\nfor x in a:\n    if best is None or x > best:\n        second = best\n        best = x\n    elif x != best and (second is None or x > second):\n        second = x\nprint(0 if second is None else second)",
  "let best = -1n; let second = -1n; for (const x of a) { if (x > best) { second = best; best = x; } else if (x !== best && x > second) second = x; } const out = second < 0n ? 0n : second;",
  fold(["nếu ((So) > (best)) thì", "    đặt second thành (best)", "    đặt best thành (So)", "(hết nếu)", "nếu (((So) < (best)) và ((So) > (second))) thì", "    đặt second thành (So)", "(hết nếu)"], ("đặt best thành (0)", "đặt second thành (0)"), "second"))

Y("so-nho-thu-hai", "tb", "Số nhỏ thứ hai",
  "Tìm số nhỏ thứ hai trong các giá trị khác số nhỏ nhất. Nếu mọi số bằng nhau thì in 0.",
  "cho biết số nhỏ thứ hai", "arr", A,
  "best = second = None\nfor x in a:\n    if best is None or x < best:\n        second = best\n        best = x\n    elif x != best and (second is None or x < second):\n        second = x\nprint(0 if second is None else second)",
  "let best = -1n; let second = -1n; let started = false; for (const x of a) { if (!started || x < best) { second = best; best = x; started = true; } else if (x !== best && (second < 0n || x < second)) second = x; } const out = second < 0n ? 0n : second;",
  fold(["đặt moi thành (0)", "nếu ((seen) = (0)) thì", "    đặt best thành (So)", "    đặt seen thành (1)", "    đặt moi thành (1)", "(hết nếu)", "nếu (((moi) = (0)) và ((So) < (best))) thì", "    đặt second thành (best)", "    đặt best thành (So)", "    đặt has2 thành (1)", "    đặt kq thành (second)", "    đặt moi thành (1)", "(hết nếu)", "nếu (((moi) = (0)) và ((So) > (best)) và (((has2) = (0)) hoặc ((So) < (second)))) thì", "    đặt second thành (So)", "    đặt has2 thành (1)", "    đặt kq thành (second)", "(hết nếu)"], ("đặt best thành (0)", "đặt second thành (0)", "đặt seen thành (0)", "đặt has2 thành (0)", "đặt kq thành (0)"), "kq"))

Y("tong-hai-so-lon", "tb", "Tổng hai số lớn",
  "Cộng hai số lớn nhất trong dãy, tính cả khi chúng bằng nhau và đứng ở hai vị trí. Dãy có ít nhất một số. Nếu chỉ có một số thì in chính số đó.",
  "tính tổng hai số lớn nhất", "arr", A,
  "b = s = None\nfor x in a:\n    if b is None or x >= b:\n        s = b\n        b = x\n    elif s is None or x > s:\n        s = x\nprint(b if s is None else b + s)",
  "let b = -1n; let s = -1n; for (const x of a) { if (b < 0n || x >= b) { s = b; b = x; } else if (s < 0n || x > s) s = x; } const out = s < 0n ? b : b + s;",
  fold(["nếu (((seenb) = (0)) hoặc ((So) >= (b))) thì", "    nếu ((seenb) = (1)) thì", "        đặt s thành (b)", "        đặt seens thành (1)", "    (hết nếu)", "    đặt b thành (So)", "    đặt seenb thành (1)", "(hết nếu)", "nếu (((So) < (b)) và (((seens) = (0)) hoặc ((So) > (s)))) thì", "    đặt s thành (So)", "    đặt seens thành (1)", "(hết nếu)", "đặt kq thành (b)", "nếu ((seens) = (1)) thì", "    đặt kq thành ((b) + (s))", "(hết nếu)"], ("đặt b thành (0)", "đặt s thành (0)", "đặt seenb thành (0)", "đặt seens thành (0)", "đặt kq thành (0)"), "kq"))

Y("tich-hai-so-lon", "tb", "Tích hai số lớn",
  "Nhân hai số lớn nhất ở hai vị trí khác nhau. Nếu dãy chỉ có một số thì in 0.",
  "tính tích hai số lớn nhất", "arr", A,
  "b = s = None\nfor x in a:\n    if b is None or x >= b:\n        s = b\n        b = x\n    elif s is None or x > s:\n        s = x\nprint(0 if s is None else b * s)",
  "let b = -1n; let s = -1n; for (const x of a) { if (b < 0n || x >= b) { s = b; b = x; } else if (s < 0n || x > s) s = x; } const out = s < 0n ? 0n : b * s;",
  fold(["nếu (((seenb) = (0)) hoặc ((So) >= (b))) thì", "    nếu ((seenb) = (1)) thì", "        đặt s thành (b)", "        đặt seens thành (1)", "    (hết nếu)", "    đặt b thành (So)", "    đặt seenb thành (1)", "(hết nếu)", "nếu (((So) < (b)) và (((seens) = (0)) hoặc ((So) > (s)))) thì", "    đặt s thành (So)", "    đặt seens thành (1)", "(hết nếu)", "đặt kq thành (0)", "nếu ((seens) = (1)) thì", "    đặt kq thành ((b) * (s))", "(hết nếu)"], ("đặt b thành (0)", "đặt s thành (0)", "đặt seenb thành (0)", "đặt seens thành (0)", "đặt kq thành (0)"), "kq"))

Y("tong-vi-tri-le", "de", "Tổng vị trí lẻ",
  "Vị trí tính từ 1. Cộng các số đứng ở vị trí lẻ.",
  "tính tổng các số ở vị trí lẻ", "arr", A,
  "print(sum(x for i, x in enumerate(a, 1) if i % 2 == 1))",
  "let s = 0n; for (let i = 0; i < a.length; i++) if ((i + 1) % 2 === 1) s += a[i]; const out = s;",
  fold(["nếu (((i) chia lấy dư (2)) = (1)) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt Tong thành (0)", "đặt i thành (1)")))

Y("tong-vi-tri-chan", "de", "Tổng vị trí chẵn",
  "Vị trí tính từ 1. Cộng các số đứng ở vị trí chẵn.",
  "tính tổng các số ở vị trí chẵn", "arr", A,
  "print(sum(x for i, x in enumerate(a, 1) if i % 2 == 0))",
  "let s = 0n; for (let i = 0; i < a.length; i++) if ((i + 1) % 2 === 0) s += a[i]; const out = s;",
  fold(["nếu (((i) chia lấy dư (2)) = (0)) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt Tong thành (0)", "đặt i thành (1)")))

Y("trung-binh-nguyen-day", "de", "Trung bình nguyên của dãy",
  "Cộng mọi số rồi chia cho số phần tử, chỉ lấy phần nguyên.",
  "tính phần nguyên của trung bình", "arr", ABIG,
  "print(sum(a) // len(a))",
  "let s = 0n; for (const x of a) s += x; const out = s / BigInt(a.length);",
  fold(["thay đổi Tong một lượng (So)"], ("đặt Tong thành (0)",), "làm tròn xuống ((Tong) / (n))"))

Y("dem-bang-so-lon", "de", "Đếm bằng số lớn",
  "Đếm có bao nhiêu phần tử bằng số lớn nhất của dãy.",
  "đếm số phần tử bằng số lớn nhất", "arr", A,
  "m = max(a)\nprint(sum(x == m for x in a))",
  "let m = a[0]; for (const x of a) if (x > m) m = x; let c = 0n; for (const x of a) if (x === m) c++; const out = c;",
  fold(["đặt moi thành (0)", "nếu (((seen) = (0)) hoặc ((So) > (best))) thì", "    đặt best thành (So)", "    đặt Tong thành (1)", "    đặt seen thành (1)", "    đặt moi thành (1)", "(hết nếu)", "nếu (((moi) = (0)) và ((So) = (best))) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"], ("đặt Tong thành (0)", "đặt best thành (0)", "đặt seen thành (0)")))

Y("tong-bo-so-lon", "tb", "Tổng bỏ số lớn",
  "Cộng mọi số rồi trừ đi một lần số lớn nhất. Nếu có nhiều số lớn nhất thì chỉ bỏ một số.",
  "tính tổng sau khi bỏ một số lớn nhất", "arr", A,
  "print(sum(a) - max(a))",
  "let s = 0n; let m = a[0]; for (const x of a) { s += x; if (x > m) m = x; } const out = s - m;",
  fold(["thay đổi Tong một lượng (So)", "nếu (((seen) = (0)) hoặc ((So) > (best))) thì", "    đặt best thành (So)", "    đặt seen thành (1)", "(hết nếu)"], ("đặt Tong thành (0)", "đặt best thành (0)", "đặt seen thành (0)"), "((Tong) - (best))"))

Y("khoang-cach-hai-dau", "tb", "Khoảng cách hai đầu",
  "Tìm vị trí đầu và vị trí cuối của số lớn nhất, tính từ 1. Khoảng cách là hiệu hai vị trí.",
  "tính khoảng cách giữa hai lần số lớn nhất ở hai đầu", "arr", A,
  "m = max(a)\nlo = a.index(m)\nhi = len(a) - 1 - a[::-1].index(m)\nprint(hi - lo)",
  "let m = a[0]; for (const x of a) if (x > m) m = x; let lo = 0; let hi = 0; for (let i = 0; i < a.length; i++) if (a[i] === m) { lo = i; break; } for (let i = a.length - 1; i >= 0; i--) if (a[i] === m) { hi = i; break; } const out = BigInt(hi - lo);",
  fold(["đặt moi thành (0)", "nếu (((seen) = (0)) hoặc ((So) > (best))) thì", "    đặt best thành (So)", "    đặt lo thành (i)", "    đặt hi thành (i)", "    đặt seen thành (1)", "    đặt moi thành (1)", "(hết nếu)", "nếu (((moi) = (0)) và ((So) = (best))) thì", "    đặt hi thành (i)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt best thành (0)", "đặt lo thành (1)", "đặt hi thành (1)", "đặt seen thành (0)", "đặt i thành (1)"), "((hi) - (lo))"))

Y("day-doi-xung", "de", "Dãy đối xứng",
  "Dãy đối xứng khi đọc từ trái sang phải giống đọc từ phải sang trái. In 1 nếu đúng, in 0 nếu không.",
  "cho biết dãy có đối xứng hay không", "arr", A,
  "print(1 if a == a[::-1] else 0)",
  "let ok = 1n; for (let i = 0; i < a.length; i++) if (a[i] !== a[a.length - 1 - i]) ok = 0n; const out = ok;",
  nap(
"đặt ok thành (1)",
"đặt i thành (1)",
"lặp lại (n) lần",
".nếu (không ((mục (i) của [A]) = (mục (((n) - (i)) + (1)) của [A]))) thì",
"..đặt ok thành (0)",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (ok)"))

Y("tong-doan-trai-phai", "tb", "Tổng đoạn trái phải",
  "L và R là hai chỉ số tính từ 1, L không lớn hơn R. Cộng các số từ vị trí L đến R.",
  "tính tổng đoạn từ L đến R", "arrlr", LR,
  "print(sum(a[l - 1:r]))",
  "let s = 0n; for (let i = Number(l) - 1; i < Number(r); i++) s += a[i]; const out = s;",
  naplr(
"đặt Tong thành (0)",
"đặt i thành (L)",
"lặp lại (((R) - (L)) + (1)) lần",
".thay đổi Tong một lượng (mục (i) của [A])",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (Tong)"))

Y("lon-nhat-doan", "tb", "Lớn nhất một đoạn",
  "Trong đoạn từ vị trí L đến R, tính từ 1, chọn số lớn nhất.",
  "cho biết số lớn nhất của đoạn", "arrlr", LR,
  "print(max(a[l - 1:r]))",
  "let m = a[Number(l) - 1]; for (let i = Number(l) - 1; i < Number(r); i++) if (a[i] > m) m = a[i]; const out = m;",
  naplr(
"đặt best thành (mục (L) của [A])",
"đặt i thành (L)",
"lặp lại (((R) - (L)) + (1)) lần",
".nếu ((mục (i) của [A]) > (best)) thì",
"..đặt best thành (mục (i) của [A])",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (best)"))

Y("diem-can-bang", "nc", "Điểm cân bằng",
  "Vị trí cân bằng, tính từ 1, là chỗ tổng bên trái bằng tổng bên phải. Không tính chính số tại vị trí đó. Nếu có nhiều vị trí thì lấy vị trí nhỏ nhất. Nếu không có thì in 0.",
  "cho biết vị trí cân bằng nhỏ nhất", "arr", A,
  "total = sum(a)\nleft = 0\nans = 0\nfor i, x in enumerate(a):\n    if left == total - left - x:\n        ans = i + 1\n        break\n    left += x\nprint(ans)",
  "let total = 0n; for (const x of a) total += x; let left = 0n; let ans = 0n; for (let i = 0; i < a.length; i++) { if (ans === 0n && left === total - left - a[i]) ans = BigInt(i + 1); left += a[i]; } const out = ans;",
  nap(
"đặt total thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".thay đổi total một lượng (mục (i) của [A])",
".thay đổi i một lượng (1)",
"(hết lặp)",
"đặt left thành (0)",
"đặt ans thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt x thành (mục (i) của [A])",
".nếu (((ans) = (0)) và ((left) = (((total) - (left)) - (x)))) thì",
"..đặt ans thành (i)",
".(hết nếu)",
".thay đổi left một lượng (x)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (ans)"))

Y("so-cap-nghich", "nc", "Số cặp nghịch",
  "Một cặp nghịch là hai vị trí i nhỏ hơn j nhưng số ở i lớn hơn số ở j. Đếm số cặp đó.",
  "đếm số cặp nghịch", "arr", ("arr", 1, 250, 0, 1000),
  "c = 0\nfor i in range(len(a)):\n    for j in range(i + 1, len(a)):\n        if a[i] > a[j]:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j]) c++; const out = c;",
  nap(
"đặt Tong thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt j thành ((i) + (1))",
".lặp lại ((n) - (i)) lần",
"..nếu ((mục (i) của [A]) > (mục (j) của [A])) thì",
"...thay đổi Tong một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (Tong)"))

Y("day-con-dai-nhat", "nc", "Dãy con dài nhất",
  "Dãy con tăng chặt không cần liền nhau. Tìm độ dài dài nhất của một dãy con như vậy.",
  "cho biết độ dài dãy con tăng dài nhất", "arr", ("arr", 1, 200, 0, 1000),
  "dp = [1] * len(a)\nfor i in range(len(a)):\n    for j in range(i):\n        if a[j] < a[i] and dp[j] + 1 > dp[i]:\n            dp[i] = dp[j] + 1\nprint(max(dp))",
  "const dp = a.map(() => 1); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) if (a[j] < a[i] && dp[j] + 1 > dp[i]) dp[i] = dp[j] + 1; let out = 0n; for (const v of dp) if (BigInt(v) > out) out = BigInt(v);",
  "Tạo danh sách [A]\nTạo danh sách [D]\n" + B(
"hỏi [Nhập n] và đợi",
"đặt n thành (trả lời)",
"xóa hết các mục của [A]",
"xóa hết các mục của [D]",
"lặp lại (n) lần",
".hỏi [Nhập số tiếp theo] và đợi",
".thêm (trả lời) vào cuối [A]",
"(hết lặp)",
"đặt best thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt cur thành (1)",
".đặt j thành (1)",
".lặp lại ((i) - (1)) lần",
"..nếu (((mục (j) của [A]) < (mục (i) của [A])) và (((mục (j) của [D]) + (1)) > (cur))) thì",
"...đặt cur thành ((mục (j) của [D]) + (1))",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".thêm (cur) vào cuối [D]",
".nếu ((cur) > (best)) thì",
"..đặt best thành (cur)",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (best)"))

Y("cap-co-tong-k", "nc", "Cặp có tổng k",
  "Đếm số cặp vị trí i nhỏ hơn j mà tổng hai số bằng k.",
  "đếm số cặp có tổng bằng k", "arrk", KS,
  "c = 0\nfor i in range(len(a)):\n    for j in range(i + 1, len(a)):\n        if a[i] + a[j] == k:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] + a[j] === k) c++; const out = c;",
  napk(
"đặt Tong thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt j thành ((i) + (1))",
".lặp lại ((n) - (i)) lần",
"..nếu (((mục (i) của [A]) + (mục (j) của [A])) = (k)) thì",
"...thay đổi Tong một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (Tong)"))

Y("doan-con-tong-k", "nc", "Đoạn con tổng k",
  "Đoạn con là một khúc liền nhau. Đếm số đoạn có tổng bằng k.",
  "đếm số đoạn con có tổng bằng k", "arrk", KS,
  "c = 0\nfor i in range(len(a)):\n    s = 0\n    for j in range(i, len(a)):\n        s += a[j]\n        if s == k:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < a.length; i++) { let s = 0n; for (let j = i; j < a.length; j++) { s += a[j]; if (s === k) c++; } } const out = c;",
  napk(
"đặt Tong thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt s thành (0)",
".đặt j thành (i)",
".lặp lại (((n) - (i)) + (1)) lần",
"..thay đổi s một lượng (mục (j) của [A])",
"..nếu ((s) = (k)) thì",
"...thay đổi Tong một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (Tong)"))

Y("doan-dai-khong-vuot", "nc", "Đoạn dài không vượt",
  "Tìm độ dài dài nhất của một đoạn liền có tổng không vượt quá k. Nếu không có đoạn nào thì in 0.",
  "cho biết độ dài đoạn dài nhất có tổng không quá k", "arrk", K,
  "best = left = s = 0\nfor x in a:\n    s += x\n    while s > k and left < len(a):\n        s -= a[left]\n        left += 1\n    if s <= k and len(a) - 0:\n        best = max(best, len(a) if False else (len(a) - left if False else 0))\nprint(0)",
  "let best = 0n; let left = 0; let s = 0n; for (let i = 0; i < a.length; i++) { s += a[i]; while (s > k && left <= i) { s -= a[left]; left++; } if (s <= k && BigInt(i - left + 1) > best) best = BigInt(i - left + 1); } const out = best;",
  napk(
"đặt best thành (0)",
"đặt left thành (1)",
"đặt s thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".thay đổi s một lượng (mục (i) của [A])",
".lặp lại cho đến khi (((s) <= (k)) hoặc ((left) > (i)))",
"..thay đổi s một lượng ((0) - (mục (left) của [A]))",
"..thay đổi left một lượng (1)",
".(hết lặp)",
".đặt dai thành (((i) - (left)) + (1))",
".nếu (((s) <= (k)) và ((dai) > (best))) thì",
"..đặt best thành (dai)",
".(hết nếu)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (best)"))
# fix the broken python of previous problem
problems[-1]["py"] = """best = left = 0
s = 0
for i, x in enumerate(a):
    s += x
    while s > k and left <= i:
        s -= a[left]
        left += 1
    if s <= k:
        best = max(best, i - left + 1)
print(best)
"""

Y("cua-so-tong-lon", "tb", "Cửa sổ tổng lớn",
  "Cửa sổ là k số liền nhau. Tìm tổng lớn nhất của một cửa sổ. Nếu k lớn hơn số phần tử thì in 0.",
  "tính tổng lớn nhất của k số liền", "arrk", K,
  "print(0 if k > len(a) else max(sum(a[i:i + k]) for i in range(len(a) - k + 1)))",
  "let out = 0n; if (k <= BigInt(a.length) && k >= 1n) { const kk = Number(k); let s = 0n; for (let i = 0; i < kk; i++) s += a[i]; out = s; for (let i = kk; i < a.length; i++) { s += a[i] - a[i - kk]; if (s > out) out = s; } }",
  napk(
"nếu ((k) > (n)) thì",
".nói (0)",
"(hết nếu)",
"nếu không ((k) > (n)) thì",
".đặt s thành (0)",
".đặt i thành (1)",
".lặp lại (k) lần",
"..thay đổi s một lượng (mục (i) của [A])",
"..thay đổi i một lượng (1)",
".(hết lặp)",
".đặt best thành (s)",
".lặp lại ((n) - (k)) lần",
"..thay đổi s một lượng ((mục (i) của [A]) - (mục ((i) - (k)) của [A]))",
"..nếu ((s) > (best)) thì",
"...đặt best thành (s)",
"..(hết nếu)",
"..thay đổi i một lượng (1)",
".(hết lặp)",
".nói (best)",
"(hết nếu)"))

Y("cua-so-tong-nho", "tb", "Cửa sổ tổng nhỏ",
  "Tìm tổng nhỏ nhất của k số liền nhau. Nếu k lớn hơn số phần tử hoặc k bằng 0 thì in 0.",
  "tính tổng nhỏ nhất của k số liền", "arrk", K,
  "print(0 if k > len(a) or k == 0 else min(sum(a[i:i + k]) for i in range(len(a) - k + 1)))",
  "let out = 0n; if (k >= 1n && k <= BigInt(a.length)) { const kk = Number(k); let s = 0n; for (let i = 0; i < kk; i++) s += a[i]; out = s; for (let i = kk; i < a.length; i++) { s += a[i] - a[i - kk]; if (s < out) out = s; } }",
  napk(
"nếu (((k) > (n)) hoặc ((k) = (0))) thì",
".nói (0)",
"(hết nếu)",
"nếu không (((k) > (n)) hoặc ((k) = (0))) thì",
".đặt s thành (0)",
".đặt i thành (1)",
".lặp lại (k) lần",
"..thay đổi s một lượng (mục (i) của [A])",
"..thay đổi i một lượng (1)",
".(hết lặp)",
".đặt best thành (s)",
".lặp lại ((n) - (k)) lần",
"..thay đổi s một lượng ((mục (i) của [A]) - (mục ((i) - (k)) của [A]))",
"..nếu ((s) < (best)) thì",
"...đặt best thành (s)",
"..(hết nếu)",
"..thay đổi i một lượng (1)",
".(hết lặp)",
".nói (best)",
"(hết nếu)"))

Y("vi-tri-tien-to-dat-k", "tb", "Vị trí tiền tố đạt k",
  "Cộng dần từ trái sang. Tìm vị trí đầu tiên, tính từ 1, mà tổng từ đầu dãy đến đó không nhỏ hơn k. Nếu không đạt thì in 0.",
  "cho biết vị trí tiền tố đầu tiên đạt k", "arrk", K,
  "s = 0\nans = 0\nfor i, x in enumerate(a, 1):\n    s += x\n    if s >= k:\n        ans = i\n        break\nprint(ans)",
  "let s = 0n; let ans = 0n; for (let i = 0; i < a.length; i++) { s += a[i]; if (ans === 0n && s >= k) ans = BigInt(i + 1); } const out = ans;",
  fold(["thay đổi Tong một lượng (So)", "nếu (((ans) = (0)) và ((Tong) > ((k) - (1)))) thì", "    đặt ans thành (i)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt Tong thành (0)", "đặt ans thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"), "ans"))

Y("uoc-chung-ca-day", "tb", "Ước chung cả dãy",
  "Tìm ước chung lớn nhất của mọi số trong dãy. Nếu có số 0 thì ước chung là ước chung của các số còn lại.",
  "tính ước chung lớn nhất của cả dãy", "arr", ABIG,
  "g = 0\nfor x in a:\n    y = x\n    while y:\n        g, y = y, g % y\nprint(g)",
  "let g = 0n; for (const x of a) { let y = x; let t = g; while (y) { const r = t % y; t = y; y = r; } g = t; } const out = g;",
  fold(["đặt y thành (So)", "lặp lại cho đến khi ((y) = (0))", "    đặt r thành ((g) chia lấy dư (y))", "    đặt g thành (y)", "    đặt y thành (r)", "(hết lặp)"], ("đặt g thành (0)",), "g"))

Y("uoc-ke-lon-nhat", "tb", "Ước kề lớn nhất",
  "Với hai số liền nhau, nếu số trước khác 0 và số sau chia hết cho số trước thì tính một cặp. Đếm số cặp đó.",
  "đếm số cặp kề mà số sau chia hết cho số trước", "arr", A,
  "c = 0\nfor i in range(1, len(a)):\n    if a[i - 1] != 0 and a[i] % a[i - 1] == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 1; i < a.length; i++) if (a[i - 1] !== 0n && a[i] % a[i - 1] === 0n) c++; const out = c;",
  fold(["nếu (((seen) = (1)) và ((pre) > (0))) thì", "    nếu (((So) chia lấy dư (pre)) = (0)) thì", "        thay đổi Tong một lượng (1)", "    (hết nếu)", "(hết nếu)", "đặt pre thành (So)", "đặt seen thành (1)"], ("đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)")))

Y("dem-nguyen-to-day", "tb", "Đếm nguyên tố trong dãy",
  "Đếm bao nhiêu số trong dãy là số nguyên tố. Số 0 và 1 không phải số nguyên tố.",
  "đếm số nguyên tố trong dãy", "arr", ("arr", 1, 400, 0, 1000),
  "def pr(x):\n    if x < 2:\n        return 0\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            return 0\n        i += 1\n    return 1\nprint(sum(pr(x) for x in a))",
  "const pr = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let s = 0n; for (const x of a) s += pr(x); const out = s;",
  fold(["đặt ok thành (1)", "nếu ((So) < (2)) thì", "    đặt ok thành (0)", "(hết nếu)", "đặt d thành (2)", "lặp lại cho đến khi ((((d) * (d)) > (So)) hoặc ((ok) = (0)))", "    nếu (((So) chia lấy dư (d)) = (0)) thì", "        đặt ok thành (0)", "    (hết nếu)", "    thay đổi d một lượng (1)", "(hết lặp)", "nếu ((ok) = (1)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"]))

Y("so-thieu-nho-nhat", "tb", "Số thiếu nhỏ nhất",
  "Tìm số tự nhiên nhỏ nhất không xuất hiện trong dãy. Số 0 được tính.",
  "cho biết số tự nhiên nhỏ nhất còn thiếu", "arr", AS,
  "s = set(a)\nx = 0\nwhile x in s:\n    x += 1\nprint(x)",
  "const s = new Set(a.map((x) => String(x))); let x = 0n; while (s.has(String(x))) x++; const out = x;",
  nap(
"đặt x thành (0)",
"đặt thieu thành (0)",
"lặp lại cho đến khi ((thieu) = (1))",
".đặt co thành (0)",
".đặt i thành (1)",
".lặp lại (n) lần",
"..nếu ((mục (i) của [A]) = (x)) thì",
"...đặt co thành (1)",
"..(hết nếu)",
"..thay đổi i một lượng (1)",
".(hết lặp)",
".nếu ((co) = (0)) thì",
"..đặt thieu thành (1)",
".(hết nếu)",
".nếu ((co) = (1)) thì",
"..thay đổi x một lượng (1)",
".(hết nếu)",
"(hết lặp)",
"nói (x)"))

Y("khong-lay-hai-o-lien", "nc", "Không lấy hai ô liền",
  "Chọn một số ô trên dãy để tổng các số được chọn là lớn nhất, nhưng không chọn hai ô đứng liền nhau.",
  "tính tổng lớn nhất khi không lấy hai ô liền", "arr", ABIG,
  "p2 = p1 = 0\nfor x in a:\n    p2, p1 = p1, p1 if p1 > p2 + x else p2 + x\nprint(p1)",
  "let p2 = 0n; let p1 = 0n; for (const x of a) { const np = p1 > p2 + x ? p1 : p2 + x; p2 = p1; p1 = np; } const out = p1;",
  fold(["đặt np thành ((p2) + (So))", "nếu ((p1) > (np)) thì", "    đặt np thành (p1)", "(hết nếu)", "đặt p2 thành (p1)", "đặt p1 thành (np)"], ("đặt p1 thành (0)", "đặt p2 thành (0)"), "p1"))

Y("dem-dinh-nho", "tb", "Đếm đỉnh nhỏ",
  "Đỉnh là số lớn hơn cả số liền trước và số liền sau. Hai đầu dãy không phải đỉnh. Đếm số đỉnh.",
  "đếm số đỉnh", "arr", A,
  "c = 0\nfor i in range(1, len(a) - 1):\n    if a[i] > a[i - 1] and a[i] > a[i + 1]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] > a[i - 1] && a[i] > a[i + 1]) c++; const out = c;",
  fold(["nếu ((c) > (1)) thì", "    nếu (((p1) > (p2)) và ((p1) > (So))) thì", "        thay đổi Tong một lượng (1)", "    (hết nếu)", "(hết nếu)", "đặt p2 thành (p1)", "đặt p1 thành (So)", "thay đổi c một lượng (1)"], ("đặt Tong thành (0)", "đặt c thành (0)", "đặt p1 thành (0)", "đặt p2 thành (0)")))

Y("dem-day-nho", "tb", "Đếm đáy nhỏ",
  "Đáy là số nhỏ hơn cả số liền trước và số liền sau. Hai đầu dãy không phải đáy. Đếm số đáy.",
  "đếm số đáy", "arr", A,
  "c = 0\nfor i in range(1, len(a) - 1):\n    if a[i] < a[i - 1] and a[i] < a[i + 1]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] < a[i - 1] && a[i] < a[i + 1]) c++; const out = c;",
  fold(["nếu ((c) > (1)) thì", "    nếu (((p1) < (p2)) và ((p1) < (So))) thì", "        thay đổi Tong một lượng (1)", "    (hết nếu)", "(hết nếu)", "đặt p2 thành (p1)", "đặt p1 thành (So)", "thay đổi c một lượng (1)"], ("đặt Tong thành (0)", "đặt c thành (0)", "đặt p1 thành (0)", "đặt p2 thành (0)")))

Y("tong-dinh", "tb", "Tổng các đỉnh",
  "Cộng các số lớn hơn cả hai số kề. Hai đầu không được cộng.",
  "tính tổng các đỉnh", "arr", A,
  "s = 0\nfor i in range(1, len(a) - 1):\n    if a[i] > a[i - 1] and a[i] > a[i + 1]:\n        s += a[i]\nprint(s)",
  "let s = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] > a[i - 1] && a[i] > a[i + 1]) s += a[i]; const out = s;",
  fold(["nếu ((c) > (1)) thì", "    nếu (((p1) > (p2)) và ((p1) > (So))) thì", "        thay đổi Tong một lượng (p1)", "    (hết nếu)", "(hết nếu)", "đặt p2 thành (p1)", "đặt p1 thành (So)", "thay đổi c một lượng (1)"], ("đặt Tong thành (0)", "đặt c thành (0)", "đặt p1 thành (0)", "đặt p2 thành (0)")))

Y("la-doi-nui", "tb", "Là một đồi núi",
  "Dãy là một đồi nếu nó tăng chặt một đoạn rồi giảm chặt một đoạn, và có ít nhất ba số. In 1 nếu đúng, in 0 nếu không.",
  "cho biết dãy có phải một đồi hay không", "arr", A,
  "ok = 0\nif len(a) >= 3:\n    i = 1\n    while i < len(a) and a[i] > a[i - 1]:\n        i += 1\n    if 1 < i < len(a):\n        while i < len(a) and a[i] < a[i - 1]:\n            i += 1\n        ok = 1 if i == len(a) else 0\nprint(ok)",
  "let ok = 0n; if (a.length >= 3) { let i = 1; while (i < a.length && a[i] > a[i - 1]) i++; if (i > 1 && i < a.length) { while (i < a.length && a[i] < a[i - 1]) i++; if (i === a.length) ok = 1n; } } const out = ok;",
  nap(
"đặt ok thành (0)",
"nếu ((n) >= (3)) thì",
".đặt p thành (2)",
".lặp lại cho đến khi (((p) > (n)) hoặc ((mục (p) của [A]) <= (mục ((p) - (1)) của [A])))",
"..thay đổi p một lượng (1)",
".(hết lặp)",
".nếu (((p) > (2)) và ((p) <= (n))) thì",
"..lặp lại cho đến khi (((p) > (n)) hoặc ((mục (p) của [A]) >= (mục ((p) - (1)) của [A])))",
"...thay đổi p một lượng (1)",
"..(hết lặp)",
"..nếu ((p) = ((n) + (1))) thì",
"...đặt ok thành (1)",
"..(hết nếu)",
".(hết nếu)",
"(hết nếu)",
"nói (ok)"))

Y("tong-ke-lon-nhat", "de", "Tổng kề lớn nhất",
  "Tính tổng lớn nhất của hai số đứng liền nhau.",
  "tính tổng kề lớn nhất", "arr", A,
  "print(max(a[i] + a[i + 1] for i in range(len(a) - 1)) if len(a) > 1 else a[0])",
  "let best = a.length > 1 ? a[0] + a[1] : a[0]; for (let i = 1; i + 1 < a.length; i++) if (a[i] + a[i + 1] > best) best = a[i] + a[i + 1]; const out = best;",
  nap(
"đặt best thành (mục (1) của [A])",
"nếu ((n) > (1)) thì",
".đặt best thành ((mục (1) của [A]) + (mục (2) của [A]))",
".đặt i thành (2)",
".lặp lại ((n) - (2)) lần",
"..đặt s thành ((mục (i) của [A]) + (mục ((i) + (1)) của [A]))",
"..nếu ((s) > (best)) thì",
"...đặt best thành (s)",
"..(hết nếu)",
"..thay đổi i một lượng (1)",
".(hết lặp)",
"(hết nếu)",
"nói (best)"))

Y("tong-ke-nho-nhat", "de", "Tổng kề nhỏ nhất",
  "Tính tổng nhỏ nhất của hai số đứng liền nhau. Dãy một số thì in chính số đó.",
  "tính tổng kề nhỏ nhất", "arr", A,
  "print(min(a[i] + a[i + 1] for i in range(len(a) - 1)) if len(a) > 1 else a[0])",
  "let best = a.length > 1 ? a[0] + a[1] : a[0]; for (let i = 1; i + 1 < a.length; i++) if (a[i] + a[i + 1] < best) best = a[i] + a[i + 1]; const out = best;",
  nap(
"đặt best thành (mục (1) của [A])",
"nếu ((n) > (1)) thì",
".đặt best thành ((mục (1) của [A]) + (mục (2) của [A]))",
".đặt i thành (2)",
".lặp lại ((n) - (2)) lần",
"..đặt s thành ((mục (i) của [A]) + (mục ((i) + (1)) của [A]))",
"..nếu ((s) < (best)) thì",
"...đặt best thành (s)",
"..(hết nếu)",
"..thay đổi i một lượng (1)",
".(hết lặp)",
"(hết nếu)",
"nói (best)"))

Y("trong-so-vi-tri", "tb", "Trọng số vị trí",
  "Mỗi số được nhân với vị trí của nó, vị trí tính từ 1, rồi cộng lại.",
  "tính tổng có trọng số vị trí", "arr", ("arr", 1, 400, 0, 1000),
  "print(sum((i + 1) * x for i, x in enumerate(a)))",
  "let s = 0n; for (let i = 0; i < a.length; i++) s += BigInt(i + 1) * a[i]; const out = s;",
  fold(["thay đổi Tong một lượng ((i) * (So))", "thay đổi i một lượng (1)"], ("đặt Tong thành (0)", "đặt i thành (1)")))

Y("dem-cap-bang-xa", "tb", "Đếm cặp bằng xa",
  "Đếm số cặp vị trí khác nhau có hai số bằng nhau.",
  "đếm số cặp có hai số bằng nhau", "arr", AS,
  "from collections import Counter\nprint(sum(f * (f - 1) // 2 for f in Counter(a).values()))",
  "const cnt = new Map(); for (const x of a) cnt.set(String(x), (cnt.get(String(x)) ?? 0n) + 1n); let s = 0n; for (const f of cnt.values()) s += f * (f - 1n) / 2n; const out = s;",
  nap(
"đặt Tong thành (0)",
"đặt i thành (1)",
"lặp lại (n) lần",
".đặt j thành ((i) + (1))",
".lặp lại ((n) - (i)) lần",
"..nếu ((mục (i) của [A]) = (mục (j) của [A])) thì",
"...thay đổi Tong một lượng (1)",
"..(hết nếu)",
"..thay đổi j một lượng (1)",
".(hết lặp)",
".thay đổi i một lượng (1)",
"(hết lặp)",
"nói (Tong)"))

Y("so-dau-khac-so-cuoi", "de", "Số đầu khác số cuối",
  "In 1 nếu số đầu và số cuối khác nhau, in 0 nếu chúng bằng nhau.",
  "cho biết số đầu và số cuối có khác nhau hay không", "arr", A,
  "print(1 if a[0] != a[-1] else 0)",
  "const out = a[0] !== a[a.length - 1] ? 1n : 0n;",
  fold(["nếu ((seen) = (0)) thì", "    đặt dau thành (So)", "    đặt seen thành (1)", "(hết nếu)", "đặt cuoi thành (So)", "đặt kq thành (0)", "nếu (không ((dau) = (cuoi))) thì", "    đặt kq thành (1)", "(hết nếu)"], ("đặt dau thành (0)", "đặt cuoi thành (0)", "đặt seen thành (0)", "đặt kq thành (0)"), "kq"))

Y("tong-bo-hai-dau", "de", "Tổng bỏ hai đầu",
  "Cộng mọi số rồi bỏ số đầu và số cuối. Nếu dãy có ít hơn ba số thì in 0.",
  "tính tổng sau khi bỏ hai đầu", "arr", A,
  "print(0 if len(a) < 3 else sum(a) - a[0] - a[-1])",
  "let s = 0n; for (const x of a) s += x; const out = a.length < 3 ? 0n : s - a[0] - a[a.length - 1];",
  fold(["thay đổi Tong một lượng (So)", "nếu ((seen) = (0)) thì", "    đặt dau thành (So)", "    đặt seen thành (1)", "(hết nếu)", "đặt cuoi thành (So)", "đặt kq thành (0)", "nếu ((n) > (2)) thì", "    đặt kq thành ((Tong) - ((dau) + (cuoi)))", "(hết nếu)"], ("đặt Tong thành (0)", "đặt dau thành (0)", "đặt cuoi thành (0)", "đặt seen thành (0)", "đặt kq thành (0)"), "kq"))

Y("dem-so-0", "de", "Đếm số không",
  "Đếm trong dãy có bao nhiêu số 0.",
  "đếm số 0", "arr", A, "print(sum(x == 0 for x in a))",
  "let c = 0n; for (const x of a) if (x === 0n) c++; const out = c;",
  fold(["nếu ((So) = (0)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"]))

Y("dem-so-duong", "de", "Đếm số dương",
  "Đếm các số lớn hơn 0. Số 0 không được tính.",
  "đếm số lớn hơn 0", "arr", A, "print(sum(x > 0 for x in a))",
  "let c = 0n; for (const x of a) if (x > 0n) c++; const out = c;",
  fold(["nếu ((So) > (0)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)"]))

Y("tong-sau-k-so", "tb", "Tổng sau k số",
  "Bỏ k số đầu tiên rồi cộng phần còn lại. Nếu k lớn hơn số phần tử thì in 0.",
  "tính tổng phần còn lại sau k số đầu", "arrk", K,
  "print(0 if k >= len(a) else sum(a[k:]))",
  "let s = 0n; const kk = Number(k); if (kk < a.length) for (let i = kk; i < a.length; i++) s += a[i]; const out = s;",
  fold(["nếu ((i) > (k)) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt Tong thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)")))

Y("lon-nhat-sau-vi-tri", "tb", "Lớn nhất sau vị trí",
  "Bỏ k số đầu, tìm số lớn nhất của phần còn lại. Nếu không còn số nào thì in 0.",
  "cho biết số lớn nhất sau k số đầu", "arrk", K,
  "print(0 if k >= len(a) else max(a[k:]))",
  "let m = 0n; let seen = false; const kk = Number(k); if (kk < a.length) { m = a[kk]; seen = true; for (let i = kk; i < a.length; i++) if (a[i] > m) m = a[i]; } const out = seen ? m : 0n;",
  fold(["nếu (((i) > (k)) và ((So) > (best))) thì", "    đặt best thành (So)", "(hết nếu)", "thay đổi i một lượng (1)"], ("đặt best thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"), "best"))
