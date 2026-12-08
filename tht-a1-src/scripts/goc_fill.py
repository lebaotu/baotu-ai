# 56 bài số học. Cộng 8 bài trong gen_goc.py thành 64.
N6 = ("n", 1, 1_000_000)
N20k = ("n", 1, 20_000)
N3k = ("n", 1, 3_000)
N5 = ("n", 1, 100_000)
N60 = ("n", 1, 60)
N20 = ("n", 1, 20)
N12 = ("n", 1, 1_000_000_000_000)
AB0 = ("ab", 0, 1_000_000)
AB20 = ("ab", 0, 20)
AB12 = ("ab", 0, 12)
ABBIG = ("ab", 0, 1_000_000_000_000)

def dig(kind):
    body = {
        "sum": ["đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".thay đổi Tong một lượng (d)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"],
        "max": ["đặt m thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".nếu ((d) > (m)) thì", "..đặt m thành (d)", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (m)"],
        "min": ["đặt m thành (9)", "đặt seen thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".nếu ((seen) = (0)) thì", "..đặt m thành (d)", "..đặt seen thành (1)", ".(hết nếu)", ".nếu ((d) < (m)) thì", "..đặt m thành (d)", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (m)"],
        "even": ["đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".nếu (((d) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"],
        "odd": ["đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".nếu (((d) chia lấy dư (2)) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"],
        "prod": ["đặt Tong thành (1)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".nếu không ((d) = (0)) thì", "..đặt Tong thành ((Tong) * (d))", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"],
    }[kind]
    return B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", *body)

def addn(pid, diff, title, rule, ask, shape, py, js, scratch):
    add(pid, "sohoc", diff, title, rule, ask, "n", shape, py, js, scratch)

addn("la-so-nguyen-to", "tb", "Số nguyên tố",
     "Số nguyên tố lớn hơn 1 và chỉ chia hết cho 1 cùng chính nó. In 1 nếu n là số nguyên tố, in 0 nếu không.",
     "cho biết n có phải số nguyên tố hay không", N6,
     "ok = 1 if n >= 2 else 0\ni = 2\nwhile ok and i * i <= n:\n    if n % i == 0:\n        ok = 0\n    i += 1\nprint(ok)",
     "let ok = n >= 2n ? 1n : 0n; let i = 2n; while (ok === 1n && i * i <= n) { if (n % i === 0n) ok = 0n; i++; } const out = ok;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ok thành (1)", "nếu ((n) < (2)) thì", ".đặt ok thành (0)", "(hết nếu)", "đặt i thành (2)", "lặp lại cho đến khi ((((i) * (i)) > (n)) hoặc ((ok) = (0)))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..đặt ok thành (0)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (ok)"))

addn("dem-nguyen-to-den-n", "tb", "Đếm số nguyên tố",
     "Đếm các số nguyên tố từ 2 đến n. Số 1 không được tính là số nguyên tố.",
     "đếm các số nguyên tố không vượt quá n", N20k,
     "def P(x):\n    if x < 2:\n        return 0\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            return 0\n        i += 1\n    return 1\nc = 0\nfor x in range(2, n + 1):\n    c += P(x)\nprint(c)",
     "const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let s = 0n; for (let x = 2n; x <= n; x++) s += P(x); const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (2)", "lặp lại cho đến khi ((x) > (n))", ".đặt ok thành (1)", ".đặt i thành (2)", ".lặp lại cho đến khi ((((i) * (i)) > (x)) hoặc ((ok) = (0)))", "..nếu (((x) chia lấy dư (i)) = (0)) thì", "...đặt ok thành (0)", "..(hết nếu)", "..thay đổi i một lượng (1)", ".(hết lặp)", ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)", ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("nguyen-to-thu-n", "nc", "Số nguyên tố thứ n",
     "Số nguyên tố đầu tiên là 2, rồi đến 3, 5, 7. Cần tìm số đứng ở vị trí n trong dãy đó.",
     "cho biết số nguyên tố thứ n", N3k,
     "need = n\nx = 1\nwhile need:\n    x += 1\n    i = 2\n    ok = 1\n    while i * i <= x:\n        if x % i == 0:\n            ok = 0\n            break\n        i += 1\n    if ok:\n        need -= 1\nprint(x)",
     "let need = n; let x = 1n; while (need) { x += 1n; let ok = 1n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) { ok = 0n; break; } if (ok === 1n) need -= 1n; } const out = x;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt need thành (n)", "đặt x thành (1)", "lặp lại cho đến khi ((need) = (0))", ".thay đổi x một lượng (1)", ".đặt ok thành (1)", ".đặt i thành (2)", ".lặp lại cho đến khi ((((i) * (i)) > (x)) hoặc ((ok) = (0)))", "..nếu (((x) chia lấy dư (i)) = (0)) thì", "...đặt ok thành (0)", "..(hết nếu)", "..thay đổi i một lượng (1)", ".(hết lặp)", ".nếu ((ok) = (1)) thì", "..đặt need thành ((need) - (1))", ".(hết nếu)", "(hết lặp)", "nói (x)"))

addn("tong-nguyen-to-den-n", "tb", "Tổng số nguyên tố",
     "Cộng mọi số nguyên tố không vượt quá n. Nếu không có số nào thì kết quả là 0.",
     "tính tổng các số nguyên tố không vượt quá n", N20k,
     "def Q(x):\n    if x < 2:\n        return 0\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            return 0\n        i += 1\n    return 1\ns = 0\nfor x in range(2, n + 1):\n    if Q(x):\n        s += x\nprint(s)",
     "const Q = (x) => { if (x < 2n) return false; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return false; return true; }; let s = 0n; for (let x = 2n; x <= n; x++) if (Q(x)) s += x; const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (2)", "lặp lại cho đến khi ((x) > (n))", ".đặt ok thành (1)", ".đặt i thành (2)", ".lặp lại cho đến khi ((((i) * (i)) > (x)) hoặc ((ok) = (0)))", "..nếu (((x) chia lấy dư (i)) = (0)) thì", "...đặt ok thành (0)", "..(hết nếu)", "..thay đổi i một lượng (1)", ".(hết lặp)", ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (x)", ".(hết nếu)", ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("uoc-nt-lon-nhat", "tb", "Ước nguyên tố lớn",
     "Tìm ước nguyên tố lớn nhất của n. Với n bằng 1 thì in 1 vì 1 không có ước nguyên tố.",
     "cho biết ước nguyên tố lớn nhất của n", N6,
     "x = n\nans = 1\ni = 2\nwhile i * i <= x:\n    if x % i == 0:\n        ans = i\n        while x % i == 0:\n            x //= i\n    else:\n        i += 1\nif x > 1:\n    ans = x\nprint(ans)",
     "let x = n; let ans = 1n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { ans = i; while (x % i === 0n) x /= i; } else i++; } if (x > 1n) ans = x; const out = ans;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ans thành (1)", "đặt i thành (2)", "lặp lại cho đến khi (((i) * (i)) > (n))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..đặt ans thành (i)", "..lặp lại cho đến khi (không ((n) chia lấy dư (i)) = (0))", "...đặt n thành (làm tròn xuống ((n) / (i)))", "..(hết lặp)", ".(hết nếu)", ".nếu không (((n) chia lấy dư (i)) = (0)) thì", "..thay đổi i một lượng (1)", ".(hết nếu)", "(hết lặp)", "nếu ((n) > (1)) thì", ".đặt ans thành (n)", "(hết nếu)", "nói (ans)"))

addn("uoc-nt-nho-nhat", "de", "Ước nguyên tố nhỏ",
     "Tìm số nguyên tố nhỏ nhất chia hết n. Nếu n bằng 1 thì in 1.",
     "cho biết ước nguyên tố nhỏ nhất của n", N6,
     "ans = n\ni = 2\nwhile i * i <= n:\n    if n % i == 0:\n        ans = i\n        break\n    i += 1\nprint(1 if n == 1 else ans)",
     "let ans = n; if (n === 1n) ans = 1n; else { for (let i = 2n; i * i <= n; i++) if (n % i === 0n) { ans = i; break; } } const out = ans;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ans thành (n)", "nếu ((n) = (1)) thì", ".đặt ans thành (1)", "(hết nếu)", "đặt i thành (2)", "lặp lại cho đến khi ((((i) * (i)) > (n)) hoặc ((ans) < (n)))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..đặt ans thành (i)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (ans)"))

addn("dem-thua-so-lap", "tb", "Thừa số kể cả lần lặp",
     "Phân tích n thành tích các số nguyên tố và đếm đủ số lần. Số 12 bằng 2 nhân 2 nhân 3 nên đếm được 3. Số 1 đếm được 0.",
     "đếm số thừa số nguyên tố kể cả thừa số lặp", N6,
     "x = n\nc = 0\ni = 2\nwhile i * i <= x:\n    while x % i == 0:\n        x //= i\n        c += 1\n    i += 1\nif x > 1:\n    c += 1\nprint(c)",
     "let x = n; let c = 0n; let i = 2n; while (i * i <= x) { while (x % i === 0n) { x /= i; c++; } i++; } if (x > 1n) c++; const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (2)", "lặp lại cho đến khi (((i) * (i)) > (n))", ".lặp lại cho đến khi (không ((n) chia lấy dư (i)) = (0))", "..đặt n thành (làm tròn xuống ((n) / (i)))", "..thay đổi Tong một lượng (1)", ".(hết lặp)", ".thay đổi i một lượng (1)", "(hết lặp)", "nếu ((n) > (1)) thì", ".thay đổi Tong một lượng (1)", "(hết nếu)", "nói (Tong)"))

