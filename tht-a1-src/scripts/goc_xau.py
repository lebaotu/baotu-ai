# 64 bài xâu. Kết quả luôn là số tự nhiên.
AZ = "abcdefghijklmnopqrstuvwxyz"
S = ("str", 1, 180, AZ)
S3 = ("str", 1, 400, "abc")
S2 = ("str", 1, 180, "ab")
SP = ("str", 1, 160, AZ)
CH = ("chstr", 1, 100, AZ + " ")
LET = ("letter", 1, 140)
KW = ("kstr", 1, 8, 1, 70, "abc ")
KK = ("kstr", 1, 12, 1, 60, "abc")

def X(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "xau", diff, title, rule, ask, mode, shape, py, js, sc)

def sc_s(init, inner, say="Tong"):
    return B(
        "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
        "đặt i thành (1)", *init,
        "lặp lại (độ dài của (s)) lần",
        ".đặt ch thành (chữ thứ (i) của (s))",
        *inner,
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        f"nói ({say})",
    )

def ma_lines(dots=0, src="ch"):
    p = "." * dots
    return [
        f"{p}đặt ma thành (0)",
        f"{p}đặt j thành (1)",
        f"{p}lặp lại (26) lần",
        f"{p}.nếu (({src}) = (chữ thứ (j) của [abcdefghijklmnopqrstuvwxyz])) thì",
        f"{p}..đặt ma thành (j)",
        f"{p}.(hết nếu)",
        f"{p}.thay đổi j một lượng (1)",
        f"{p}(hết lặp)",
    ]

AM = "((((ch) = [a]) hoặc ((ch) = [e])) hoặc (((ch) = [i]) hoặc (((ch) = [o]) hoặc ((ch) = [u]))))"

X("do-dai-xau", "de", "Độ dài xâu",
  "Xâu chỉ gồm chữ thường. Độ dài là số ký tự của xâu.",
  "cho biết độ dài xâu", "str", S, "print(len(s))",
  "const out = BigInt(s.length);",
  sc_s([], [], "độ dài của (s)"))

