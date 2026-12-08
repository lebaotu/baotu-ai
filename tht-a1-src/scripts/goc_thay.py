# Thay các bài chỉ đổi hằng số bằng thuật toán khác.
N6 = ("n", 1, 1_000_000)
N5 = ("n", 1, 200_000)
NS = ("n", 1, 100_000)
AB = ("ab", 1, 1_000_000)
ABL = ("ab", 1, 400)
A = ("arr", 1, 80, 0, 50)
AK = ("arrk", 1, 80, 1, 40, 0, 200)
AZ = "abcdefghijklmnopqrstuvwxyz"
S = ("str", 1, 80, AZ)
CH = ("chstr", 1, 80, AZ + " ")
MAT = ("mat", 1, 12, 0, 40)

def so(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "sohoc", diff, title, rule, ask, mode, shape, py, js, sc)

def day(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "dayso", diff, title, rule, ask, mode, shape, py, js, sc)

def xau(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "xau", diff, title, rule, ask, mode, shape, py, js, sc)

def dem(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "demtohop", diff, title, rule, ask, mode, shape, py, js, sc)

def mo(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "mophong", diff, title, rule, ask, mode, shape, py, js, sc)

def tham(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "thamlam", diff, title, rule, ask, mode, shape, py, js, sc)

def hinh(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "hinhluoi", diff, title, rule, ask, mode, shape, py, js, sc)

# sohoc / de — thay dem-chu-so-le
so("tong-chu-dau-cuoi", "de", "Tổng chữ số hai đầu",
   "Lấy chữ số tận cùng bên trái và chữ số tận cùng bên phải của n rồi cộng hai chữ số ấy.",
   "tính tổng chữ số đầu và chữ số cuối của n", "n", N6,
   "s = str(n)\nprint(int(s[0]) + int(s[-1]))",
   "const t = n.toString(); const out = BigInt(t[0]) + BigInt(t[t.length - 1]);",
   B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt s thành (n)",
     "đặt dau thành (chữ thứ (1) của (s))",
     "đặt cuoi thành (chữ thứ (độ dài của (s)) của (s))",
     "nói ((dau) + (cuoi))"))

# dayso / de
day("tong-vuot-truoc", "de", "Tổng vượt số trước",
    "Đi từ số thứ hai. Nếu số đang xét lớn hơn số đứng ngay trước nó thì cộng số đang xét vào tổng. Số đầu không cộng.",
    "tính tổng các số lớn hơn số liền trước", "arr", A,
    "s = 0\nfor i in range(1, len(a)):\n    if a[i] > a[i - 1]:\n        s += a[i]\nprint(s)",
    "let s = 0n; for (let i = 1; i < a.length; i++) if (a[i] > a[i - 1]) s += a[i]; const out = s;",
    "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        "đặt Tong thành (0)", "đặt i thành (2)",
        "lặp lại ((n) - (1)) lần",
        ".nếu ((mục (i) của [A]) > (mục ((i) - (1)) của [A])) thì",
        "..thay đổi Tong một lượng (mục (i) của [A])",
        ".(hết nếu)",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        "nói (Tong)"))

day("vi-tri-bat-giam", "de", "Vị trí bắt đầu giảm",
    "Tìm vị trí đầu tiên, tính từ 1, mà số ở đó nhỏ hơn số đứng ngay trước. Nếu dãy không chỗ nào giảm thì in 0.",
    "cho biết vị trí đầu tiên bị giảm", "arr", A,
    "ans = 0\nfor i in range(1, len(a)):\n    if a[i] < a[i - 1]:\n        ans = i + 1\n        break\nprint(ans)",
    "let ans = 0n; for (let i = 1; i < a.length; i++) { if (a[i] < a[i - 1]) { ans = BigInt(i + 1); break; } } const out = ans;",
    "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        "đặt kq thành (0)", "đặt i thành (2)", "đặt thay thành (0)",
        "lặp lại ((n) - (1)) lần",
        ".nếu (((thay) = (0)) và ((mục (i) của [A]) < (mục ((i) - (1)) của [A]))) thì",
        "..đặt kq thành (i)", "..đặt thay thành (1)",
        ".(hết nếu)",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        "nói (kq)"))