addn("dem-thua-so-khac-nhau", "tb", "Thừa số khác nhau",
     "Trong phân tích nguyên tố của n, mỗi số nguyên tố chỉ đếm một lần. Số 12 có hai thừa số khác nhau là 2 và 3. Số 1 đếm được 0.",
     "đếm số thừa số nguyên tố khác nhau của n", N6,
     "x = n\nc = 0\ni = 2\nwhile i * i <= x:\n    if x % i == 0:\n        c += 1\n        while x % i == 0:\n            x //= i\n    i += 1\nif x > 1:\n    c += 1\nprint(c)",
     "let x = n; let c = 0n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { c++; while (x % i === 0n) x /= i; } i++; } if (x > 1n) c++; const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (2)", "lặp lại cho đến khi (((i) * (i)) > (n))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..thay đổi Tong một lượng (1)", "..lặp lại cho đến khi (không ((n) chia lấy dư (i)) = (0))", "...đặt n thành (làm tròn xuống ((n) / (i)))", "..(hết lặp)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nếu ((n) > (1)) thì", ".thay đổi Tong một lượng (1)", "(hết nếu)", "nói (Tong)"))

addn("la-so-chinh-phuong", "de", "Số chính phương",
     "Số chính phương là bình phương của một số tự nhiên. In 1 nếu n là số chính phương, in 0 nếu không.",
     "cho biết n có phải số chính phương hay không", N6,
     "lo = 0\nhi = n\nwhile lo < hi:\n    mid = (lo + hi + 1) // 2\n    if mid * mid <= n:\n        lo = mid\n    else:\n        hi = mid - 1\nprint(1 if lo * lo == n else 0)",
     "let lo = 0n; let hi = n; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= n) lo = mid; else hi = mid - 1n; } const out = lo * lo === n ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt lo thành (0)", "đặt hi thành (n)", "lặp lại cho đến khi ((lo) = (hi))", ".đặt mid thành (làm tròn xuống ((((lo) + (hi)) + (1)) / (2)))", ".nếu (((mid) * (mid)) > (n)) thì", "..đặt hi thành ((mid) - (1))", ".(hết nếu)", ".nếu không (((mid) * (mid)) > (n)) thì", "..đặt lo thành (mid)", ".(hết nếu)", "(hết lặp)", "đặt ok thành (0)", "nếu (((lo) * (lo)) = (n)) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("la-luy-thua-cua-hai", "de", "Lũy thừa của hai",
     "Các số 1, 2, 4, 8, 16 là lũy thừa của 2. In 1 nếu n thuộc dãy này, in 0 nếu không.",
     "cho biết n có phải lũy thừa của 2 hay không", N6,
     "print(1 if n > 0 and n & (n - 1) == 0 else 0)",
     "const out = (n > 0n && (n & (n - 1n)) === 0n) ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ok thành (0)", "đặt p thành (1)", "lặp lại (40) lần", ".nếu ((p) = (n)) thì", "..đặt ok thành (1)", ".(hết nếu)", ".đặt p thành ((p) * (2))", "(hết lặp)", "nói (ok)"))