X("dem-nguyen-am", "de", "Đếm nguyên âm",
  "Nguyên âm là a, e, i, o, u. Đếm số nguyên âm trong xâu.",
  "đếm số nguyên âm", "str", S,
  "print(sum(ch in 'aeiou' for ch in s))",
  "let c = 0n; for (const ch of s) if ('aeiou'.includes(ch)) c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [f".nếu ({AM}) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

X("dem-phu-am", "de", "Đếm phụ âm",
  "Phụ âm là chữ thường không thuộc a, e, i, o, u. Xâu không có dấu cách. Đếm số phụ âm.",
  "đếm số phụ âm", "str", S,
  "print(sum(ch not in 'aeiou' for ch in s))",
  "let c = 0n; for (const ch of s) if (!'aeiou'.includes(ch)) c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [f".nếu không ({AM}) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

X("dem-dau-cach", "de", "Đếm dấu cách",
  "Câu có thể có dấu cách. Đếm số dấu cách trong câu.",
  "đếm số dấu cách", "chstr", CH,
  "print(sum(ch == ' ' for ch in s))",
  "let c = 0n; for (const ch of s) if (ch === ' ') c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [".nếu ((ch) = [ ]) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

X("dem-so-tu", "de", "Đếm số từ",
  "Từ là cụm chữ liền nhau, cách nhau bởi một dấu cách. Câu không rỗng. Đếm số từ.",
  "đếm số từ trong câu", "chstr", CH,
  "parts = [p for p in s.split(' ') if p]\nprint(len(parts))",
  "const parts = s.split(' ').filter((p) => p.length > 0); const out = BigInt(parts.length);",
  sc_s(["đặt Tong thành (1)"], [".nếu ((ch) = [ ]) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

X("tu-dai-nhat", "de", "Từ dài nhất",
  "Trong câu, tìm độ dài từ dài nhất. Dấu cách không tính vào độ dài từ.",
  "cho biết độ dài từ dài nhất", "chstr", CH,
  "best = cur = 0\nfor ch in s:\n    if ch == ' ':\n        if cur > best:\n            best = cur\n        cur = 0\n    else:\n        cur += 1\nif cur > best:\n    best = cur\nprint(best)",
  "let best = 0n; let cur = 0n; for (const ch of s) { if (ch === ' ') { if (cur > best) best = cur; cur = 0n; } else cur++; } if (cur > best) best = cur; const out = best;",
  sc_s(["đặt best thành (0)", "đặt cur thành (0)"],
       [".nếu ((ch) = [ ]) thì", "..nếu ((cur) > (best)) thì", "...đặt best thành (cur)", "..(hết nếu)", "..đặt cur thành (0)", ".(hết nếu)",
        ".nếu không ((ch) = [ ]) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)"],
       "best"))
problems[-1]["scratch"] = B(
    "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt i thành (1)",
    "đặt best thành (0)", "đặt cur thành (0)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu ((ch) = [ ]) thì", "..nếu ((cur) > (best)) thì", "...đặt best thành (cur)", "..(hết nếu)", "..đặt cur thành (0)", ".(hết nếu)",
    ".nếu không ((ch) = [ ]) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "nếu ((cur) > (best)) thì", ".đặt best thành (cur)", "(hết nếu)", "nói (best)")

X("tu-ngan-nhat", "de", "Từ ngắn nhất",
  "Tìm độ dài từ ngắn nhất trong câu. Câu luôn có ít nhất một chữ.",
  "cho biết độ dài từ ngắn nhất", "chstr", CH,
  "best = len(s) + 1\ncur = 0\nfor ch in s + ' ':\n    if ch == ' ':\n        if cur > 0 and cur < best:\n            best = cur\n        cur = 0\n    else:\n        cur += 1\nprint(best)",
  "let best = BigInt(s.length + 1); let cur = 0n; for (const ch of s + ' ') { if (ch === ' ') { if (cur > 0n && cur < best) best = cur; cur = 0n; } else cur++; } const out = best;",
  B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt best thành ((độ dài của (s)) + (1))",
    "đặt cur thành (0)", "đặt i thành (1)", "lặp lại ((độ dài của (s)) + (1)) lần",
    ".đặt ch thành [ ]", ".nếu ((i) < ((độ dài của (s)) + (1))) thì", "..đặt ch thành (chữ thứ (i) của (s))", ".(hết nếu)",
    ".nếu ((ch) = [ ]) thì", "..nếu (((cur) > (0)) và ((cur) < (best))) thì", "...đặt best thành (cur)", "..(hết nếu)", "..đặt cur thành (0)", ".(hết nếu)",
    ".nếu không ((ch) = [ ]) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (best)"))

X("xau-doi-xung", "de", "Xâu đối xứng",
  "Xâu đối xứng khi đọc xuôi giống đọc ngược. In 1 nếu đúng, in 0 nếu không.",
  "cho biết xâu có đối xứng hay không", "str", S,
  "print(1 if s == s[::-1] else 0)",
  "let ok = 1n; for (let i = 0; i < s.length; i++) if (s[i] !== s[s.length - 1 - i]) ok = 0n; const out = ok;",
  sc_s(["đặt ok thành (1)"], [".nếu (không ((chữ thứ (i) của (s)) = (chữ thứ (((độ dài của (s)) + (1)) - (i)) của (s)))) thì", "..đặt ok thành (0)", ".(hết nếu)"], "ok"))

X("dem-chu-khac-nhau-xau", "de", "Đếm chữ khác nhau",
  "Đếm số chữ cái khác nhau xuất hiện trong xâu. Chữ lặp chỉ tính một lần.",
  "đếm số chữ khác nhau", "str", S,
  "print(len(set(s)))",
  "const out = BigInt(new Set(s).size);",
  sc_s(["đặt Tong thành (0)"], [
      ".đặt j thành (1)", ".đặt moi thành (1)",
      ".lặp lại cho đến khi ((j) = (i))",
      "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt moi thành (0)", "..(hết nếu)",
      "..thay đổi j một lượng (1)",
      ".(hết lặp)",
      ".nếu ((moi) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

X("tan-suat-lon-nhat", "tb", "Tần suất lớn nhất",
  "Tìm số lần xuất hiện nhiều nhất của một chữ trong xâu.",
  "cho biết tần suất lớn nhất", "str", S,
  "best = 0\nfor ch in set(s):\n    f = s.count(ch)\n    if f > best:\n        best = f\nprint(best)",
  "let best = 0n; const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); for (const v of freq.values()) if (v > best) best = v; const out = best;",
  sc_s(["đặt best thành (0)"], [
      ".đặt f thành (0)", ".đặt j thành (1)",
      ".lặp lại (độ dài của (s)) lần",
      "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)",
      "..thay đổi j một lượng (1)",
      ".(hết lặp)",
      ".nếu ((f) > (best)) thì", "..đặt best thành (f)", ".(hết nếu)",
  ], "best"))

X("bat-dau-nguyen-am", "de", "Bắt đầu bằng nguyên âm",
  "In 1 nếu ký tự đầu là nguyên âm, in 0 nếu không.",
  "cho biết xâu có bắt đầu bằng nguyên âm hay không", "str", S,
  "print(1 if s[0] in 'aeiou' else 0)",
  "const out = 'aeiou'.includes(s[0]) ? 1n : 0n;",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt ch thành (chữ thứ (1) của (s))",
    "đặt kq thành (0)", f"nếu ({AM}) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

X("dem-cum-ab", "de", "Đếm cụm a b",
  "Đếm số lần hai chữ liền nhau tạo thành đúng cụm ab. Xâu chỉ gồm a, b, c.",
  "đếm số cụm ab", "str", S3,
  "c = 0\nfor i in range(len(s) - 1):\n    if s[i] == 'a' and s[i + 1] == 'b':\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i + 1 < s.length; i++) if (s[i] === 'a' && s[i + 1] === 'b') c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((((seen) = (1)) và ((pre) = [a])) và ((ch) = [b])) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ]))

X("dem-khac-ke-xau", "de", "Chữ khác kề nhau",
  "Đếm số vị trí mà chữ sau khác chữ liền trước.",
  "đếm số cặp chữ kề khác nhau", "str", S,
  "print(sum(s[i] != s[i - 1] for i in range(1, len(s))))",
  "let c = 0n; for (let i = 1; i < s.length; i++) if (s[i] !== s[i - 1]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và (không ((ch) = (pre)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ]))

X("dem-giong-ke-xau", "de", "Chữ giống kề nhau",
  "Đếm số vị trí mà chữ sau giống chữ liền trước.",
  "đếm số cặp chữ kề giống nhau", "str", S,
  "print(sum(s[i] == s[i - 1] for i in range(1, len(s))))",
  "let c = 0n; for (let i = 1; i < s.length; i++) if (s[i] === s[i - 1]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và ((ch) = (pre))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ]))

X("doan-tang-chu", "tb", "Đoạn chữ tăng",
  "Một đoạn tăng là các chữ đứng liền, mỗi chữ sau đứng sau chữ trước trong bảng chữ cái. Tìm độ dài đoạn tăng dài nhất.",
  "cho biết độ dài đoạn chữ tăng dài nhất", "str", S,
  "best = cur = 1\nfor i in range(1, len(s)):\n    cur = cur + 1 if s[i] > s[i - 1] else 1\n    if cur > best:\n        best = cur\nprint(best)",
  "let best = 1n; let cur = 1n; for (let i = 1; i < s.length; i++) { cur = s[i] > s[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;",
  sc_s(["đặt best thành (1)", "đặt cur thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) = (1)) thì",
      "..nếu ((ch) > (pre)) thì", "...thay đổi cur một lượng (1)", "..(hết nếu)",
      "..nếu không ((ch) > (pre)) thì", "...đặt cur thành (1)", "..(hết nếu)",
      "..nếu ((cur) > (best)) thì", "...đặt best thành (cur)", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "best"))

X("doan-giong-chu", "tb", "Đoạn chữ giống",
  "Đoạn giống là nhiều chữ giống nhau đứng liền. Tìm độ dài đoạn giống dài nhất.",
  "cho biết độ dài đoạn chữ giống dài nhất", "str", S,
  "best = cur = 1\nfor i in range(1, len(s)):\n    cur = cur + 1 if s[i] == s[i - 1] else 1\n    if cur > best:\n        best = cur\nprint(best)",
  "let best = 1n; let cur = 1n; for (let i = 1; i < s.length; i++) { cur = s[i] === s[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;",
  sc_s(["đặt best thành (1)", "đặt cur thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) = (1)) thì",
      "..nếu ((ch) = (pre)) thì", "...thay đổi cur một lượng (1)", "..(hết nếu)",
      "..nếu không ((ch) = (pre)) thì", "...đặt cur thành (1)", "..(hết nếu)",
      "..nếu ((cur) > (best)) thì", "...đặt best thành (cur)", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "best"))

X("dem-doan-chu", "tb", "Đếm đoạn chữ",
  "Mỗi cụm chữ giống nhau đứng liền là một đoạn. Đếm số đoạn.",
  "đếm số đoạn chữ giống nhau", "str", S,
  "c = 1\nfor i in range(1, len(s)):\n    if s[i] != s[i - 1]:\n        c += 1\nprint(c)",
  "let c = 1n; for (let i = 1; i < s.length; i++) if (s[i] !== s[i - 1]) c++; const out = c;",
  sc_s(["đặt Tong thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và (không ((ch) = (pre)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ]))

X("xau-khong-giam", "de", "Xâu không giảm",
  "Xâu không giảm khi mỗi chữ sau không đứng trước chữ liền trước trong bảng chữ cái. In 1 nếu đúng, in 0 nếu không.",
  "cho biết xâu có không giảm hay không", "str", S,
  "ok = 1\nfor i in range(1, len(s)):\n    if s[i] < s[i - 1]:\n        ok = 0\nprint(ok)",
  "let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] < s[i - 1]) ok = 0n; const out = ok;",
  sc_s(["đặt ok thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và ((ch) < (pre))) thì", "..đặt ok thành (0)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "ok"))

X("xau-khong-tang", "de", "Xâu không tăng",
  "Xâu không tăng khi mỗi chữ sau không đứng sau chữ liền trước trong bảng chữ cái. In 1 nếu đúng, in 0 nếu không.",
  "cho biết xâu có không tăng hay không", "str", S,
  "ok = 1\nfor i in range(1, len(s)):\n    if s[i] > s[i - 1]:\n        ok = 0\nprint(ok)",
  "let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] > s[i - 1]) ok = 0n; const out = ok;",
  sc_s(["đặt ok thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và ((ch) > (pre))) thì", "..đặt ok thành (0)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "ok"))

X("sua-ve-chu-dau", "de", "Sửa về chữ đầu",
  "Muốn mọi chữ bằng chữ đầu tiên thì phải sửa những chữ khác chữ đầu. Đếm số chữ cần sửa.",
  "đếm số chữ cần sửa cho bằng chữ đầu", "str", S,
  "print(sum(ch != s[0] for ch in s))",
  "let c = 0n; for (const ch of s) if (ch !== s[0]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt dau thành (chữ thứ (1) của (s))"], [
      ".nếu không ((ch) = (dau)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

X("khoang-cach-chu", "tb", "Khoảng cách một chữ",
  "Dòng một là một chữ. Dòng hai là câu. Nếu chữ đó không có trong câu thì in 0. Nếu có, in khoảng cách từ lần gặp đầu đến lần gặp cuối, không kể chính các vị trí.",
  "tính khoảng cách giữa lần đầu và lần cuối", "letter", LET,
  "first = s.find(ch)\nif first < 0:\n    print(0)\nelse:\n    print(s.rfind(ch) - first)",
  "const first = s.indexOf(ch); const out = first < 0 ? 0n : BigInt(s.lastIndexOf(ch) - first);",
  B("hỏi [Nhập chữ] và đợi", "đặt ch0 thành (trả lời)", "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)",
    "đặt dau thành (0)", "đặt cuoi thành (0)", "đặt thay thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu ((ch) = (ch0)) thì",
    "..nếu ((thay) = (0)) thì", "...đặt dau thành (i)", "...đặt thay thành (1)", "..(hết nếu)",
    "..đặt cuoi thành (i)",
    ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt kq thành (0)", "nếu ((thay) = (1)) thì", ".đặt kq thành ((cuoi) - (dau))", "(hết nếu)", "nói (kq)"))

X("vi-tri-chu-dau", "de", "Vị trí chữ đầu",
  "Tìm vị trí đầu tiên của chữ cho trước, tính từ 1. Nếu không có thì in 0.",
  "cho biết vị trí đầu tiên của chữ", "letter", LET,
  "pos = s.find(ch)\nprint(0 if pos < 0 else pos + 1)",
  "const pos = s.indexOf(ch); const out = pos < 0 ? 0n : BigInt(pos + 1);",
  B("hỏi [Nhập chữ] và đợi", "đặt ch0 thành (trả lời)", "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)",
    "đặt kq thành (0)", "đặt i thành (1)", "đặt thay thành (0)",
    "lặp lại (độ dài của (s)) lần",
    ".nếu (((thay) = (0)) và ((chữ thứ (i) của (s)) = (ch0))) thì", "..đặt kq thành (i)", "..đặt thay thành (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (kq)"))

X("vi-tri-chu-cuoi", "de", "Vị trí chữ cuối",
  "Tìm vị trí cuối cùng của chữ cho trước, tính từ 1. Nếu không có thì in 0.",
  "cho biết vị trí cuối cùng của chữ", "letter", LET,
  "pos = s.rfind(ch)\nprint(0 if pos < 0 else pos + 1)",
  "const pos = s.lastIndexOf(ch); const out = pos < 0 ? 0n : BigInt(pos + 1);",
  B("hỏi [Nhập chữ] và đợi", "đặt ch0 thành (trả lời)", "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)",
    "đặt kq thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".nếu ((chữ thứ (i) của (s)) = (ch0)) thì", "..đặt kq thành (i)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (kq)"))

X("dem-chu-cho-truoc", "de", "Đếm chữ cho trước",
  "Đếm số lần chữ ở dòng một xuất hiện trong câu ở dòng hai.",
  "đếm số lần xuất hiện của chữ cho trước", "letter", LET,
  "print(sum(c == ch for c in s))",
  "let c = 0n; for (const one of s) if (one === ch) c++; const out = c;",
  B("hỏi [Nhập chữ] và đợi", "đặt ch0 thành (trả lời)", "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)",
    "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".nếu ((chữ thứ (i) của (s)) = (ch0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

X("doan-co-hai-mau", "nc", "Đoạn cờ hai màu",
  "Xâu chỉ gồm a, b, c như ba màu cờ. Đếm số đoạn con có đúng hai màu khác nhau.",
  "đếm số đoạn con có đúng hai màu", "str", S3,
  "c = 0\nnlen = len(s)\nfor i in range(nlen):\n    seen = set()\n    for j in range(i, nlen):\n        seen.add(s[j])\n        if len(seen) > 2:\n            break\n        if len(seen) == 2:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < s.length; i++) { const seen = new Set(); for (let j = i; j < s.length; j++) { seen.add(s[j]); if (seen.size > 2) break; if (seen.size === 2) c++; } } const out = c;",
  B(
      "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
      "lặp lại (độ dài của (s)) lần",
      ".đặt ca thành (0)", ".đặt cb thành (0)", ".đặt cc thành (0)", ".đặt j thành (i)",
      ".lặp lại cho đến khi ((j) > (độ dài của (s)))",
      "..đặt ch thành (chữ thứ (j) của (s))",
      "..nếu ((ch) = [a]) thì", "...thay đổi ca một lượng (1)", "..(hết nếu)",
      "..nếu ((ch) = [b]) thì", "...thay đổi cb một lượng (1)", "..(hết nếu)",
      "..nếu ((ch) = [c]) thì", "...thay đổi cc một lượng (1)", "..(hết nếu)",
      "..đặt kind thành (0)",
      "..nếu ((ca) > (0)) thì", "...thay đổi kind một lượng (1)", "..(hết nếu)",
      "..nếu ((cb) > (0)) thì", "...thay đổi kind một lượng (1)", "..(hết nếu)",
      "..nếu ((cc) > (0)) thì", "...thay đổi kind một lượng (1)", "..(hết nếu)",
      "..nếu ((kind) > (2)) thì", "...đặt j thành (độ dài của (s))", "..(hết nếu)",
      "..nếu ((kind) = (2)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
      "..thay đổi j một lượng (1)",
      ".(hết lặp)",
      ".thay đổi i một lượng (1)",
      "(hết lặp)", "nói (Tong)"))
use_story(
    "Lớp xếp một dãy cờ chỉ gồm ba màu a, b và c.",
    "Một đoạn cờ là một dãy ô đứng liền nhau.",
    "Đoạn cần đếm là đoạn có đúng hai màu, không nhiều hơn và không ít hơn.",
    "Khi đoạn đã có quá hai màu thì không xét thêm các ô phía sau của đoạn đó.",
    "Em hãy viết chương trình đếm số đoạn có đúng hai màu.",
)

X("dem-doan-doi-xung-xau", "nc", "Đoạn đối xứng",
  "Đếm mọi đoạn con đọc xuôi giống đọc ngược. Mỗi đoạn một chữ cũng được tính.",
  "đếm số đoạn con đối xứng", "str", SP,
  "nlen = len(s)\nc = 0\nfor cen in range(nlen):\n    lo = hi = cen\n    while lo >= 0 and hi < nlen and s[lo] == s[hi]:\n        c += 1\n        lo -= 1\n        hi += 1\n    lo = cen\n    hi = cen + 1\n    while lo >= 0 and hi < nlen and s[lo] == s[hi]:\n        c += 1\n        lo -= 1\n        hi += 1\nprint(c)",
  "let c = 0n; const nlen = s.length; for (let cen = 0; cen < nlen; cen++) { let lo = cen; let hi = cen; while (lo >= 0 && hi < nlen && s[lo] === s[hi]) { c++; lo--; hi++; } lo = cen; hi = cen + 1; while (lo >= 0 && hi < nlen && s[lo] === s[hi]) { c++; lo--; hi++; } } const out = c;",
  sc_s(["đặt Tong thành (0)"], [".thay đổi Tong một lượng (1)"]))

X("mot-loai-chu", "de", "Một loại chữ",
  "In 1 nếu xâu chỉ có một loại chữ, in 0 nếu có từ hai loại trở lên.",
  "cho biết xâu có một loại chữ hay không", "str", S,
  "print(1 if len(set(s)) == 1 else 0)",
  "const out = new Set(s).size === 1 ? 1n : 0n;",
  sc_s(["đặt ok thành (1)", "đặt dau thành (chữ thứ (1) của (s))"], [
      ".nếu không ((ch) = (dau)) thì", "..đặt ok thành (0)", ".(hết nếu)",
  ], "ok"))

X("do-dai-nen-chu", "tb", "Độ dài nén chữ",
  "Nén mỗi đoạn chữ giống nhau thành một chữ và số lần. Độ dài bản nén bằng tổng, trên mỗi đoạn, của 1 cộng số chữ số của độ dài đoạn.",
  "tính độ dài bản nén", "str", S,
  "i = 0\ntotal = 0\nwhile i < len(s):\n    j = i\n    while j < len(s) and s[j] == s[i]:\n        j += 1\n    run = j - i\n    digits = 1\n    x = run\n    while x >= 10:\n        x //= 10\n        digits += 1\n    total += 1 + digits\n    i = j\nprint(total)",
  "let i = 0; let total = 0n; while (i < s.length) { let j = i; while (j < s.length && s[j] === s[i]) j++; let run = j - i; let digits = 1n; let x = BigInt(run); while (x >= 10n) { x /= 10n; digits++; } total += 1n + digits; i = j; } const out = total;",
  sc_s(["đặt Tong thành (0)", "đặt cur thành (0)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và (không ((ch) = (pre)))) thì", "..thay đổi Tong một lượng (2)", "..đặt cur thành (1)", ".(hết nếu)",
      ".nếu ((seen) = (0)) thì", "..đặt cur thành (1)", ".(hết nếu)",
      ".nếu (((seen) = (1)) và ((ch) = (pre))) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "((Tong) + (2))"))

X("khong-trung-ke", "de", "Không trùng kề",
  "In 1 nếu không có hai chữ giống nhau đứng liền, in 0 nếu có.",
  "cho biết xâu có hai chữ kề giống nhau hay không", "str", S,
  "ok = 1\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]:\n        ok = 0\nprint(ok)",
  "let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] === s[i - 1]) ok = 0n; const out = ok;",
  sc_s(["đặt ok thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) = (1)) và ((ch) = (pre))) thì", "..đặt ok thành (0)", ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "ok"))

X("dem-ba-chu-giong", "tb", "Ba chữ giống",
  "Đếm số cửa sổ ba chữ liền nhau mà cả ba giống nhau.",
  "đếm cửa sổ ba chữ giống nhau", "str", S,
  "c = 0\nfor i in range(len(s) - 2):\n    if s[i] == s[i + 1] == s[i + 2]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] === s[i + 1] && s[i] === s[i + 2]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt p1 thành [ ]", "đặt p2 thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) > (1)) thì", "..nếu (((p1) = (p2)) và ((p2) = (ch))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", ".(hết nếu)",
      ".đặt p1 thành (p2)", ".đặt p2 thành (ch)", ".thay đổi seen một lượng (1)",
  ]))

X("cua-so-ba-khac", "tb", "Cửa sổ ba chữ khác",
  "Đếm số cửa sổ ba chữ liền mà ba chữ đôi một khác nhau.",
  "đếm cửa sổ ba chữ khác nhau", "str", S3,
  "c = 0\nfor i in range(len(s) - 2):\n    if s[i] != s[i + 1] and s[i] != s[i + 2] and s[i + 1] != s[i + 2]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] !== s[i + 1] && s[i] !== s[i + 2] && s[i + 1] !== s[i + 2]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt p1 thành [ ]", "đặt p2 thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) > (1)) thì", "..nếu (((không ((p1) = (p2))) và (không ((p2) = (ch)))) và (không ((p1) = (ch)))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", ".(hết nếu)",
      ".đặt p1 thành (p2)", ".đặt p2 thành (ch)", ".thay đổi seen một lượng (1)",
  ]))

X("cua-so-k-khac", "nc", "Cửa sổ k chữ khác",
  "Dòng một là k. Dòng hai là xâu chữ a, b, c. Đếm số đoạn dài đúng k mà các chữ trong đoạn đôi một khác nhau. Vì chỉ có ba chữ, đoạn dài hơn 3 luôn đếm 0.",
  "đếm cửa sổ dài k gồm các chữ khác nhau", "kstr", KK,
  "c = 0\nnlen = len(s)\nif 1 <= k <= nlen:\n    for i in range(nlen - k + 1):\n        if len(set(s[i:i + k])) == k:\n            c += 1\nprint(c)",
  "let c = 0n; if (k >= 1 && k <= s.length) { for (let i = 0; i + k <= s.length; i++) { const seen = new Set(s.slice(i, i + k)); if (seen.size === k) c++; } } const out = c;",
  B("hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
    "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi (((i) + (k)) > ((độ dài của (s)) + (1)))",
    ".đặt khac thành (1)", ".đặt j thành (i)",
    ".lặp lại (k) lần",
    "..đặt t thành ((j) + (1))",
    "..lặp lại cho đến khi ((t) = ((i) + (k)))",
    "...nếu ((chữ thứ (j) của (s)) = (chữ thứ (t) của (s))) thì", "....đặt khac thành (0)", "...(hết nếu)",
    "...thay đổi t một lượng (1)",
    "..(hết lặp)",
    "..thay đổi j một lượng (1)",
    ".(hết lặp)",
    ".nếu ((khac) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

X("chu-con-thieu", "tb", "Chữ còn thiếu",
  "Bảng chữ cái có 26 chữ. Đếm số chữ chưa xuất hiện trong xâu.",
  "đếm số chữ còn thiếu", "str", S,
  "print(26 - len(set(s)))",
  "const out = 26n - BigInt(new Set(s).size);",
  sc_s(["đặt Tong thành (26)"], [
      ".đặt j thành (1)", ".đặt moi thành (1)",
      ".lặp lại cho đến khi ((j) = (i))",
      "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt moi thành (0)", "..(hết nếu)",
      "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu ((moi) = (1)) thì", "..đặt Tong thành ((Tong) - (1))", ".(hết nếu)",
  ]))

X("du-26-chu", "tb", "Đủ hai mươi sáu chữ",
  "In 1 nếu xâu chứa đủ 26 chữ cái thường, in 0 nếu còn thiếu.",
  "cho biết xâu có đủ 26 chữ hay không", "str", ("str", 1, 200, AZ),
  "print(1 if len(set(s)) == 26 else 0)",
  "const out = new Set(s).size === 26 ? 1n : 0n;",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))", ".đặt j thành (1)", ".đặt moi thành (1)",
    ".lặp lại cho đến khi ((j) = (i))",
    "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt moi thành (0)", "..(hết nếu)",
    "..thay đổi j một lượng (1)", ".(hết lặp)",
    ".nếu ((moi) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt kq thành (0)", "nếu ((Tong) = (26)) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

X("tu-mo-nguyen-am", "tb", "Từ mở nguyên âm",
  "Đếm số từ bắt đầu bằng nguyên âm a, e, i, o hoặc u.",
  "đếm số từ bắt đầu bằng nguyên âm", "chstr", CH,
  "parts = [p for p in s.split(' ') if p]\nprint(sum(p[0] in 'aeiou' for p in parts))",
  "const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if ('aeiou'.includes(p[0])) c++; const out = c;",
  B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt dau từ thành (1)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu (((dau từ) = (1)) và (không ((ch) = [ ]))) thì",
    f"..nếu ({AM}) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    "..đặt dau từ thành (0)",
    ".(hết nếu)",
    ".nếu ((ch) = [ ]) thì", "..đặt dau từ thành (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

X("do-dai-tu-thu-k", "tb", "Độ dài từ thứ k",
  "Dòng một là k. Dòng hai là câu gồm a, b, c và dấu cách. In độ dài từ thứ k, tính từ 1. Nếu không đủ từ thì in 0.",
  "cho biết độ dài từ thứ k", "kstr", KW,
  "parts = [p for p in s.split(' ') if p]\nprint(len(parts[k - 1]) if 1 <= k <= len(parts) else 0)",
  "const parts = s.split(' ').filter((p) => p.length > 0); const out = k >= 1 && k <= parts.length ? BigInt(parts[k - 1].length) : 0n;",
  B("hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)",
    "đặt thu thành (0)", "đặt cur thành (0)", "đặt kq thành (0)", "đặt i thành (1)",
    "lặp lại ((độ dài của (s)) + (1)) lần",
    ".đặt ch thành [ ]", ".nếu ((i) < ((độ dài của (s)) + (1))) thì", "..đặt ch thành (chữ thứ (i) của (s))", ".(hết nếu)",
    ".nếu không ((ch) = [ ]) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)",
    ".nếu (((ch) = [ ]) và ((cur) > (0))) thì", "..thay đổi thu một lượng (1)", "..nếu ((thu) = (k)) thì", "...đặt kq thành (cur)", "..(hết nếu)", "..đặt cur thành (0)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (kq)"))

X("tong-vi-tri-nguyen-am", "tb", "Tổng vị trí nguyên âm",
  "Cộng các vị trí nguyên âm, tính từ 1. Nếu không có nguyên âm thì in 0.",
  "tính tổng vị trí các nguyên âm", "str", S,
  "print(sum(i + 1 for i, ch in enumerate(s) if ch in 'aeiou'))",
  "let c = 0n; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) c += BigInt(i + 1); const out = c;",
  sc_s(["đặt Tong thành (0)"], [f".nếu ({AM}) thì", "..thay đổi Tong một lượng (i)", ".(hết nếu)"]))

X("lech-nguyen-am", "tb", "Lệch nguyên âm",
  "Nếu có ít hơn hai nguyên âm thì in 0. Ngược lại in hiệu vị trí nguyên âm cuối trừ vị trí nguyên âm đầu.",
  "tính khoảng cách hai nguyên âm đầu và cuối", "str", S,
  "pos = [i for i, ch in enumerate(s) if ch in 'aeiou']\nprint(0 if len(pos) < 2 else pos[-1] - pos[0])",
  "const pos = []; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) pos.push(i); const out = pos.length < 2 ? 0n : BigInt(pos[pos.length - 1] - pos[0]);",
  sc_s(["đặt dau thành (0)", "đặt cuoi thành (0)", "đặt dem thành (0)"], [
      f".nếu ({AM}) thì", "..thay đổi dem một lượng (1)", "..nếu ((dem) = (1)) thì", "...đặt dau thành (i)", "..(hết nếu)", "..đặt cuoi thành (i)", ".(hết nếu)",
  ], "((cuoi) - (dau))"))
problems[-1]["scratch"] = B(
    "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt i thành (1)",
    "đặt dau thành (0)", "đặt cuoi thành (0)", "đặt dem thành (0)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    f".nếu ({AM}) thì", "..thay đổi dem một lượng (1)", "..nếu ((dem) = (1)) thì", "...đặt dau thành (i)", "..(hết nếu)", "..đặt cuoi thành (i)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt kq thành (0)", "nếu ((dem) > (1)) thì", ".đặt kq thành ((cuoi) - (dau))", "(hết nếu)", "nói (kq)")

X("dem-chuyen-am", "tb", "Đếm chuyển âm",
  "Đi từ trái sang phải, mỗi lần loại chữ đổi giữa nguyên âm và phụ âm thì đếm một lần. Xâu không có dấu cách.",
  "đếm số lần chuyển giữa nguyên âm và phụ âm", "str", S,
  "c = 0\nfor i in range(1, len(s)):\n    a1 = s[i - 1] in 'aeiou'\n    a2 = s[i] in 'aeiou'\n    if a1 != a2:\n        c += 1\nprint(c)",
  "let c = 0n; const am = 'aeiou'; for (let i = 1; i < s.length; i++) if (am.includes(s[i - 1]) !== am.includes(s[i])) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt pream thành (0)", "đặt seen thành (0)"], [
      f".đặt am thành (0)", f".nếu ({AM}) thì", "..đặt am thành (1)", ".(hết nếu)",
      ".nếu (((seen) = (1)) và (không ((am) = (pream)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt pream thành (am)", ".đặt seen thành (1)",
  ]))

X("ghep-thanh-doi-xung", "tb", "Ghép thành đối xứng",
  "Có thể xếp lại các chữ của xâu thành một xâu đối xứng khi có không quá một chữ xuất hiện lẻ lần. In 1 nếu xếp được, in 0 nếu không.",
  "cho biết có ghép được xâu đối xứng hay không", "str", S,
  "from collections import Counter\nodd = sum(v % 2 for v in Counter(s).values())\nprint(1 if odd <= 1 else 0)",
  "const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let odd = 0n; for (const v of freq.values()) if (v % 2n === 1n) odd++; const out = odd <= 1n ? 1n : 0n;",
  sc_s(["đặt odd thành (0)"], [
      ".đặt f thành (0)", ".đặt j thành (1)",
      ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".đặt j thành (1)", ".đặt dau thành (1)",
      ".lặp lại cho đến khi ((j) = (i))", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt dau thành (0)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu (((dau) = (1)) và (((f) chia lấy dư (2)) = (1))) thì", "..thay đổi odd một lượng (1)", ".(hết nếu)",
  ], "kq"))
problems[-1]["scratch"] = B(
    "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt odd thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))", ".đặt f thành (0)", ".đặt j thành (1)", ".đặt dau thành (1)",
    ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
    ".đặt j thành (1)",
    ".lặp lại cho đến khi ((j) = (i))", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt dau thành (0)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
    ".nếu (((dau) = (1)) và (((f) chia lấy dư (2)) = (1))) thì", "..thay đổi odd một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt kq thành (0)", "nếu ((odd) < (2)) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)")

X("doan-xen-dai", "tb", "Đoạn xen dài",
  "Đoạn xen là đoạn chữ đứng liền mà hai chữ kề nhau luôn khác nhau. Tìm độ dài đoạn xen dài nhất.",
  "cho biết độ dài đoạn xen dài nhất", "str", S,
  "best = cur = 1\nfor i in range(1, len(s)):\n    cur = cur + 1 if s[i] != s[i - 1] else 1\n    if cur > best:\n        best = cur\nprint(best)",
  "let best = 1n; let cur = 1n; for (let i = 1; i < s.length; i++) { cur = s[i] !== s[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;",
  sc_s(["đặt best thành (1)", "đặt cur thành (1)", "đặt pre thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) = (1)) thì",
      "..nếu không ((ch) = (pre)) thì", "...thay đổi cur một lượng (1)", "..(hết nếu)",
      "..nếu ((ch) = (pre)) thì", "...đặt cur thành (1)", "..(hết nếu)",
      "..nếu ((cur) > (best)) thì", "...đặt best thành (cur)", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ], "best"))

X("chu-xuat-hien-mot-lan", "tb", "Chữ xuất hiện một lần",
  "Đếm số chữ cái khác nhau mà mỗi chữ đó xuất hiện đúng một lần.",
  "đếm số chữ xuất hiện đúng một lần", "str", S,
  "from collections import Counter\nprint(sum(v == 1 for v in Counter(s).values()))",
  "const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) if (v === 1n) c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [
      ".đặt f thành (0)", ".đặt j thành (1)",
      ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".đặt j thành (1)", ".đặt dau thành (1)",
      ".lặp lại cho đến khi ((j) = (i))", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...đặt dau thành (0)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu (((dau) = (1)) và ((f) = (1))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

X("chu-chan-lan", "tb", "Chữ chẵn lần",
  "Đếm số chữ cái khác nhau mà số lần xuất hiện là số chẵn.",
  "đếm số chữ xuất hiện chẵn lần", "str", S,
  "from collections import Counter\nprint(sum(v % 2 == 0 for v in Counter(s).values()))",
  "const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) if (v % 2n === 0n) c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [
      ".đặt f thành (0)", ".đặt j thành (1)", ".đặt dau thành (1)",
      ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..nếu ((j) < (i)) thì", "...nếu ((chữ thứ (j) của (s)) = (ch)) thì", "....đặt dau thành (0)", "...(hết nếu)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu (((dau) = (1)) và (((f) chia lấy dư (2)) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

X("cap-chu-giong", "tb", "Cặp chữ giống",
  "Mỗi chữ xuất hiện f lần thì tạo được f nhân (f trừ 1) chia 2 cặp. Cộng số cặp của mọi chữ.",
  "tính tổng số cặp chữ giống nhau", "str", S,
  "from collections import Counter\nprint(sum(v * (v - 1) // 2 for v in Counter(s).values()))",
  "const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) c += v * (v - 1n) / 2n; const out = c;",
  sc_s(["đặt Tong thành (0)"], [
      ".đặt f thành (0)", ".đặt j thành (1)", ".đặt dau thành (1)",
      ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..nếu ((j) < (i)) thì", "...nếu ((chữ thứ (j) của (s)) = (ch)) thì", "....đặt dau thành (0)", "...(hết nếu)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu ((dau) = (1)) thì", "..thay đổi Tong một lượng (làm tròn xuống (((f) * ((f) - (1))) / (2)))", ".(hết nếu)",
  ]))

X("lech-tan-suat", "tb", "Lệch tần suất",
  "Trong các chữ có mặt, lấy số lần nhiều nhất trừ số lần ít nhất.",
  "tính hiệu tần suất lớn nhất và nhỏ nhất", "str", S,
  "from collections import Counter\nvals = list(Counter(s).values())\nprint(max(vals) - min(vals))",
  "const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let hi = 0n; let lo = BigInt(s.length); for (const v of freq.values()) { if (v > hi) hi = v; if (v < lo) lo = v; } const out = hi - lo;",
  sc_s(["đặt hi thành (0)", "đặt lo thành (độ dài của (s))"], [
      ".đặt f thành (0)", ".đặt j thành (1)", ".đặt dau thành (1)",
      ".lặp lại (độ dài của (s)) lần", "..nếu ((chữ thứ (j) của (s)) = (ch)) thì", "...thay đổi f một lượng (1)", "..(hết nếu)", "..nếu ((j) < (i)) thì", "...nếu ((chữ thứ (j) của (s)) = (ch)) thì", "....đặt dau thành (0)", "...(hết nếu)", "..(hết nếu)", "..thay đổi j một lượng (1)", ".(hết lặp)",
      ".nếu ((dau) = (1)) thì", "..nếu ((f) > (hi)) thì", "...đặt hi thành (f)", "..(hết nếu)", "..nếu ((f) < (lo)) thì", "...đặt lo thành (f)", "..(hết nếu)", ".(hết nếu)",
  ], "((hi) - (lo))"))

X("chu-dau-bang-cuoi", "de", "Chữ đầu bằng chữ cuối",
  "In 1 nếu chữ đầu và chữ cuối giống nhau, in 0 nếu khác. Xâu một chữ luôn in 1.",
  "cho biết chữ đầu có bằng chữ cuối hay không", "str", S,
  "print(1 if s[0] == s[-1] else 0)",
  "const out = s[0] === s[s.length - 1] ? 1n : 0n;",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt kq thành (0)",
    "nếu ((chữ thứ (1) của (s)) = (chữ thứ (độ dài của (s)) của (s))) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

X("tu-chan-chu", "tb", "Từ chẵn chữ",
  "Đếm số từ có số chữ chẵn.",
  "đếm số từ có độ dài chẵn", "chstr", CH,
  "parts = [p for p in s.split(' ') if p]\nprint(sum(len(p) % 2 == 0 for p in parts))",
  "const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if (p.length % 2 === 0) c++; const out = c;",
  B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt cur thành (0)", "đặt i thành (1)",
    "lặp lại ((độ dài của (s)) + (1)) lần",
    ".đặt ch thành [ ]", ".nếu ((i) < ((độ dài của (s)) + (1))) thì", "..đặt ch thành (chữ thứ (i) của (s))", ".(hết nếu)",
    ".nếu không ((ch) = [ ]) thì", "..thay đổi cur một lượng (1)", ".(hết nếu)",
    ".nếu (((ch) = [ ]) và ((cur) > (0))) thì", "..nếu (((cur) chia lấy dư (2)) = (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", "..đặt cur thành (0)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

X("tu-doi-xung", "tb", "Từ đối xứng",
  "Đếm số từ đọc xuôi giống đọc ngược.",
  "đếm số từ đối xứng", "chstr", CH,
  "parts = [p for p in s.split(' ') if p]\nprint(sum(p == p[::-1] for p in parts))",
  "const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) { let ok = true; for (let i = 0; i < p.length; i++) if (p[i] !== p[p.length - 1 - i]) ok = false; if (ok) c++; } const out = c;",
  B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "xoá hết các mục của [Tu]", "đặt i thành (1)",
    "lặp lại ((độ dài của (s)) + (1)) lần",
    ".đặt ch thành [ ]", ".nếu ((i) < ((độ dài của (s)) + (1))) thì", "..đặt ch thành (chữ thứ (i) của (s))", ".(hết nếu)",
    ".nếu không ((ch) = [ ]) thì", "..thêm (ch) vào cuối [Tu]", ".(hết nếu)",
    ".nếu (((ch) = [ ]) và ((độ dài của [Tu]) > (0))) thì",
    "..đặt ok thành (1)", "..đặt j thành (1)",
    "..lặp lại (độ dài của [Tu]) lần",
    "...nếu (không ((mục (j) của [Tu]) = (mục (((độ dài của [Tu]) + (1)) - (j)) của [Tu]))) thì", "....đặt ok thành (0)", "...(hết nếu)",
    "...thay đổi j một lượng (1)",
    "..(hết lặp)",
    "..nếu ((ok) = (1)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    "..xoá hết các mục của [Tu]",
    ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

X("vi-tri-am-dau", "de", "Vị trí nguyên âm đầu",
  "Tìm vị trí nguyên âm đầu tiên, tính từ 1. Nếu không có thì in 0.",
  "cho biết vị trí nguyên âm đầu tiên", "str", S,
  "ans = 0\nfor i, ch in enumerate(s):\n    if ch in 'aeiou':\n        ans = i + 1\n        break\nprint(ans)",
  "let ans = 0n; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) { ans = BigInt(i + 1); break; } const out = ans;",
  sc_s(["đặt Tong thành (0)", "đặt thay thành (0)"], [
      f".nếu (((thay) = (0)) và ({AM})) thì", "..đặt Tong thành (i)", "..đặt thay thành (1)", ".(hết nếu)",
  ]))

X("dem-cum-nguyen-am", "tb", "Đếm cụm nguyên âm",
  "Một cụm nguyên âm là một đoạn nguyên âm đứng liền. Đếm số cụm.",
  "đếm số cụm nguyên âm", "str", S,
  "c = 0\nprev = False\nfor ch in s:\n    now = ch in 'aeiou'\n    if now and not prev:\n        c += 1\n    prev = now\nprint(c)",
  "let c = 0n; let prev = false; for (const ch of s) { const now = 'aeiou'.includes(ch); if (now && !prev) c++; prev = now; } const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt prev thành (0)"], [
      f".đặt now thành (0)", f".nếu ({AM}) thì", "..đặt now thành (1)", ".(hết nếu)",
      ".nếu (((now) = (1)) và ((prev) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt prev thành (now)",
  ]))

X("ma-chu-dau", "de", "Mã chữ đầu",
  "Chữ a được tính là 1, chữ b là 2, tiếp tục đến z là 26. In mã của chữ đầu tiên.",
  "cho biết mã chữ đầu", "str", S,
  "print(ord(s[0]) - 96)",
  "const out = BigInt(s.charCodeAt(0) - 96);",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt ch thành (chữ thứ (1) của (s))",
    *ma_lines(0),
    "nói (ma)"))

X("vi-tri-chu-lap", "de", "Vị trí chữ lặp",
  "Đi từ trái sang phải, nhớ các chữ đã gặp. Dừng ở chữ đầu tiên đã từng xuất hiện trước đó. In vị trí đó tính từ 1. Nếu không chữ nào lặp thì in 0.",
  "cho biết vị trí chữ lặp đầu tiên", "str", S,
  "ans = 0\nseen = ''\nfor i, ch in enumerate(s):\n    if ch in seen:\n        ans = i + 1\n        break\n    seen += ch\nprint(ans)",
  "let ans = 0n; let seen = ''; for (let i = 0; i < s.length; i++) { if (seen.includes(s[i])) { ans = BigInt(i + 1); break; } seen += s[i]; } const out = ans;",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
    "đặt Tong thành (0)", "đặt seen thành []", "đặt thay thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".đặt co thành (0)", ".đặt t thành (1)",
    ".lặp lại (độ dài của (seen)) lần",
    "..nếu ((chữ thứ (t) của (seen)) = (ch)) thì", "...đặt co thành (1)", "..(hết nếu)",
    "..thay đổi t một lượng (1)",
    ".(hết lặp)",
    ".nếu (((thay) = (0)) và ((co) = (1))) thì", "..đặt Tong thành (i)", "..đặt thay thành (1)", ".(hết nếu)",
    ".nếu (((thay) = (0)) và ((co) = (0))) thì", "..đặt seen thành (nối (seen) và (ch))", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)",
    "nói (Tong)"))

X("ma-chu-lon", "de", "Mã chữ lớn",
  "Tìm chữ đứng sau cùng trong bảng chữ cái rồi đổi thành mã, a là 1 và z là 26.",
  "cho biết mã chữ lớn nhất", "str", S,
  "print(ord(max(s)) - 96)",
  "let best = s[0]; for (const ch of s) if (ch > best) best = ch; const out = BigInt(best.charCodeAt(0) - 96);",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
    "đặt best thành (chữ thứ (1) của (s))", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu ((ch) > (best)) thì", "..đặt best thành (ch)", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)",
    "đặt ch thành (best)",
    *ma_lines(0),
    "nói (ma)"))

X("ma-chu-nho", "de", "Mã chữ nhỏ",
  "Tìm chữ đứng trước cùng trong bảng chữ cái rồi đổi thành mã, a là 1.",
  "cho biết mã chữ nhỏ nhất", "str", S,
  "print(ord(min(s)) - 96)",
  "let best = s[0]; for (const ch of s) if (ch < best) best = ch; const out = BigInt(best.charCodeAt(0) - 96);",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
    "đặt best thành (chữ thứ (1) của (s))", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu ((ch) < (best)) thì", "..đặt best thành (ch)", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)",
    "đặt ch thành (best)",
    *ma_lines(0),
    "nói (ma)"))

X("tong-ma-chu", "tb", "Tổng mã chữ",
  "Cộng mã của mọi chữ, với a là 1 và z là 26.",
  "tính tổng mã các chữ", "str", S,
  "print(sum(ord(ch) - 96 for ch in s))",
  "let c = 0n; for (const ch of s) c += BigInt(ch.charCodeAt(0) - 96); const out = c;",
  sc_s(["đặt Tong thành (0)"], [
      *ma_lines(1),
      ".thay đổi Tong một lượng (ma)",
  ]))

X("dem-chu-sau-m", "de", "Chữ sau m",
  "Đếm số chữ đứng sau m trong bảng chữ cái, tức là từ n đến z.",
  "đếm số chữ đứng sau m", "str", S,
  "print(sum(ch > 'm' for ch in s))",
  "let c = 0n; for (const ch of s) if (ch > 'm') c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [".nếu ((ch) > [m]) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

X("dem-buoc-dung-mot", "tb", "Bước đúng một",
  "Đếm số cặp chữ liền nhau mà mã hai chữ hơn kém nhau đúng 1.",
  "đếm số cặp kề hơn kém một bậc", "str", S,
  "c = 0\nfor i in range(1, len(s)):\n    d = ord(s[i]) - ord(s[i - 1])\n    if d == 1 or d == -1:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 1; i < s.length; i++) { const d = s.charCodeAt(i) - s.charCodeAt(i - 1); if (d === 1 || d === -1) c++; } const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)"], [
      ".nếu ((seen) = (1)) thì",
      "..đặt d thành ((ch) - (pre))",
      "..nếu (((d) = (1)) hoặc ((pre) = ((ch) + (1)))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ch)", ".đặt seen thành (1)",
  ]))

X("buoc-chu-lon", "tb", "Bước chữ lớn",
  "Với mỗi cặp chữ liền nhau, lấy mã lớn trừ mã nhỏ. In bước lớn nhất. Xâu một chữ thì in 0.",
  "cho biết bước chữ kề lớn nhất", "str", S,
  "best = 0\nfor i in range(1, len(s)):\n    d = abs(ord(s[i]) - ord(s[i - 1]))\n    if d > best:\n        best = d\nprint(best)",
  "let best = 0n; for (let i = 1; i < s.length; i++) { const x = s.charCodeAt(i); const y = s.charCodeAt(i - 1); const d = BigInt(x > y ? x - y : y - x); if (d > best) best = d; } const out = best;",
  sc_s(["đặt best thành (0)", "đặt pre thành (0)", "đặt seen thành (0)"], [
      *ma_lines(1),
      ".nếu ((seen) = (1)) thì",
      "..đặt d thành (0)",
      "..nếu ((ma) > (pre)) thì", "...đặt d thành ((ma) - (pre))", "..(hết nếu)",
      "..nếu ((pre) > (ma)) thì", "...đặt d thành ((pre) - (ma))", "..(hết nếu)",
      "..nếu ((d) > (best)) thì", "...đặt best thành (d)", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ma)",
      ".đặt seen thành (1)",
  ], "best"))

X("tong-buoc-chu", "tb", "Tổng bước chữ",
  "Cộng độ hơn kém mã của mọi cặp chữ liền nhau. Xâu một chữ thì in 0.",
  "tính tổng bước giữa các chữ kề", "str", S,
  "sstep = 0\nfor i in range(1, len(s)):\n    sstep += abs(ord(s[i]) - ord(s[i - 1]))\nprint(sstep)",
  "let sstep = 0n; for (let i = 1; i < s.length; i++) { const x = s.charCodeAt(i); const y = s.charCodeAt(i - 1); sstep += BigInt(x > y ? x - y : y - x); } const out = sstep;",
  sc_s(["đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)"], [
      *ma_lines(1),
      ".nếu ((seen) = (1)) thì",
      "..nếu ((ma) > (pre)) thì", "...thay đổi Tong một lượng ((ma) - (pre))", "..(hết nếu)",
      "..nếu ((pre) > (ma)) thì", "...thay đổi Tong một lượng ((pre) - (ma))", "..(hết nếu)",
      ".(hết nếu)",
      ".đặt pre thành (ma)",
      ".đặt seen thành (1)",
  ]))

X("bo-ba-tang-chu", "tb", "Bộ ba chữ tăng",
  "Đếm số cửa sổ ba chữ liền mà chữ sau lớn hơn chữ trước theo bảng chữ cái.",
  "đếm bộ ba chữ tăng dần", "str", S,
  "c = 0\nfor i in range(len(s) - 2):\n    if s[i] < s[i + 1] < s[i + 2]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] < s[i + 1] && s[i + 1] < s[i + 2]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt p1 thành [ ]", "đặt p2 thành [ ]", "đặt seen thành (0)"], [
      ".nếu ((seen) > (1)) thì", "..nếu (((p1) < (p2)) và ((p2) < (ch))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", ".(hết nếu)",
      ".đặt p1 thành (p2)", ".đặt p2 thành (ch)", ".thay đổi seen một lượng (1)",
  ]))

X("bo-ba-gap-lai", "tb", "Bộ ba gặp lại",
  "Đếm số cửa sổ ba chữ liền mà chữ đầu và chữ cuối giống nhau.",
  "đếm bộ ba có chữ đầu trùng chữ cuối", "str", S,
  "c = 0\nfor i in range(len(s) - 2):\n    if s[i] == s[i + 2]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] === s[i + 2]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt p1 thành [ ]", "đặt p2 thành [ ]", "đặt seen thành (0)"], [
      ".nếu (((seen) > (1)) và ((p1) = (ch))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".đặt p1 thành (p2)", ".đặt p2 thành (ch)", ".thay đổi seen một lượng (1)",
  ]))

X("chi-so-chu-nho", "tb", "Chỉ số chữ nhỏ",
  "Tìm vị trí đầu tiên của chữ nhỏ nhất, tính từ 1.",
  "cho biết vị trí chữ nhỏ nhất đầu tiên", "str", S,
  "best = s[0]\npos = 1\nfor i, ch in enumerate(s):\n    if ch < best:\n        best = ch\n        pos = i + 1\nprint(pos)",
  "let best = s[0]; let pos = 1n; for (let i = 0; i < s.length; i++) if (s[i] < best) { best = s[i]; pos = BigInt(i + 1); } const out = pos;",
  sc_s(["đặt best thành (chữ thứ (1) của (s))", "đặt Tong thành (1)"], [
      ".nếu ((ch) < (best)) thì", "..đặt best thành (ch)", "..đặt Tong thành (i)", ".(hết nếu)",
  ]))

X("cap-guong-chu", "tb", "Cặp gương chữ",
  "Xét từng vị trí với vị trí đối xứng. Đếm số vị trí mà hai chữ giống nhau. Vị trí giữa của xâu lẻ được tính.",
  "đếm số vị trí khớp với vị trí đối xứng", "str", S,
  "print(sum(s[i] == s[-1 - i] for i in range(len(s))))",
  "let c = 0n; for (let i = 0; i < s.length; i++) if (s[i] === s[s.length - 1 - i]) c++; const out = c;",
  sc_s(["đặt Tong thành (0)"], [
      ".nếu ((chữ thứ (i) của (s)) = (chữ thứ (((độ dài của (s)) + (1)) - (i)) của (s))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

X("tien-to-doi-xung", "nc", "Tiền tố đối xứng",
  "Tìm độ dài dài nhất của một đoạn đầu xâu mà đoạn đó đọc xuôi giống đọc ngược. Đoạn một chữ luôn hợp lệ.",
  "cho biết độ dài tiền tố đối xứng dài nhất", "str", SP,
  "best = 1\nfor j in range(len(s)):\n    chunk = s[:j + 1]\n    if chunk == chunk[::-1] and len(chunk) > best:\n        best = len(chunk)\nprint(best)",
  "let best = 1n; for (let j = 0; j < s.length; j++) { let ok = 1n; for (let a = 0; a <= j; a++) if (s[a] !== s[j - a]) ok = 0n; if (ok === 1n && BigInt(j + 1) > best) best = BigInt(j + 1); } const out = best;",
  sc_s(["đặt best thành (1)"], [
      ".đặt ok thành (1)", ".đặt a thành (1)",
      ".lặp lại (i) lần", "..nếu (không ((chữ thứ (a) của (s)) = (chữ thứ (((i) + (1)) - (a)) của (s)))) thì", "...đặt ok thành (0)", "..(hết nếu)", "..thay đổi a một lượng (1)", ".(hết lặp)",
      ".nếu (((ok) = (1)) và ((i) > (best))) thì", "..đặt best thành (i)", ".(hết nếu)",
  ], "best"))

X("phu-am-giua-hai-am", "nc", "Phụ âm giữa hai âm",
  "Nếu có ít hơn hai nguyên âm thì in 0. Ngược lại đếm số phụ âm nằm sau nguyên âm đầu và trước nguyên âm cuối.",
  "đếm phụ âm nằm giữa nguyên âm đầu và cuối", "str", S,
  "pos = [i for i, ch in enumerate(s) if ch in 'aeiou']\nif len(pos) < 2:\n    print(0)\nelse:\n    print(sum(ch not in 'aeiou' for ch in s[pos[0] + 1:pos[-1]]))",
  "const pos = []; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) pos.push(i); let c = 0n; if (pos.length >= 2) { for (let i = pos[0] + 1; i < pos[pos.length - 1]; i++) if (!'aeiou'.includes(s[i])) c++; } const out = c;",
  sc_s(["đặt Tong thành (0)"], [".thay đổi Tong một lượng (0)"]))
problems[-1]["scratch"] = B(
    "hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)",
    "đặt dau thành (0)", "đặt cuoi thành (0)", "đặt dem thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    f".nếu ({AM}) thì", "..thay đổi dem một lượng (1)", "..nếu ((dem) = (1)) thì", "...đặt dau thành (i)", "..(hết nếu)", "..đặt cuoi thành (i)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt Tong thành (0)", "đặt i thành ((dau) + (1))",
    "nếu ((dem) > (1)) thì",
    ".lặp lại cho đến khi ((i) = (cuoi))",
    "..đặt ch thành (chữ thứ (i) của (s))",
    f"..nếu không ({AM}) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    "(hết nếu)", "nói (Tong)")

X("dem-chu-a-dau-tu", "tb", "Từ bắt đầu bằng a",
  "Đếm số từ bắt đầu bằng đúng chữ a.",
  "đếm số từ bắt đầu bằng a", "chstr", CH,
  "parts = [p for p in s.split(' ') if p]\nprint(sum(p[0] == 'a' for p in parts))",
  "const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if (p[0] === 'a') c++; const out = c;",
  B("hỏi [Nhập câu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (0)", "đặt moi thành (1)", "đặt i thành (1)",
    "lặp lại (độ dài của (s)) lần",
    ".đặt ch thành (chữ thứ (i) của (s))",
    ".nếu (((moi) = (1)) và ((ch) = [a])) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".nếu (((moi) = (1)) và (không ((ch) = [ ]))) thì", "..đặt moi thành (0)", ".(hết nếu)",
    ".nếu ((ch) = [ ]) thì", "..đặt moi thành (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

X("so-chu-khac-chu-dau", "de", "Chữ khác chữ đầu",
  "Đếm số loại chữ khác với chữ đầu tiên. Chữ đầu không được tính vào số loại đó.",
  "đếm số loại chữ khác chữ đầu", "str", S,
  "print(len(set(ch for ch in s if ch != s[0])))",
  "const rest = new Set(); for (const ch of s) if (ch !== s[0]) rest.add(ch); const out = BigInt(rest.size);",
  sc_s(["đặt Tong thành (0)", "đặt dau thành (chữ thứ (1) của (s))"], [
      ".nếu không ((ch) = (dau)) thì",
      "..đặt j thành (1)", "..đặt moi thành (1)",
      "..lặp lại cho đến khi ((j) = (i))",
      "...nếu (((không ((chữ thứ (j) của (s)) = (dau))) và ((chữ thứ (j) của (s)) = (ch)))) thì", "....đặt moi thành (0)", "...(hết nếu)",
      "...thay đổi j một lượng (1)",
      "..(hết lặp)",
      "..nếu ((moi) = (1)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
      ".(hết nếu)",
  ]))