day("dem-xuat-hien-mot", "de", "Đếm số xuất hiện một lần",
    "Trong dãy, đếm những giá trị xuất hiện đúng một lần. Giá trị lặp lại từ hai lần trở lên thì không đếm.",
    "đếm số giá trị xuất hiện đúng một lần", "arr", A,
    "c = 0\nfor x in a:\n    if a.count(x) == 1:\n        c += 1\nprint(c)",
    "let c = 0n; for (const x of a) { let t = 0; for (const y of a) if (y === x) t++; if (t === 1) c++; } const out = c;",
    "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        "đặt Tong thành (0)", "đặt i thành (1)",
        "lặp lại (n) lần",
        ".đặt dem thành (0)", ".đặt j thành (1)",
        ".lặp lại (n) lần",
        "..nếu ((mục (j) của [A]) = (mục (i) của [A])) thì", "...thay đổi dem một lượng (1)", "..(hết nếu)",
        "..thay đổi j một lượng (1)",
        ".(hết lặp)",
        ".nếu ((dem) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        "nói (Tong)"))

day("dem-doi-huong", "de", "Đếm lần đổi hướng",
    "Nhìn ba số liền nhau. Nếu số giữa không bằng hai số bên và hướng đi đổi từ tăng sang giảm hoặc từ giảm sang tăng thì đếm một lần.",
    "đếm số lần dãy đổi hướng", "arr", A,
    "c = 0\nfor i in range(2, len(a)):\n    d1 = a[i - 1] - a[i - 2]\n    d2 = a[i] - a[i - 1]\n    if d1 != 0 and d2 != 0 and ((d1 > 0) != (d2 > 0)):\n        c += 1\nprint(c)",
    "let c = 0n; for (let i = 2; i < a.length; i++) { const d1 = a[i - 1] - a[i - 2]; const d2 = a[i] - a[i - 1]; if (d1 !== 0n && d2 !== 0n && ((d1 > 0n) !== (d2 > 0n))) c++; } const out = c;",
    "Tạo danh sách [A]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa hết các mục của [A]",
        "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
        "đặt Tong thành (0)", "đặt i thành (3)",
        "lặp lại ((n) - (2)) lần",
        ".đặt d1 thành ((mục ((i) - (1)) của [A]) - (mục ((i) - (2)) của [A]))",
        ".đặt d2 thành ((mục (i) của [A]) - (mục ((i) - (1)) của [A]))",
        ".đặt doi thành (0)",
        ".nếu (((d1) > (0)) và ((d2) < (0))) thì", "..đặt doi thành (1)", ".(hết nếu)",
        ".nếu (((d1) < (0)) và ((d2) > (0))) thì", "..đặt doi thành (1)", ".(hết nếu)",
        ".nếu ((doi) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        "nói (Tong)"))

# xau
xau("so-cum-lien", "de", "Số cụm liền",
    "Một cụm là đoạn dài nhất gồm cùng một chữ đứng liền. Đếm có bao nhiêu cụm như thế trong xâu.",
    "đếm số cụm chữ liền giống nhau", "str", S,
    "c = 0\nprev = ''\nfor ch in s:\n    if ch != prev:\n        c += 1\n        prev = ch\nprint(c)",
    "let c = 0n; let prev = ''; for (const ch of s) { if (ch !== prev) { c++; prev = ch; } } const out = c;",
    B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt prev thành []", "đặt i thành (1)",
      "lặp lại (độ dài của (s)) lần",
      ".đặt ch thành (chữ thứ (i) của (s))",
      ".nếu (không ((ch) = (prev))) thì", "..thay đổi Tong một lượng (1)", "..đặt prev thành (ch)", ".(hết nếu)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (Tong)"))

xau("doan-khac-dai", "tb", "Đoạn khác dài nhất",
    "Tìm đoạn con liền nhau dài nhất mà không có chữ nào lặp lại trong đoạn đó. In độ dài đoạn tìm được.",
    "cho biết độ dài đoạn dài nhất không trùng chữ", "str", S,
    "best = 0\nfor i in range(len(s)):\n    seen = set()\n    for j in range(i, len(s)):\n        if s[j] in seen:\n            break\n        seen.add(s[j])\n        if j - i + 1 > best:\n            best = j - i + 1\nprint(best)",
    "let best = 0n; for (let i = 0; i < s.length; i++) { let seen = ''; for (let j = i; j < s.length; j++) { if (seen.includes(s[j])) break; seen += s[j]; const L = BigInt(j - i + 1); if (L > best) best = L; } } const out = best;",
    B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt best thành (0)", "đặt i thành (1)",
      "lặp lại (độ dài của (s)) lần",
      ".đặt seen thành []", ".đặt j thành (i)", ".đặt dung thành (1)",
      ".lặp lại cho đến khi (((j) > (độ dài của (s))) hoặc ((dung) = (0)))",
      "..đặt ch thành (chữ thứ (j) của (s))",
      "..đặt trung thành (0)", "..đặt t thành (1)",
      "..lặp lại (độ dài của (seen)) lần",
      "...nếu ((chữ thứ (t) của (seen)) = (ch)) thì", "....đặt trung thành (1)", "...(hết nếu)",
      "...thay đổi t một lượng (1)",
      "..(hết lặp)",
      "..nếu ((trung) = (1)) thì", "...đặt dung thành (0)", "..(hết nếu)",
      "..nếu ((trung) = (0)) thì",
      "...đặt seen thành (nối (seen) và (ch))",
      "...đặt dai thành (((j) - (i)) + (1))",
      "...nếu ((dai) > (best)) thì", "....đặt best thành (dai)", "...(hết nếu)",
      "..(hết nếu)",
      "..thay đổi j một lượng (1)",
      ".(hết lặp)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (best)"))