addn("so-lan-chia-het-cho-hai", "tb", "Chia đôi liên tiếp",
     "Đếm n chia cho 2 được bao nhiêu lần mà vẫn ra số nguyên. Số lẻ thì kết quả là 0.",
     "đếm số lần chia n cho 2", N6,
     "c = 0\nx = n\nwhile x % 2 == 0 and x > 0:\n    x //= 2\n    c += 1\nprint(c)",
     "let c = 0n; let x = n; while (x % 2n === 0n && x > 0n) { x /= 2n; c++; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((((n) chia lấy dư (2)) = (1)) hoặc ((n) = (0)))", ".đặt n thành (làm tròn xuống ((n) / (2)))", ".thay đổi Tong một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("can-bac-hai-nguyen", "tb", "Căn bậc hai nguyên",
     "Tìm số tự nhiên lớn nhất có bình phương không vượt quá n.",
     "tính phần nguyên căn bậc hai của n", N6,
     "lo = 0\nhi = n\nwhile lo < hi:\n    mid = (lo + hi + 1) // 2\n    if mid * mid <= n:\n        lo = mid\n    else:\n        hi = mid - 1\nprint(lo)",
     "let lo = 0n; let hi = n; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= n) lo = mid; else hi = mid - 1n; } const out = lo;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt lo thành (0)", "đặt hi thành (n)", "lặp lại cho đến khi ((lo) = (hi))", ".đặt mid thành (làm tròn xuống ((((lo) + (hi)) + (1)) / (2)))", ".nếu (((mid) * (mid)) > (n)) thì", "..đặt hi thành ((mid) - (1))", ".(hết nếu)", ".nếu không (((mid) * (mid)) > (n)) thì", "..đặt lo thành (mid)", ".(hết nếu)", "(hết lặp)", "nói (lo)"))

addn("tong-cac-chu-so", "de", "Tổng các chữ số",
     "Tách từng chữ số của n rồi cộng lại. Ví dụ số 205 có tổng chữ số bằng 7.",
     "tính tổng các chữ số của n", N6,
     "s = 0\nx = n\nwhile x:\n    s += x % 10\n    x //= 10\nprint(s)",
     "let s = 0n; let x = n; while (x) { s += x % 10n; x /= 10n; } const out = s;",
     dig("sum"))

addn("dem-so-chu-so", "de", "Đếm số chữ số",
     "Đếm n viết ở dạng thập phân có bao nhiêu chữ số.",
     "đếm số chữ số của n", N6,
     "print(len(str(n)))",
     "const out = BigInt(n.toString().length);",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "nói (độ dài của (n))"))

addn("chu-so-lon-nhat", "de", "Chữ số lớn nhất",
     "Trong các chữ số của n, chọn chữ số có giá trị lớn nhất.",
     "cho biết chữ số lớn nhất của n", N6,
     "m = 0\nfor ch in str(n):\n    m = max(m, int(ch))\nprint(m)",
     "let m = 0n; for (const ch of n.toString()) { const d = BigInt(ch); if (d > m) m = d; } const out = m;",
     dig("max"))

addn("chu-so-nho-nhat", "de", "Chữ số nhỏ nhất",
     "Trong các chữ số của n, chọn chữ số có giá trị nhỏ nhất.",
     "cho biết chữ số nhỏ nhất của n", N6,
     "print(min(int(ch) for ch in str(n)))",
     "let m = 9n; let seen = false; for (const ch of n.toString()) { const d = BigInt(ch); if (!seen || d < m) { m = d; seen = true; } } const out = m;",
     dig("min"))

addn("tich-chu-so-khac-0", "de", "Tích chữ số khác không",
     "Nhân các chữ số khác 0 của n. Chữ số 0 được bỏ qua nên không làm tích bằng 0.",
     "tính tích các chữ số khác 0", N6,
     "p = 1\nfor ch in str(n):\n    if ch != '0':\n        p *= int(ch)\nprint(p)",
     "let p = 1n; for (const ch of n.toString()) if (ch !== '0') p *= BigInt(ch); const out = p;",
     dig("prod"))

addn("so-dao-chieu", "de", "Số đảo chiều",
     "Viết các chữ số của n từ phải sang trái. Chữ số 0 đứng đầu của số đảo không được in, nên 100 đảo thành 1.",
     "in số đảo của n", N6,
     "print(int(str(n)[::-1]))",
     "const out = BigInt(n.toString().split('').reverse().join('') || '0');",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".đặt Tong thành (((Tong) * (10)) + (d))", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"))

addn("so-doc-xuoi-nguoc", "de", "Số đọc xuôi ngược",
     "Số đọc xuôi ngược khi viết từ trái sang phải giống viết từ phải sang trái. In 1 nếu đúng, in 0 nếu không.",
     "cho biết n có đọc xuôi ngược giống nhau hay không", N6,
     "s = str(n)\nprint(1 if s == s[::-1] else 0)",
     "const s = n.toString(); const out = s === s.split('').reverse().join('') ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt goc thành (n)", "đặt dao thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt d thành ((n) chia lấy dư (10))", ".đặt dao thành (((dao) * (10)) + (d))", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "đặt ok thành (0)", "nếu ((dao) = (goc)) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("dem-chu-so-chan", "de", "Đếm chữ số chẵn",
     "Chữ số chẵn là 0, 2, 4, 6 và 8. Đếm trong n có bao nhiêu chữ số chẵn.",
     "đếm chữ số chẵn của n", N6,
     "print(sum(1 for ch in str(n) if int(ch) % 2 == 0))",
     "let c = 0n; for (const ch of n.toString()) if (Number(ch) % 2 === 0) c++; const out = c;",
     dig("even"))

addn("dem-chu-so-le", "de", "Đếm chữ số lẻ",
     "Chữ số lẻ là 1, 3, 5, 7 và 9. Đếm trong n có bao nhiêu chữ số lẻ.",
     "đếm chữ số lẻ của n", N6,
     "print(sum(1 for ch in str(n) if int(ch) % 2 == 1))",
     "let c = 0n; for (const ch of n.toString()) if (Number(ch) % 2 === 1) c++; const out = c;",
     dig("odd"))

addn("chu-so-ben-trai", "de", "Chữ số bên trái",
     "Chữ số bên trái là chữ số đầu tiên khi viết n.",
     "cho biết chữ số bên trái của n", N6,
     "print(int(str(n)[0]))",
     "const out = BigInt(n.toString()[0]);",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "nói (chữ thứ (1) của (n))"))

addn("chu-so-hang-don-vi", "de", "Chữ số hàng đơn vị",
     "Chữ số hàng đơn vị là chữ số cuối cùng của n.",
     "cho biết chữ số hàng đơn vị của n", N6,
     "print(n % 10)",
     "const out = n % 10n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "nói ((n) chia lấy dư (10))"))

addn("lech-hai-nua", "de", "Độ lệch hai nửa",
     "Cắt dãy chữ số thành nửa trái và nửa phải, mỗi nửa dài bằng phần nguyên của số chữ số chia 2. Nếu số chữ số lẻ thì chữ số giữa không tính. Độ lệch là tổng lớn hơn trừ tổng nhỏ hơn.",
     "tính độ lệch tổng chữ số hai nửa", N6,
     "s = str(n)\nh = len(s) // 2\ntrai = sum(int(ch) for ch in s[:h])\nphai = sum(int(ch) for ch in s[len(s) - h:])\nprint(trai - phai if trai > phai else phai - trai)",
     "const s = n.toString(); const h = Math.floor(s.length / 2); let trai = 0n; let phai = 0n; for (let i = 0; i < h; i++) trai += BigInt(s[i]); for (let i = s.length - h; i < s.length; i++) phai += BigInt(s[i]); const out = trai > phai ? trai - phai : phai - trai;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xóa tất cả của [Cs]", "lặp lại cho đến khi ((n) = (0))", ".thêm ((n) chia lấy dư (10)) vào [Cs]", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "đặt h thành (làm tròn xuống ((độ dài của [Cs]) / (2)))", "đặt trai thành (0)", "đặt i thành (1)", "lặp lại (h) lần", ".thay đổi trai một lượng (mục (i) của [Cs])", ".thay đổi i một lượng (1)", "(hết lặp)", "đặt phai thành (0)", "đặt i thành (((độ dài của [Cs]) - (h)) + (1))", "lặp lại (h) lần", ".thay đổi phai một lượng (mục (i) của [Cs])", ".thay đổi i một lượng (1)", "(hết lặp)", "nếu ((trai) > (phai)) thì", ".nói ((trai) - (phai))", "(hết nếu)", "nếu không ((trai) > (phai)) thì", ".nói ((phai) - (trai))", "(hết nếu)"))
use_story(
    "Bạn Na viết một số tự nhiên vào vở ở thư viện.",
    "Cắt dãy chữ số thành nửa trái và nửa phải, mỗi nửa dài bằng phần nguyên của số chữ số chia 2.",
    "Nếu số chữ số lẻ thì chữ số ở giữa không cộng vào nửa nào.",
    "Độ lệch là tổng của nửa lớn hơn trừ tổng của nửa nhỏ hơn.",
    "Em hãy viết chương trình tính độ lệch đó.",
)

add("den-long-trung-thu", "sohoc", "nc", "Đèn lồng Trung thu",
    "Ban đầu có a chiếc đèn, a từ 2 đến 9. Sau mỗi đêm số đèn nhân với c, c cũng từ 2 đến 9. Chỉ cần chữ số hàng đơn vị sau đúng n đêm.",
    "cho biết chữ số hàng đơn vị của số đèn", "acn", ("acn", 1_000_000_000_000),
    "print(a * pow(c, n, 10) % 10)",
    "const out = (a % 10n) * modPow(c, n, 10n) % 10n;",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập c] và đợi", "đặt b thành (trả lời)", "hỏi [Nhập n] và đợi", "đặt e thành (trả lời)", "đặt kq thành (1)", "đặt cs thành (b)", "lặp lại cho đến khi ((e) = (0))", ".nếu (((e) chia lấy dư (2)) = (1)) thì", "..đặt kq thành (((kq) * (cs)) chia lấy dư (10))", ".(hết nếu)", ".đặt cs thành (((cs) * (cs)) chia lấy dư (10))", ".đặt e thành (làm tròn xuống ((e) / (2)))", "(hết lặp)", "nói (((a) * (kq)) chia lấy dư (10))"))
use_story(
    "Lớp năm treo đèn ở sân Trung thu.",
    "Ban đầu có a chiếc đèn, a là số từ 2 đến 9.",
    "Sau mỗi đêm, số đèn được nhân với c, c cũng là số từ 2 đến 9.",
    "Sau đúng n đêm, chỉ cần chữ số hàng đơn vị.",
    "Em hãy viết chương trình cho biết chữ số hàng đơn vị của số đèn.",
)
lock_nc()

addn("so-bao-danh", "nc", "Số báo danh hội khỏe",
     "Hội khỏe chỉ phát số báo danh tận cùng bằng 1, 3, 7 hoặc 9. Dãy đó là 1, 3, 7, 9, 11, 13, 17, 19 và tiếp tục. Mỗi chục có đúng bốn số.",
     "cho biết số báo danh thứ n", N12,
     "q, r = divmod(n, 4)\nprint(10 * (q - 1) + 9 if r == 0 else 10 * q + 1 if r == 1 else 10 * q + 3 if r == 2 else 10 * q + 7)",
     "const q = n / 4n; const r = n % 4n; const out = r === 0n ? 10n * (q - 1n) + 9n : r === 1n ? 10n * q + 1n : r === 2n ? 10n * q + 3n : 10n * q + 7n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt q thành (làm tròn xuống ((n) / (4)))", "đặt r thành ((n) chia lấy dư (4))", "đặt kq thành (0)", "nếu ((r) = (0)) thì", ".đặt kq thành (((10) * ((q) - (1))) + (9))", "(hết nếu)", "nếu ((r) = (1)) thì", ".đặt kq thành (((10) * (q)) + (1))", "(hết nếu)", "nếu ((r) = (2)) thì", ".đặt kq thành (((10) * (q)) + (3))", "(hết nếu)", "nếu ((r) = (3)) thì", ".đặt kq thành (((10) * (q)) + (7))", "(hết nếu)", "nói (kq)"))
use_story(
    "Hội khỏe trường phát số báo danh ở sân chào cờ.",
    "Chỉ phát những số tận cùng là 1, 3, 7 hoặc 9.",
    "Dãy bắt đầu 1, 3, 7, 9, 11, 13, 17, 19.",
    "Mỗi chục có đúng bốn số được phát.",
    "Em hãy viết chương trình cho biết số báo danh thứ n.",
)
lock_nc()

addn("chia-cam", "de", "Chia cam",
     "Có n quả cam. Nhóm bạn có từ 2 đến 9 người, mỗi người nhận số cam bằng nhau và không bẻ quả nào. Chọn nhóm đông nhất chia được. Nếu không nhóm nào chia được thì in 0.",
     "cho biết số bạn trong nhóm đông nhất chia được", N6,
     "ans = 0\nd = 9\nwhile d >= 2:\n    if n % d == 0:\n        ans = d\n        break\n    d -= 1\nprint(ans)",
     "let ans = 0n; for (let d = 9n; d >= 2n; d--) if (n % d === 0n) { ans = d; break; } const out = ans;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ans thành (0)", "đặt d thành (9)", "lặp lại (8) lần", ".nếu ((((n) chia lấy dư (d)) = (0)) và ((ans) = (0))) thì", "..đặt ans thành (d)", ".(hết nếu)", ".đặt d thành ((d) - (1))", "(hết lặp)", "nói (ans)"))
use_story(
    "Bà nội có n quả cam ở nhà ông ngoại.",
    "Cam được chia cho một nhóm từ 2 đến 9 bạn, mỗi bạn nhận số quả bằng nhau.",
    "Không bẻ lẻ quả nào.",
    "Chọn nhóm đông nhất chia được. Nếu không chia được thì kết quả là 0.",
    "Em hãy viết chương trình cho biết số bạn của nhóm đó.",
)