xau("tu-chu-kep", "tb", "Từ có chữ kép",
    "Một từ có chữ kép khi có hai chữ giống nhau đứng liền, như aa hoặc bb. Đếm số từ như thế trong câu.",
    "đếm số từ có hai chữ giống nhau liền nhau", "chstr", CH,
    "c = 0\nfor w in s.split():\n    ok = 0\n    for i in range(1, len(w)):\n        if w[i] == w[i - 1]:\n            ok = 1\n    c += ok\nprint(c)",
    "let c = 0n; for (const w of s.split(' ')) { if (!w) continue; let ok = false; for (let i = 1; i < w.length; i++) if (w[i] === w[i - 1]) ok = true; if (ok) c++; } const out = c;",
    B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt kep thành (0)", "đặt prev thành []", "đặt i thành (1)",
      "lặp lại ((độ dài của (s)) + (1)) lần",
      ".đặt ch thành []",
      ".nếu ((i) < ((độ dài của (s)) + (1))) thì", "..đặt ch thành (chữ thứ (i) của (s))", ".(hết nếu)",
      ".nếu (((ch) = [ ]) hoặc ((i) = ((độ dài của (s)) + (1)))) thì",
      "..nếu ((kep) = (1)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
      "..đặt kep thành (0)", "..đặt prev thành []",
      ".(hết nếu)",
      ".nếu (không (((ch) = [ ]) hoặc ((i) = ((độ dài của (s)) + (1))))) thì",
      "..nếu ((ch) = (prev)) thì", "...đặt kep thành (1)", "..(hết nếu)",
      "..đặt prev thành (ch)",
      ".(hết nếu)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (Tong)"))

# demtohop
dem("tong-chu-chan-n", "de", "Tổng các chữ chẵn",
    "Tách từng chữ số của n. Chỉ cộng các chữ số chẵn. Chữ số lẻ bỏ qua. Nếu không có chữ số chẵn thì in 0.",
    "tính tổng các chữ số chẵn của n", "n", N6,
    "s = 0\nx = n\nwhile x:\n    d = x % 10\n    if d % 2 == 0:\n        s += d\n    x //= 10\nprint(s)",
    "let s = 0n; let x = n; while (x > 0n) { const d = x % 10n; if (d % 2n === 0n) s += d; x /= 10n; } const out = s;",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
      "lặp lại cho đến khi ((x) = (0))",
      ".đặt d thành ((x) chia lấy dư (10))",
      ".nếu (((d) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (d)", ".(hết nếu)",
      ".đặt x thành (làm tròn xuống ((x) / (10)))",
      "(hết lặp)", "nói (Tong)"))

dem("dem-chu-khac-n", "de", "Đếm chữ số khác nhau",
    "Xét các chữ số xuất hiện trong n. Mỗi chữ số khác nhau chỉ tính một lần, dù viết nhiều lần.",
    "đếm số chữ số khác nhau của n", "n", N6,
    "print(len(set(str(n))))",
    "const out = BigInt(new Set(n.toString()).size);",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt s thành (n)", "đặt seen thành []", "đặt i thành (1)",
      "lặp lại (độ dài của (s)) lần",
      ".đặt ch thành (chữ thứ (i) của (s))",
      ".đặt co thành (0)", ".đặt t thành (1)",
      ".lặp lại (độ dài của (seen)) lần",
      "..nếu ((chữ thứ (t) của (seen)) = (ch)) thì", "...đặt co thành (1)", "..(hết nếu)",
      "..thay đổi t một lượng (1)",
      ".(hết lặp)",
      ".nếu ((co) = (0)) thì", "..đặt seen thành (nối (seen) và (ch))", ".(hết nếu)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (độ dài của (seen))"))