addn("chu-so-day-lien", "nc", "Chữ số trong dãy liền",
     "Viết liền các số 123456789101112 mà không có dấu cách. Cần chữ số đứng ở vị trí n, tính từ 1.",
     "cho biết chữ số ở vị trí n", N12,
     "left = n\nlength = 1\ncount = 9\nstart = 1\nwhile left > length * count:\n    left -= length * count\n    length += 1\n    count *= 10\n    start *= 10\nidx = left - 1\nnum = start + idx // length\nprint(int(str(num)[idx % length]))",
     "let left = n; let length = 1n; let count = 9n; let start = 1n; while (left > length * count) { left -= length * count; length += 1n; count *= 10n; start *= 10n; } const idx = left - 1n; const num = start + idx / length; const out = BigInt(num.toString()[Number(idx % length)]);",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt left thành (n)", "đặt length thành (1)", "đặt count thành (9)", "đặt start thành (1)", "lặp lại cho đến khi ((left) < (((length) * (count)) + (1)))", ".thay đổi left một lượng ((0) - ((length) * (count)))", ".thay đổi length một lượng (1)", ".đặt count thành ((count) * (10))", ".đặt start thành ((start) * (10))", "(hết lặp)", "đặt idx thành ((left) - (1))", "đặt num thành ((start) + (làm tròn xuống ((idx) / (length))))", "đặt pos thành (((idx) chia lấy dư (length)) + (1))", "nói (chữ thứ (pos) của (num))"))
use_story(
    "Bạn Khoa viết liền 123456789101112 ở phòng tin học, không chèn dấu cách.",
    "Vị trí được tính từ 1, từ trái sang phải.",
    "Các số một chữ số chiếm 9 vị trí đầu.",
    "Sau đó đến các số hai chữ số, rồi ba chữ số.",
    "Em hãy viết chương trình cho biết chữ số đứng ở vị trí n.",
)
lock_nc()

addn("tong-boi-3-hoac-5", "tb", "Tổng bội ba hoặc năm",
     "Cộng mọi số từ 1 đến n chia hết cho 3 hoặc cho 5. Số chia hết cho cả 15 chỉ được cộng một lần.",
     "tính tổng các số đó", N6,
     "m3 = n // 3\nm5 = n // 5\nm15 = n // 15\nprint(3 * m3 * (m3 + 1) // 2 + 5 * m5 * (m5 + 1) // 2 - 15 * m15 * (m15 + 1) // 2)",
     "const m3 = n / 3n; const m5 = n / 5n; const m15 = n / 15n; const out = 3n * m3 * (m3 + 1n) / 2n + 5n * m5 * (m5 + 1n) / 2n - 15n * m15 * (m15 + 1n) / 2n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)", "lặp lại (n) lần", ".đặt o thành (0)", ".nếu (((i) chia lấy dư (3)) = (0)) thì", "..đặt o thành (1)", ".(hết nếu)", ".nếu (((i) chia lấy dư (5)) = (0)) thì", "..đặt o thành (1)", ".(hết nếu)", ".nếu ((o) = (1)) thì", "..thay đổi Tong một lượng (i)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("buoc-collatz", "tb", "Bước về một",
     "Nếu số đang chẵn thì chia 2. Nếu số đang lẻ và lớn hơn 1 thì lấy 3 nhân số đó rồi cộng 1. Đếm số bước cho đến khi được 1. Nếu n đã là 1 thì kết quả là 0.",
     "đếm số bước đưa n về 1", N5,
     "c = 0\nx = n\nwhile x > 1:\n    x = x // 2 if x % 2 == 0 else 3 * x + 1\n    c += 1\nprint(c)",
     "let c = 0n; let x = n; while (x > 1n) { x = x % 2n === 0n ? x / 2n : 3n * x + 1n; c++; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) < (2))", ".đặt chan thành ((n) chia lấy dư (2))", ".nếu ((chan) = (0)) thì", "..đặt n thành (làm tròn xuống ((n) / (2)))", ".(hết nếu)", ".nếu ((chan) = (1)) thì", "..đặt n thành ((((3) * (n)) + (1)))", ".(hết nếu)", ".thay đổi Tong một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("tong-uoc", "tb", "Tổng các ước",
     "Cộng mọi ước dương của n, kể cả 1 và chính n.",
     "tính tổng các ước của n", N6,
     "s = 0\ni = 1\nwhile i * i <= n:\n    if n % i == 0:\n        s += i\n        if i * i != n:\n            s += n // i\n    i += 1\nprint(s)",
     "let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { s += i; if (i * i !== n) s += n / i; } const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)", "lặp lại cho đến khi (((i) * (i)) > (n))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..thay đổi Tong một lượng (i)", "..đặt j thành (làm tròn xuống ((n) / (i)))", "..nếu không ((j) = (i)) thì", "...thay đổi Tong một lượng (j)", "..(hết nếu)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("tong-uoc-thuc-su", "tb", "Tổng ước thực sự",
     "Ước thực sự của n là ước dương nhỏ hơn n. Cộng các ước đó. Số 1 không có ước thực sự nên kết quả là 0.",
     "tính tổng các ước thực sự của n", N6,
     "s = 0\ni = 1\nwhile i * i <= n:\n    if n % i == 0:\n        if i < n:\n            s += i\n        j = n // i\n        if j < n and j != i:\n            s += j\n    i += 1\nprint(s)",
     "let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { if (i < n) s += i; const j = n / i; if (j < n && j !== i) s += j; } const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)", "lặp lại (n) lần", ".nếu ((((n) chia lấy dư (i)) = (0)) và ((i) < (n))) thì", "..thay đổi Tong một lượng (i)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("so-hoan-hao", "tb", "Số hoàn hảo",
     "Số hoàn hảo bằng tổng các ước thực sự của nó. In 1 nếu n hoàn hảo, in 0 nếu không. Số 1 không phải số hoàn hảo.",
     "cho biết n có phải số hoàn hảo hay không", N6,
     "s = 0\ni = 1\nwhile i * i <= n:\n    if n % i == 0:\n        if i < n:\n            s += i\n        j = n // i\n        if j < n and j != i:\n            s += j\n    i += 1\nprint(1 if s == n and n > 1 else 0)",
     "let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { if (i < n) s += i; const j = n / i; if (j < n && j !== i) s += j; } const out = s === n && n > 1n ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)", "lặp lại cho đến khi ((i) = (n))", ".nếu (((n) chia lấy dư (i)) = (0)) thì", "..thay đổi Tong một lượng (i)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "đặt ok thành (0)", "nếu (((Tong) = (n)) và ((n) > (1))) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("phi-euler", "nc", "Số cùng nguyên tố",
     "Đếm các số từ 1 đến n mà ước chung lớn nhất với n bằng 1. Với n bằng 1 thì kết quả là 1.",
     "đếm các số không lớn hơn n và cùng nguyên tố với n", N6,
     "x = n\nr = n\ni = 2\nwhile i * i <= x:\n    if x % i == 0:\n        r = r // i * (i - 1)\n        while x % i == 0:\n            x //= i\n    i += 1\nif x > 1:\n    r = r // x * (x - 1)\nprint(r)",
     "let x = n; let r = n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { r = r / i * (i - 1n); while (x % i === 0n) x /= i; } i++; } if (x > 1n) r = r / x * (x - 1n); const out = r;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)", "lặp lại (n) lần", ".đặt x thành (n)", ".đặt y thành (i)", ".lặp lại cho đến khi ((y) = (0))", "..đặt t thành ((x) chia lấy dư (y))", "..đặt x thành (y)", "..đặt y thành (t)", ".(hết lặp)", ".nếu ((x) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("so-khong-cuoi", "nc", "Số không cuối giai thừa",
     "Đếm chữ số 0 ở cuối của n giai thừa. Chỉ đếm số 0 liền nhau ở hàng cuối, không đếm số 0 ở giữa.",
     "đếm số chữ số 0 ở cuối của n giai thừa", N12,
     "c = 0\np = 5\nwhile p <= n:\n    c += n // p\n    p *= 5\nprint(c)",
     "let c = 0n; let p = 5n; while (p <= n) { c += n / p; p *= 5n; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt p thành (5)", "lặp lại cho đến khi ((p) > (n))", ".thay đổi Tong một lượng (làm tròn xuống ((n) / (p)))", ".đặt p thành ((p) * (5))", "(hết lặp)", "nói (Tong)"))
lock_nc()

addn("xor-tu-1-den-n", "nc", "Xor từ một đến n",
     "Xor là phép cộng nhị phân không nhớ. Cần xor của mọi số từ 1 đến n. Kết quả luôn là số tự nhiên.",
     "tính xor của các số từ 1 đến n", N12,
     "r = n % 4\nprint(n if r == 0 else 1 if r == 1 else n + 1 if r == 2 else 0)",
     "const r = n % 4n; const out = r === 0n ? n : r === 1n ? 1n : r === 2n ? n + 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt r thành ((n) chia lấy dư (4))", "đặt kq thành (0)", "nếu ((r) = (0)) thì", ".đặt kq thành (n)", "(hết nếu)", "nếu ((r) = (1)) thì", ".đặt kq thành (1)", "(hết nếu)", "nếu ((r) = (2)) thì", ".đặt kq thành ((n) + (1))", "(hết nếu)", "nói (kq)"))