dem("uoc-le-lon", "tb", "Ước lẻ lớn nhất",
    "Cứ chia hết cho 2 thì chia đôi n. Khi không còn chia hết cho 2, số còn lại chính là ước lẻ lớn nhất.",
    "tìm ước lẻ lớn nhất của n", "n", N6,
    "x = n\nwhile x % 2 == 0:\n    x //= 2\nprint(x)",
    "let x = n; while (x % 2n === 0n) x /= 2n; const out = x;",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt x thành (n)",
      "lặp lại cho đến khi (không (((x) chia lấy dư (2)) = (0)))",
      ".đặt x thành (làm tròn xuống ((x) / (2)))",
      "(hết lặp)", "nói (x)"))

dem("chenh-chu-ke", "tb", "Chênh chữ số kề",
    "Lấy từng cặp chữ số đứng cạnh nhau trong n. Cộng độ chênh của mỗi cặp, là chữ số lớn hơn trừ chữ số nhỏ hơn. Số có một chữ số thì không có cặp nào, kết quả bằng 0.",
    "tính tổng độ chênh các chữ số kề nhau của n", "n", N6,
    "s = 0\ny = n\nprev = y % 10\ny //= 10\nwhile y:\n    d = y % 10\n    s += d - prev if d > prev else prev - d\n    prev = d\n    y //= 10\nprint(s)",
    "let s = 0n; let y = n; let prev = y % 10n; y /= 10n; while (y > 0n) { const d = y % 10n; const diff = d > prev ? d - prev : prev - d; s += diff; prev = d; y /= 10n; } const out = s;",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt y thành (n)",
      "đặt prev thành ((y) chia lấy dư (10))",
      "đặt y thành (làm tròn xuống ((y) / (10)))",
      "đặt Tong thành (0)",
      "lặp lại cho đến khi ((y) = (0))",
      ".đặt d thành ((y) chia lấy dư (10))",
      ".nếu ((d) > (prev)) thì", "..thay đổi Tong một lượng ((d) - (prev))", ".(hết nếu)",
      ".nếu ((prev) > (d)) thì", "..thay đổi Tong một lượng ((prev) - (d))", ".(hết nếu)",
      ".đặt prev thành (d)",
      ".đặt y thành (làm tròn xuống ((y) / (10)))",
      "(hết lặp)", "nói (Tong)"))

dem("so-lon-khong-lap", "tb", "Số lớn không lặp chữ",
    "Tìm số lớn nhất không vượt quá n mà các chữ số đôi một khác nhau. Đi lùi từ n, số nào lặp chữ số thì bỏ qua.",
    "tìm số lớn nhất không vượt quá n và không lặp chữ số", "n", N5,
    "x = n\nwhile x > 0:\n    y = x\n    seen = 0\n    ok = 1\n    while y:\n        d = y % 10\n        if seen & (1 << d):\n            ok = 0\n        seen |= 1 << d\n        y //= 10\n    if ok:\n        break\n    x -= 1\nprint(x)",
    "let x = n; while (x > 0n) { let y = x; let seen = 0n; let ok = 1n; while (y > 0n) { const d = y % 10n; const bit = 1n << d; if ((seen & bit) !== 0n) ok = 0n; seen |= bit; y /= 10n; } if (ok === 1n) break; x--; } const out = x;",
    "Tạo danh sách [D]\n" + B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt x thành (n)", "đặt dung thành (1)",
        "lặp lại cho đến khi (((x) = (0)) hoặc ((dung) = (0)))",
        ".đặt y thành (x)", ".xóa hết các mục của [D]", ".đặt ok thành (1)",
        ".lặp lại cho đến khi ((y) = (0))",
        "..đặt d thành ((y) chia lấy dư (10))",
        "..đặt i thành (1)", "..đặt trung thành (0)",
        "..lặp lại (độ dài của [D]) lần",
        "...nếu ((mục (i) của [D]) = (d)) thì", "....đặt trung thành (1)", "...(hết nếu)",
        "...thay đổi i một lượng (1)",
        "..(hết lặp)",
        "..nếu ((trung) = (1)) thì", "...đặt ok thành (0)", "..(hết nếu)",
        "..thêm (d) vào cuối [D]",
        "..đặt y thành (làm tròn xuống ((y) / (10)))",
        ".(hết lặp)",
        ".nếu ((ok) = (1)) thì", "..đặt dung thành (0)", ".(hết nếu)",
        ".nếu ((ok) = (0)) thì", "..đặt x thành ((x) - (1))", ".(hết nếu)",
        "(hết lặp)",
        "nói (x)"),
)

dem("chu-so-nhieu", "tb", "Chữ số nhiều nhất",
    "Đếm số lần mỗi chữ số từ 0 đến 9 xuất hiện trong n. Chọn chữ số xuất hiện nhiều lần nhất. Nếu hòa thì lấy chữ số nhỏ hơn.",
    "cho biết chữ số xuất hiện nhiều nhất trong n", "n", N6,
    "s = str(n)\nbest = -1\nbd = 0\nfor d in range(10):\n    c = s.count(str(d))\n    if c > best:\n        best = c\n        bd = d\nprint(bd)",
    "const t = n.toString(); let best = -1; let bd = 0n; for (let d = 0; d <= 9; d++) { let c = 0; for (const ch of t) if (ch === String(d)) c++; if (c > best) { best = c; bd = BigInt(d); } } const out = bd;",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt s thành (n)", "đặt best thành (-1)", "đặt bd thành (0)", "đặt d thành (0)",
      "lặp lại (10) lần",
      ".đặt c thành (0)", ".đặt i thành (1)",
      ".lặp lại (độ dài của (s)) lần",
      "..nếu ((chữ thứ (i) của (s)) = (d)) thì", "...thay đổi c một lượng (1)", "..(hết nếu)",
      "..thay đổi i một lượng (1)",
      ".(hết lặp)",
      ".nếu ((c) > (best)) thì", "..đặt best thành (c)", "..đặt bd thành (d)", ".(hết nếu)",
      ".thay đổi d một lượng (1)",
      "(hết lặp)", "nói (bd)"))

dem("tong-chu-vi-le", "tb", "Tổng chữ vị trí lẻ",
    "Đánh số vị trí chữ số từ trái sang, bắt đầu bằng 1. Cộng các chữ số đứng ở vị trí lẻ. Vị trí chẵn không cộng.",
    "tính tổng chữ số ở vị trí lẻ tính từ trái", "n", N6,
    "s = str(n)\nt = 0\nfor i in range(0, len(s), 2):\n    t += int(s[i])\nprint(t)",
    "const t = n.toString(); let s = 0n; for (let i = 0; i < t.length; i += 2) s += BigInt(t[i]); const out = s;",
    B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt s thành (n)", "đặt Tong thành (0)", "đặt i thành (1)",
      "lặp lại (độ dài của (s)) lần",
      ".nếu (((i) chia lấy dư (2)) = (1)) thì", "..thay đổi Tong một lượng (chữ thứ (i) của (s))", ".(hết nếu)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (Tong)"))