lock_nc()

addn("so-bit-mot", "tb", "Số bit một",
     "Viết n ở hệ nhị phân rồi đếm có bao nhiêu chữ số 1.",
     "đếm chữ số 1 trong dạng nhị phân của n", N6,
     "print(bin(n).count('1'))",
     "let c = 0n; let x = n; while (x) { c += x & 1n; x >>= 1n; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".nếu (((n) chia lấy dư (2)) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)", ".đặt n thành (làm tròn xuống ((n) / (2)))", "(hết lặp)", "nói (Tong)"))

addn("do-dai-nhi-phan", "de", "Độ dài nhị phân",
     "Đếm n viết ở hệ nhị phân có bao nhiêu chữ số. Số 1 viết là 1 nên có độ dài 1.",
     "đếm số chữ số nhị phân của n", N6,
     "print(len(bin(n)) - 2)",
     "let c = 0n; let x = n; while (x) { c++; x >>= 1n; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".đặt n thành (làm tròn xuống ((n) / (2)))", ".thay đổi Tong một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("tong-chu-so-binh", "de", "Tổng chữ số của bình phương",
     "Lấy n nhân với chính nó, rồi cộng các chữ số của tích đó.",
     "tính tổng chữ số của n nhân n", N6,
     "print(sum(int(ch) for ch in str(n * n)))",
     "let s = 0n; for (const ch of (n * n).toString()) s += BigInt(ch); const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt n thành ((n) * (n))", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) = (0))", ".thay đổi Tong một lượng ((n) chia lấy dư (10))", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "nói (Tong)"))

addn("tong-chu-so-lap", "de", "Tổng chữ số lặp",
     "Cộng chữ số của n. Nếu tổng vẫn còn hai chữ số trở lên thì cộng tiếp. Lặp đến khi còn một chữ số.",
     "tính chữ số còn lại sau khi cộng lặp", N6,
     "print(1 + (n - 1) % 9)",
     "const out = 1n + (n - 1n) % 9n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "lặp lại cho đến khi ((n) < (10))", ".đặt s thành (0)", ".lặp lại cho đến khi ((n) = (0))", "..thay đổi s một lượng ((n) chia lấy dư (10))", "..đặt n thành (làm tròn xuống ((n) / (10)))", ".(hết lặp)", ".đặt n thành (s)", "(hết lặp)", "nói (n)"))

addn("so-lan-nhan-chu-so", "tb", "Số lần nhân chữ số",
     "Nhân các chữ số của n. Nếu tích vẫn còn hai chữ số thì nhân tiếp. Đếm số lần nhân cho đến khi còn một chữ số. Số đã có một chữ số thì đếm 0.",
     "đếm số lần nhân chữ số", N6,
     "c = 0\nx = n\nwhile x > 9:\n    p = 1\n    for ch in str(x):\n        p *= int(ch)\n    x = p\n    c += 1\nprint(c)",
     "let c = 0n; let x = n; while (x > 9n) { let p = 1n; for (const ch of x.toString()) p *= BigInt(ch); x = p; c++; } const out = c;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "lặp lại cho đến khi ((n) < (10))", ".đặt p thành (1)", ".lặp lại cho đến khi ((n) = (0))", "..đặt p thành ((p) * ((n) chia lấy dư (10)))", "..đặt n thành (làm tròn xuống ((n) / (10)))", ".(hết lặp)", ".đặt n thành (p)", ".thay đổi Tong một lượng (1)", "(hết lặp)", "nói (Tong)"))

addn("so-hanh-phuc", "tb", "Số hạnh phúc",
     "Thay n bằng tổng bình phương các chữ số. Lặp lại nhiều lần. In 1 nếu đến được 1, in 0 nếu rơi vào vòng lặp khác.",
     "cho biết n có về được 1 hay không", N6,
     "seen = set()\nx = n\nwhile x > 1 and x not in seen:\n    seen.add(x)\n    x = sum(int(ch) * int(ch) for ch in str(x))\nprint(1 if x == 1 else 0)",
     "let x = n; const seen = new Set(); while (x > 1n && !seen.has(String(x))) { seen.add(String(x)); let s = 0n; for (const ch of x.toString()) { const d = BigInt(ch); s += d * d; } x = s; } const out = x === 1n ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "lặp lại (30) lần", ".nếu ((n) > (1)) thì", "..đặt s thành (0)", "..đặt t thành (n)", "..lặp lại cho đến khi ((t) = (0))", "...đặt d thành ((t) chia lấy dư (10))", "...thay đổi s một lượng ((d) * (d))", "...đặt t thành (làm tròn xuống ((t) / (10)))", "..(hết lặp)", "..đặt n thành (s)", ".(hết nếu)", "(hết lặp)", "đặt ok thành (0)", "nếu ((n) = (1)) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("so-chia-het-tong-chu", "de", "Chia hết cho tổng chữ số",
     "Cộng các chữ số của n. In 1 nếu n chia hết cho tổng đó, in 0 nếu không.",
     "cho biết n có chia hết cho tổng chữ số hay không", N6,
     "s = sum(int(ch) for ch in str(n))\nprint(1 if s and n % s == 0 else 0)",
     "let s = 0n; for (const ch of n.toString()) s += BigInt(ch); const out = s !== 0n && n % s === 0n ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt goc thành (n)", "đặt s thành (0)", "lặp lại cho đến khi ((n) = (0))", ".thay đổi s một lượng ((n) chia lấy dư (10))", ".đặt n thành (làm tròn xuống ((n) / (10)))", "(hết lặp)", "đặt ok thành (0)", "nếu ((((goc) chia lấy dư (s)) = (0)) và ((s) > (0))) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("so-tu-hinh", "tb", "Số tự hình",
     "N là số tự hình nếu n nhân n kết thúc bằng chính n. In 1 nếu đúng, in 0 nếu không.",
     "cho biết n có phải số tự hình hay không", N6,
     "print(1 if str(n * n).endswith(str(n)) else 0)",
     "const sq = (n * n).toString(); const t = n.toString(); const out = sq.endsWith(t) ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt goc thành (n)", "đặt p thành (n)", "đặt muoi thành (1)", "lặp lại cho đến khi ((goc) = (0))", ".đặt muoi thành ((muoi) * (10))", ".đặt goc thành (làm tròn xuống ((goc) / (10)))", "(hết lặp)", "đặt ok thành (0)", "nếu ((((p) * (p)) chia lấy dư (muoi)) = (n)) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("la-lap-phuong", "de", "Số lập phương",
     "Số lập phương là tích của một số tự nhiên nhân ba lần. In 1 nếu n là lập phương, in 0 nếu không.",
     "cho biết n có phải số lập phương hay không", N6,
     "r = 0\nwhile (r + 1) * (r + 1) * (r + 1) <= n:\n    r += 1\nprint(1 if r * r * r == n else 0)",
     "let r = 0n; while ((r + 1n) * (r + 1n) * (r + 1n) <= n) r++; const out = r * r * r === n ? 1n : 0n;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt r thành (0)", "lặp lại cho đến khi (((((r) + (1)) * ((r) + (1))) * ((r) + (1))) > (n))", ".thay đổi r một lượng (1)", "(hết lặp)", "đặt ok thành (0)", "nếu ((((r) * (r)) * (r)) = (n)) thì", ".đặt ok thành (1)", "(hết nếu)", "nói (ok)"))

addn("fibonacci-thu-n", "tb", "Số Fibonacci thứ n",
     "Dãy Fibonacci bắt đầu F1 bằng 1, F2 bằng 1. Mỗi số sau bằng tổng hai số liền trước. Cần số thứ n.",
     "cho biết số Fibonacci thứ n", N60,
     "if n <= 2:\n    print(1)\nelse:\n    a, b = 1, 1\n    for _ in range(3, n + 1):\n        a, b = b, a + b\n    print(b)",
     "let a = 1n; let b = 1n; if (n > 2n) { for (let i = 3n; i <= n; i++) { const t = a + b; a = b; b = t; } } const out = b;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt a thành (1)", "đặt b thành (1)", "đặt i thành (3)", "lặp lại cho đến khi ((i) > (n))", ".đặt t thành ((a) + (b))", ".đặt a thành (b)", ".đặt b thành (t)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (b)"))

addn("tong-fibonacci", "tb", "Tổng Fibonacci",
     "Cộng n số Fibonacci đầu tiên. F1 và F2 đều bằng 1.",
     "tính tổng n số Fibonacci đầu tiên", N60,
     "a, b = 1, 1\ns = 0\nfor _ in range(n):\n    s += a\n    a, b = b, a + b\nprint(s)",
     "let a = 1n; let b = 1n; let s = 0n; for (let i = 0n; i < n; i++) { s += a; const t = a + b; a = b; b = t; } const out = s;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt a thành (1)", "đặt b thành (1)", "đặt Tong thành (0)", "lặp lại (n) lần", ".thay đổi Tong một lượng (a)", ".đặt t thành ((a) + (b))", ".đặt a thành (b)", ".đặt b thành (t)", "(hết lặp)", "nói (Tong)"))

add("to-hop", "sohoc", "tb", "Tổ hợp chọn k",
    "Cần số cách chọn b phần tử từ a phần tử, không kể thứ tự. Nếu b lớn hơn a thì không có cách nào và in 0. Chọn 0 phần tử thì có 1 cách.",
    "tính số tổ hợp chập b của a", "ab", AB20,
    "if b > a:\n    print(0)\nelse:\n    p = 1\n    for i in range(b):\n        p = p * (a - i) // (i + 1)\n    print(p)",
    "let p = 1n; if (b > a) p = 0n; else { for (let i = 0n; i < b; i++) p = p * (a - i) / (i + 1n); } const out = p;",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt b thành (trả lời)", "đặt p thành (1)", "nếu ((b) > (a)) thì", ".đặt p thành (0)", "(hết nếu)", "đặt i thành (0)", "lặp lại (b) lần", ".nếu ((p) > (0)) thì", "..đặt p thành (làm tròn xuống (((p) * ((a) - (i))) / ((i) + (1))))", ".(hết nếu)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (p)"))

addn("so-catalan", "nc", "Số Catalan",
     "Số Catalan thứ nhất và thứ hai đều bằng 1, thứ ba bằng 2, thứ tư bằng 5. Với n lớn hơn 1, lấy tổ hợp chập n trừ 1 của 2n trừ 2 rồi chia cho n.",
     "tính số Catalan thứ n", N20,
     "if n == 1:\n    print(1)\nelse:\n    m = n - 1\n    p = 1\n    for i in range(m):\n        p = p * (2 * m - i) // (i + 1)\n    print(p // n)",
     "let out = 1n; if (n > 1n) { const m = n - 1n; let p = 1n; for (let i = 0n; i < m; i++) p = p * (2n * m - i) / (i + 1n); out = p / n; }",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt p thành (1)", "nếu ((n) = (1)) thì", ".đặt p thành (1)", "(hết nếu)", "nếu ((n) > (1)) thì", ".đặt m thành ((n) - (1))", ".đặt i thành (0)", ".lặp lại (m) lần", "..đặt p thành (làm tròn xuống (((p) * (((2) * (m)) - (i))) / ((i) + (1))))", "..thay đổi i một lượng (1)", ".(hết lặp)", ".đặt p thành (làm tròn xuống ((p) / (n)))", "(hết nếu)", "nói (p)"))

addn("so-xep-lech", "nc", "Số xếp lệch",
     "Xếp n phong bì sao cho không phong nào nằm đúng vị trí của nó. Đếm số cách. Với n bằng 1 thì không có cách nào và in 0.",
     "đếm số cách xếp lệch n phong bì", N20,
     "if n == 1:\n    print(0)\nelse:\n    a, b = 1, 0\n    for i in range(2, n + 1):\n        a, b = b, (i - 1) * (a + b)\n    print(b)",
     "let out = 0n; if (n > 1n) { let a = 1n; let b = 0n; for (let i = 2n; i <= n; i++) { const nb = (i - 1n) * (a + b); a = b; b = nb; } out = b; }",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt a thành (1)", "đặt b thành (0)", "đặt i thành (2)", "lặp lại cho đến khi ((i) > (n))", ".đặt t thành (((i) - (1)) * ((a) + (b)))", ".đặt a thành (b)", ".đặt b thành (t)", ".thay đổi i một lượng (1)", "(hết lặp)", "nếu ((n) = (1)) thì", ".đặt b thành (0)", "(hết nếu)", "nói (b)"))

addn("chu-so-trang-sach", "nc", "Chữ số trang sách",
     "Quyển sách đánh số trang từ 1 đến n. Đếm tổng số chữ số đã dùng để viết các số trang đó.",
     "đếm tổng số chữ số của các trang từ 1 đến n", N12,
     "ans = 0\nlength = 1\nstart = 1\nwhile start <= n:\n    end = n if n < start * 10 - 1 else start * 10 - 1\n    ans += (end - start + 1) * length\n    start *= 10\n    length += 1\nprint(ans)",
     "let ans = 0n; let length = 1n; let start = 1n; while (start <= n) { let end = start * 10n - 1n; if (end > n) end = n; ans += (end - start + 1n) * length; start *= 10n; length += 1n; } const out = ans;",
     B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt ans thành (0)", "đặt length thành (1)", "đặt start thành (1)", "lặp lại cho đến khi ((start) > (n))", ".đặt end thành (((start) * (10)) - (1))", ".nếu ((end) > (n)) thì", "..đặt end thành (n)", ".(hết nếu)", ".thay đổi ans một lượng ((((end) - (start)) + (1)) * (length))", ".đặt start thành ((start) * (10))", ".thay đổi length một lượng (1)", "(hết lặp)", "nói (ans)"))
lock_nc()

add("ga-va-cho", "sohoc", "tb", "Gà và chó",
    "Có a con gồm gà và chó. Đếm được b chân. Gà có 2 chân, chó có 4 chân. In số con gà nếu tìm được, còn không hợp lệ thì in 0.",
    "tính số con gà", "ab", AB0,
    "if b % 2 or b > 4 * a or b < 2 * a:\n    print(0)\nelse:\n    print(2 * a - b // 2)",
    "const out = (b % 2n !== 0n || b > 4n * a || b < 2n * a) ? 0n : 2n * a - b / 2n;",
    B("hỏi [Nhập số con] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số chân] và đợi", "đặt b thành (trả lời)", "đặt ga thành (0)", "nếu ((((b) chia lấy dư (2)) = (0)) và ((b) < (((4) * (a)) + (1))) và ((b) > (((2) * (a)) - (1)))) thì", ".đặt ga thành (((2) * (a)) - (làm tròn xuống ((b) / (2))))", "(hết nếu)", "nói (ga)"))

add("thuong-nguyen", "sohoc", "de", "Thương nguyên",
    "Chia a cho b và chỉ lấy phần nguyên. Nếu b bằng 0 thì in 0 vì không chia được.",
    "tính thương nguyên của a chia b", "ab", AB0,
    "print(0 if b == 0 else a // b)",
    "const out = b === 0n ? 0n : a / b;",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt b thành (trả lời)", "đặt kq thành (0)", "nếu không ((b) = (0)) thì", ".đặt kq thành (làm tròn xuống ((a) / (b)))", "(hết nếu)", "nói (kq)"))

add("so-du", "sohoc", "de", "Số dư",
    "Chia a cho b và lấy số dư. Nếu b bằng 0 thì in 0.",
    "tính số dư khi a chia b", "ab", AB0,
    "print(0 if b == 0 else a % b)",
    "const out = b === 0n ? 0n : a % b;",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt b thành (trả lời)", "đặt kq thành (0)", "nếu không ((b) = (0)) thì", ".đặt kq thành ((a) chia lấy dư (b))", "(hết nếu)", "nói (kq)"))

add("luy-thua-nho", "sohoc", "tb", "Lũy thừa nhỏ",
    "Tính a mũ b, với a và b không quá 12. Quy ước mọi số mũ 0 đều bằng 1, kể cả 0 mũ 0.",
    "tính a mũ b", "ab", AB12,
    "if b == 0:\n    print(1)\nelse:\n    p = 1\n    for _ in range(b):\n        p *= a\n    print(p)",
    "let p = 1n; if (b === 0n) p = 1n; else { for (let i = 0n; i < b; i++) p *= a; } const out = p;",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt b thành (trả lời)", "đặt p thành (1)", "lặp lại (b) lần", ".đặt p thành ((p) * (a))", "(hết lặp)", "nói (p)"))

add("chu-so-cuoi-luy-thua", "sohoc", "nc", "Chữ số cuối lũy thừa",
    "Tính chữ số hàng đơn vị của a mũ b. Mọi số mũ 0 có chữ số cuối là 1.",
    "cho biết chữ số cuối của a mũ b", "ab", ABBIG,
    "print(pow(int(a), int(b), 10))",
    "const out = modPow(a, b, 10n);",
    B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt e thành (trả lời)", "đặt cs thành ((a) chia lấy dư (10))", "đặt kq thành (1)", "lặp lại cho đến khi ((e) = (0))", ".nếu (((e) chia lấy dư (2)) = (1)) thì", "..đặt kq thành (((kq) * (cs)) chia lấy dư (10))", ".(hết nếu)", ".đặt cs thành (((cs) * (cs)) chia lấy dư (10))", ".đặt e thành (làm tròn xuống ((e) / (2)))", "(hết lặp)", "nói (kq)"))
lock_nc()