# mophong
mo("den-nhay-luot", "de", "Đèn nháy theo lượt",
    "Có a bóng đèn, lúc đầu đều tắt. Lượt t, với t từ 1 đến b, bật hoặc tắt mọi đèn có số chia hết cho t. Đèn đang tắt thì bật, đang bật thì tắt. In số đèn còn bật sau lượt b.",
    "cho biết số đèn còn sáng sau b lượt", "ab", ABL,
    "on = [0] * a\nfor t in range(1, b + 1):\n    x = t\n    while x <= a:\n        on[x - 1] ^= 1\n        x += t\nprint(sum(on))",
    "const on = Array(Number(a)).fill(0); for (let t = 1n; t <= b; t++) { for (let x = t; x <= a; x += t) on[Number(x - 1n)] ^= 1; } const out = BigInt(on.reduce((s, v) => s + v, 0));",
    "Tạo danh sách [Den]\n" + B(
        "hỏi [Nhập số đèn] và đợi", "đặt a thành (trả lời)",
        "hỏi [Nhập số lượt] và đợi", "đặt b thành (trả lời)",
        "đặt Tong thành (0)", "đặt i thành (1)",
        "lặp lại (a) lần",
        ".đặt d thành (0)", ".đặt t thành (1)",
        ".lặp lại (b) lần",
        "..nếu (((i) chia lấy dư (t)) = (0)) thì", "...thay đổi d một lượng (1)", "..(hết nếu)",
        "..thay đổi t một lượng (1)",
        ".(hết lặp)",
        ".nếu (((d) chia lấy dư (2)) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        "nói (Tong)"))

mo("so-ngay-doc-them", "de", "Số ngày đọc thêm",
    "Còn a trang. Ngày đầu đọc b trang, mỗi ngày sau đọc nhiều hơn ngày trước đúng một trang. Đếm số ngày để đọc hết.",
    "cho biết số ngày cần để đọc hết a trang", "ab", AB,
    "left = a\nday = 0\nread = b\nwhile left > 0:\n    left -= read\n    read += 1\n    day += 1\nprint(day)",
    "let left = a; let day = 0n; let read = b; while (left > 0n) { left -= read; read += 1n; day++; } const out = day;",
    B("hỏi [Nhập số trang] và đợi", "đặt a thành (trả lời)",
      "hỏi [Nhập trang ngày đầu] và đợi", "đặt b thành (trả lời)",
      "đặt left thành (a)", "đặt day thành (0)", "đặt read thành (b)",
      "lặp lại cho đến khi ((left) < (1))",
      ".thay đổi left một lượng ((0) - (read))",
      ".thay đổi read một lượng (1)",
      ".thay đổi day một lượng (1)",
      "(hết lặp)", "nói (day)"))

# thamlam
tham("so-cap-cung-gia", "tb", "Số cặp cùng giá",
     "Các món có giá là số từ 1 đến 40. Ghép mỗi hai món cùng giá thành một cặp. Một món chỉ vào một cặp. In số cặp ghép được.",
     "cho biết ghép được bao nhiêu cặp cùng giá", "arr", ("arr", 1, 80, 1, 40),
     "c = 0\nfor v in range(1, 41):\n    c += a.count(v) // 2\nprint(c)",
     "let c = 0n; for (let v = 1n; v <= 40n; v++) { let t = 0n; for (const x of a) if (x === v) t++; c += t / 2n; } const out = c;",
     "Tạo danh sách [A]\n" + B(
         "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
         "xóa hết các mục của [A]",
         "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", "(hết lặp)",
         "đặt Tong thành (0)", "đặt v thành (1)",
         "lặp lại (40) lần",
         ".đặt dem thành (0)", ".đặt i thành (1)",
         ".lặp lại (n) lần",
         "..nếu ((mục (i) của [A]) = (v)) thì", "...thay đổi dem một lượng (1)", "..(hết nếu)",
         "..thay đổi i một lượng (1)",
         ".(hết lặp)",
         ".thay đổi Tong một lượng (làm tròn xuống ((dem) / (2)))",
         ".thay đổi v một lượng (1)",
         "(hết lặp)",
         "nói (Tong)"))

# hinhluoi
hinh("lon-nhat-cheo", "de", "Lớn nhất trên chéo",
     "Trên bảng n dòng m cột, xét các ô có số dòng bằng số cột. Chọn số lớn nhất trong các ô đó.",
     "cho biết số lớn nhất trên đường chéo chính", "mat", MAT,
     "best = 0\nfor i in range(min(n, m)):\n    if g[i][i] > best:\n        best = g[i][i]\nprint(best)",
     "let best = 0n; const t = n < m ? n : m; for (let i = 0; i < t; i++) if (g[i][i] > best) best = g[i][i]; const out = best;",
     "Tạo danh sách [Bang]\n" + B(
         "hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)",
         "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
         "xóa hết các mục của [Bang]",
         "lặp lại ((n) * (m)) lần", ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
         "đặt best thành (0)", "đặt i thành (1)",
         "đặt t thành (n)", "nếu ((m) < (n)) thì", ".đặt t thành (m)", "(hết nếu)",
         "lặp lại (t) lần",
         ".đặt pos thành ((((i) - (1)) * (m)) + (i))",
         ".nếu ((mục (pos) của [Bang]) > (best)) thì", "..đặt best thành (mục (pos) của [Bang])", ".(hết nếu)",
         ".thay đổi i một lượng (1)",
         "(hết lặp)",
         "nói (best)"))
