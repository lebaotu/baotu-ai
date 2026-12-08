# 64 bài đếm và quy luật.
N5 = ("n", 1, 100_000)
N2 = ("n", 1, 20_000)
N3 = ("n", 1, 3_000)
N45 = ("n", 1, 45)
N35 = ("n", 1, 35)
N30 = ("n", 1, 30)
N12 = ("n", 1, 12)
N6 = ("n", 1, 1_000_000)
LR = ("lr", 1_000_000)
AB = ("ab", 1, 1_000_000)
AB2 = ("ab", 2, 1_000_000)
PIT = ("n", 5, 180)

def Q(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "demtohop", diff, title, rule, ask, mode, shape, py, js, sc)

def upto(body, say="Tong"):
    return B(
        "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
        "đặt Tong thành (0)", "đặt i thành (1)",
        "lặp lại (n) lần",
        *body,
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
        f"nói ({say})",
    )

Q("dem-lap-phuong", "de", "Đếm số lập phương",
  "Số lập phương dương là 1, 8, 27 và các số cùng dạng. Đếm các số lập phương dương không vượt quá n.",
  "đếm số lập phương dương không vượt quá n", "n", N6,
  "c = 0\nx = 1\nwhile x * x * x <= n:\n    c += 1\n    x += 1\nprint(c)",
  "let c = 0n; let x = 1n; while (x * x * x <= n) { c++; x++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (1)",
    "lặp lại cho đến khi (((x) * (x)) * (x) > (n))", ".thay đổi Tong một lượng (1)", ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-so-tam-giac", "de", "Đếm số tam giác",
  "Số tam giác thứ k bằng k nhân (k cộng 1) chia 2. Đếm các số tam giác dương không vượt quá n.",
  "đếm số tam giác không vượt quá n", "n", N6,
  "c = 0\nk = 1\nwhile k * (k + 1) // 2 <= n:\n    c += 1\n    k += 1\nprint(c)",
  "let c = 0n; let k = 1n; while (k * (k + 1n) / 2n <= n) { c++; k++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt k thành (1)",
    "lặp lại cho đến khi ((làm tròn xuống (((k) * ((k) + (1))) / (2))) > (n))",
    ".thay đổi Tong một lượng (1)", ".thay đổi k một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-so-nam-giac", "tb", "Đếm số năm giác",
  "Số năm giác thứ k bằng k nhân (3 nhân k trừ 1) chia 2. Đếm các số năm giác dương không vượt quá n.",
  "đếm số năm giác không vượt quá n", "n", N6,
  "c = 0\nk = 1\nwhile k * (3 * k - 1) // 2 <= n:\n    c += 1\n    k += 1\nprint(c)",
  "let c = 0n; let k = 1n; while (k * (3n * k - 1n) / 2n <= n) { c++; k++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt k thành (1)",
    "lặp lại cho đến khi ((làm tròn xuống (((k) * (((3) * (k)) - (1))) / (2))) > (n))",
    ".thay đổi Tong một lượng (1)", ".thay đổi k một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-boi-3-hoac-5", "tb", "Đếm bội ba hoặc năm",
  "Đếm các số từ 1 đến n chia hết cho 3 hoặc cho 5. Số chia hết cho cả hai chỉ tính một lần.",
  "đếm các số không vượt quá n chia hết cho 3 hoặc 5", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    if x % 3 == 0 or x % 5 == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) if (x % 3n === 0n || x % 5n === 0n) c++; const out = c;",
  upto([".nếu ((((i) chia lấy dư (3)) = (0)) hoặc (((i) chia lấy dư (5)) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("tong-tu-l-den-r", "tb", "Tổng từ L đến R",
  "Cộng mọi số nguyên từ L đến R, kể cả hai đầu. L không lớn hơn R.",
  "tính tổng từ L đến R", "lr", LR,
  "print((r * (r + 1) - (l - 1) * l) // 2)",
  "const out = (r * (r + 1n) - (l - 1n) * l) / 2n;",
  B("hỏi [Nhập L] và đợi", "đặt l thành (trả lời)", "hỏi [Nhập R] và đợi", "đặt r thành (trả lời)",
    "đặt Tong thành (0)", "đặt i thành (l)",
    "lặp lại cho đến khi ((i) > (r))", ".thay đổi Tong một lượng (i)", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-chinh-phuong-doan", "nc", "Chính phương trong đoạn",
  "Đếm số chính phương từ L đến R, kể cả hai đầu. Số 1 là chính phương.",
  "đếm số chính phương từ L đến R", "lr", LR,
  "def isqrt(x):\n    lo = 0\n    hi = x\n    while lo < hi:\n        mid = (lo + hi + 1) // 2\n        if mid * mid <= x:\n            lo = mid\n        else:\n            hi = mid - 1\n    return lo\nprint(isqrt(r) - isqrt(l - 1))",
  "const isqrt = (x) => { let lo = 0n; let hi = x; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= x) lo = mid; else hi = mid - 1n; } return lo; }; const out = isqrt(r) - isqrt(l - 1n);",
  B("hỏi [Nhập L] và đợi", "đặt l thành (trả lời)", "hỏi [Nhập R] và đợi", "đặt r thành (trả lời)",
    "đặt Tong thành (0)", "đặt x thành (1)",
    "lặp lại cho đến khi (((x) * (x)) > (r))",
    ".nếu (((x) * (x)) > ((l) - (1))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))
lock_nc()

Q("so-cach-gom-tien", "nc", "Số cách gom tiền",
  "Có các tờ 1 đồng, 5 đồng và 10 đồng, dùng bao nhiêu tờ cũng được. Thứ tự các tờ không làm đổi cách. Đếm số cách gom đúng n đồng.",
  "đếm số cách gom n đồng", "n", N3,
  "dp = [0] * (n + 1)\ndp[0] = 1\nfor coin in (1, 5, 10):\n    for x in range(coin, n + 1):\n        dp[x] += dp[x - coin]\nprint(dp[n])",
  "const dp = Array.from({length: Number(n) + 1}, () => 0n); dp[0] = 1n; for (const coin of [1n, 5n, 10n]) for (let x = coin; x <= n; x++) dp[Number(x)] += dp[Number(x - coin)]; const out = dp[Number(n)];",
  upto([".thay đổi Tong một lượng (1)"]))

Q("so-doi-xung-k-chu", "de", "Số đối xứng k chữ số",
  "Số có đúng k chữ số và đọc xuôi giống đọc ngược, không có chữ số 0 ở đầu. Có đúng 9 nhân 10 mũ phần nguyên của (k trừ 1) chia 2 số như vậy.",
  "đếm số đối xứng có đúng k chữ số", "n", N30,
  "print(9 * 10 ** ((n - 1) // 2))",
  "const out = 9n * 10n ** ((n - 1n) / 2n);",
  sc_n("((9) * (làm tròn xuống ((10) lũy thừa (làm tròn xuống (((n) - (1)) / (2))))))"))

Q("dem-so-uoc", "tb", "Đếm số ước",
  "Đếm số ước dương của n. Số 1 có đúng một ước là chính nó.",
  "đếm số ước dương của n", "n", N6,
  "c = 0\ni = 1\nwhile i * i <= n:\n    if n % i == 0:\n        c += 1 if i * i == n else 2\n    i += 1\nprint(c)",
  "let c = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) c += i * i === n ? 1n : 2n; const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi (((i) * (i)) > (n))",
    ".nếu (((n) chia lấy dư (i)) = (0)) thì",
    "..thay đổi Tong một lượng (1)",
    "..nếu không (((i) * (i)) = (n)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-uoc-le", "tb", "Đếm ước lẻ",
  "Đếm số ước dương lẻ của n.",
  "đếm số ước lẻ của n", "n", N6,
  "c = 0\ni = 1\nwhile i <= n:\n    if n % i == 0 and i % 2 == 1:\n        c += 1\n    i += 1\nprint(c)",
  "let c = 0n; for (let i = 1n; i <= n; i++) if (n % i === 0n && i % 2n === 1n) c++; const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi ((i) > (n))",
    ".nếu ((((n) chia lấy dư (i)) = (0)) và (((i) chia lấy dư (2)) = (1))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-uoc-chan", "tb", "Đếm ước chẵn",
  "Đếm số ước dương chẵn của n. Nếu n lẻ thì in 0.",
  "đếm số ước chẵn của n", "n", N6,
  "c = 0\ni = 1\nwhile i <= n:\n    if n % i == 0 and i % 2 == 0:\n        c += 1\n    i += 1\nprint(c)",
  "let c = 0n; for (let i = 1n; i <= n; i++) if (n % i === 0n && i % 2n === 0n) c++; const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi ((i) > (n))",
    ".nếu ((((n) chia lấy dư (i)) = (0)) và (((i) chia lấy dư (2)) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("bac-mu-lon", "tb", "Bậc mũ lớn",
  "Phân tích n thành thừa số nguyên tố. In số mũ lớn nhất. Số 1 không có thừa số nguyên tố nên in 0.",
  "cho biết số mũ lớn nhất trong phân tích n", "n", N6,
  "x = n\nbest = 0\ni = 2\nwhile i * i <= x:\n    e = 0\n    while x % i == 0:\n        x //= i\n        e += 1\n    if e > best:\n        best = e\n    i += 1\nif x > 1 and best < 1:\n    best = 1\nprint(best)",
  "let x = n; let best = 0n; let i = 2n; while (i * i <= x) { let e = 0n; while (x % i === 0n) { x /= i; e++; } if (e > best) best = e; i++; } if (x > 1n && best < 1n) best = 1n; const out = best;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt best thành (0)", "đặt i thành (2)",
    "lặp lại cho đến khi (((i) * (i)) > (n))",
    ".đặt e thành (0)",
    ".lặp lại cho đến khi (không (((n) chia lấy dư (i)) = (0)))",
    "..đặt n thành (làm tròn xuống ((n) / (i)))", "..thay đổi e một lượng (1)",
    ".(hết lặp)",
    ".nếu ((e) > (best)) thì", "..đặt best thành (e)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "nếu ((n) > (1)) thì", ".nếu ((best) < (1)) thì", "..đặt best thành (1)", ".(hết nếu)", "(hết nếu)",
    "nói (best)"))

Q("dem-cap-tong-chan", "tb", "Cặp có tổng chẵn",
  "Đếm số cặp số khác nhau từ 1 đến n mà tổng hai số là số chẵn. Hai số cùng chẵn hoặc cùng lẻ thì tổng chẵn.",
  "đếm số cặp có tổng chẵn", "n", N6,
  "odd = (n + 1) // 2\neven = n // 2\nprint(odd * (odd - 1) // 2 + even * (even - 1) // 2)",
  "const odd = (n + 1n) / 2n; const even = n / 2n; const out = odd * (odd - 1n) / 2n + even * (even - 1n) / 2n;",
  sc_n("((làm tròn xuống ((((n) + (1)) / (2)) * ((làm tròn xuống (((n) + (1)) / (2))) - (1))) / (2))) + (làm tròn xuống (((làm tròn xuống ((n) / (2))) * ((làm tròn xuống ((n) / (2))) - (1))) / (2))))"))

Q("dem-cap-tong-le", "tb", "Cặp có tổng lẻ",
  "Đếm số cặp số khác nhau từ 1 đến n mà tổng hai số là số lẻ. Một số chẵn và một số lẻ thì tổng lẻ.",
  "đếm số cặp có tổng lẻ", "n", N6,
  "odd = (n + 1) // 2\neven = n // 2\nprint(odd * even)",
  "const odd = (n + 1n) / 2n; const even = n / 2n; const out = odd * even;",
  sc_n("((làm tròn xuống (((n) + (1)) / (2))) * (làm tròn xuống ((n) / (2))))"))

Q("dem-bo-ba-chia-ba", "nc", "Bộ ba chia hết cho ba",
  "Chọn ba số khác nhau từ 1 đến n. Đếm số cách chọn để tổng chia hết cho 3. Thứ tự trong bộ ba không quan trọng.",
  "đếm số bộ ba có tổng chia hết cho 3", "n", N6,
  "c0 = n // 3\nc1 = (n + 2) // 3\nc2 = (n + 1) // 3\ndef C3(x):\n    return x * (x - 1) * (x - 2) // 6\nprint(C3(c0) + C3(c1) + C3(c2) + c0 * c1 * c2)",
  "const c0 = n / 3n; const c1 = (n + 2n) / 3n; const c2 = (n + 1n) / 2n * 0n + (n + 1n) / 3n; const C3 = (x) => x * (x - 1n) * (x - 2n) / 6n; const out = C3(c0) + C3(c1) + C3(c2) + c0 * c1 * c2;",
  sc_n("(0)"))
lock_nc()

Q("nghiem-ba-so", "tb", "Nghiệm ba số",
  "Đếm số bộ ba số tự nhiên x, y, z, có thể bằng 0, sao cho x cộng y cộng z bằng n. Hai bộ khác thứ tự được tính khác nhau.",
  "đếm số nghiệm tự nhiên của x + y + z = n", "n", N6,
  "print((n + 1) * (n + 2) // 2)",
  "const out = (n + 1n) * (n + 2n) / 2n;",
  sc_n("làm tròn xuống ((((n) + (1)) * ((n) + (2))) / (2))"))

Q("mu-trong-giai-thua", "nc", "Mũ trong giai thừa",
  "Cho n và p, với p lớn hơn 1. Cộng n chia p, rồi n chia p nhân p, rồi tiếp tục cho đến khi lũy thừa vượt n. Nếu p nhỏ hơn 2 thì in 0.",
  "tính tổng các thương n chia lũy thừa của p", "ab", AB2,
  "e = 0\nif b > 1:\n    pk = b\n    while pk <= a:\n        e += a // pk\n        if pk > a // b:\n            break\n        pk *= b\nprint(e)",
  "let e = 0n; if (b > 1n) { let pk = b; while (pk <= a) { e += a / pk; if (pk > a / b) break; pk *= b; } } const out = e;",
  B("hỏi [Nhập n] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập p] và đợi", "đặt b thành (trả lời)",
    "đặt e thành (0)", "đặt pk thành (b)",
    "nếu ((b) > (1)) thì",
    ".lặp lại cho đến khi ((pk) > (a))",
    "..thay đổi e một lượng (làm tròn xuống ((a) / (pk)))",
    "..đặt pk thành ((pk) * (b))",
    ".(hết lặp)",
    "(hết nếu)", "nói (e)"))
lock_nc()

Q("dem-khong-lap-chu", "tb", "Số không lặp chữ số",
  "Đếm các số từ 1 đến n mà các chữ số đôi một khác nhau.",
  "đếm số không có chữ số lặp", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    seen = 0\n    ok = 1\n    while y:\n        d = y % 10\n        if seen & (1 << d):\n            ok = 0\n        seen |= 1 << d\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let seen = 0n; let ok = 1n; while (y > 0n) { const d = y % 10n; const bit = 1n << d; if ((seen & bit) !== 0n) ok = 0n; seen |= bit; y /= 10n; } c += ok; } const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-toan-chu-chan", "tb", "Số toàn chữ chẵn",
  "Đếm các số từ 1 đến n mà mọi chữ số đều chẵn. Chữ số 0 là chữ số chẵn.",
  "đếm số có toàn chữ số chẵn", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    ok = 1\n    while y:\n        if (y % 10) % 2 == 1:\n            ok = 0\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let ok = 1n; while (y > 0n) { if ((y % 10n) % 2n === 1n) ok = 0n; y /= 10n; } c += ok; } const out = c;",
  upto([".đặt y thành (i)", ".đặt ok thành (1)", ".lặp lại cho đến khi ((y) = (0))", "..nếu ((((y) chia lấy dư (10)) chia lấy dư (2)) = (1)) thì", "...đặt ok thành (0)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".thay đổi Tong một lượng (ok)"]))

Q("dem-toan-chu-le", "tb", "Số toàn chữ lẻ",
  "Đếm các số từ 1 đến n mà mọi chữ số đều lẻ.",
  "đếm số có toàn chữ số lẻ", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    ok = 1\n    while y:\n        if (y % 10) % 2 == 0:\n            ok = 0\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let ok = 1n; while (y > 0n) { if ((y % 10n) % 2n === 0n) ok = 0n; y /= 10n; } c += ok; } const out = c;",
  upto([".đặt y thành (i)", ".đặt ok thành (1)", ".lặp lại cho đến khi ((y) = (0))", "..nếu ((((y) chia lấy dư (10)) chia lấy dư (2)) = (0)) thì", "...đặt ok thành (0)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".thay đổi Tong một lượng (ok)"]))

Q("dem-chu-tang", "tb", "Số chữ số tăng",
  "Đếm các số từ 1 đến n mà các chữ số tăng nghiêm ngặt từ trái sang phải.",
  "đếm số có chữ số tăng nghiêm ngặt", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    prev = 10\n    ok = 1\n    while y:\n        d = y % 10\n        if d >= prev:\n            ok = 0\n        prev = d\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let prev = 10n; let ok = 1n; while (y > 0n) { const d = y % 10n; if (d >= prev) ok = 0n; prev = d; y /= 10n; } c += ok; } const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-hanh-phuc-den", "nc", "Đếm số hạnh phúc",
  "Một số hạnh phúc khi thay nó bằng tổng bình phương các chữ số, lặp lại, rồi tới 1. Đếm các số hạnh phúc từ 1 đến n.",
  "đếm số hạnh phúc không vượt quá n", "n", N2,
  "def happy(x):\n    seen = set()\n    while x != 1 and x not in seen:\n        seen.add(x)\n        s = 0\n        while x:\n            d = x % 10\n            s += d * d\n            x //= 10\n        x = s\n    return 1 if x == 1 else 0\nprint(sum(happy(x) for x in range(1, n + 1)))",
  "const happy = (start) => { let x = start; const seen = new Set(); while (x !== 1n && !seen.has(x)) { seen.add(x); let s = 0n; let y = x; while (y > 0n) { const d = y % 10n; s += d * d; y /= 10n; } x = s; } return x === 1n ? 1n : 0n; }; let c = 0n; for (let x = 1n; x <= n; x++) c += happy(x); const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-fibonacci-khong-vuot", "tb", "Đếm Fibonacci không vượt",
  "Dãy Fibonacci bắt đầu 1, 1, rồi mỗi số sau bằng tổng hai số trước. Đếm các giá trị khác nhau trong dãy mà không vượt quá n.",
  "đếm số Fibonacci khác nhau không vượt quá n", "n", N6,
  "a = b = 1\nvals = {1}\nwhile a + b <= n:\n    a, b = b, a + b\n    vals.add(b)\nprint(len(vals) if n >= 1 else 0)",
  "const vals = new Set(); if (n >= 1n) { vals.add(1n); let a = 1n; let b = 1n; while (a + b <= n) { const nxt = a + b; a = b; b = nxt; vals.add(b); } } const out = BigInt(vals.size);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)",
    "nếu ((n) > (0)) thì", ".đặt Tong thành (1)", "(hết nếu)",
    "đặt a thành (1)", "đặt b thành (1)",
    "lặp lại cho đến khi (((a) + (b)) > (n))",
    ".đặt t thành ((a) + (b))", ".đặt a thành (b)", ".đặt b thành (t)", ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

Q("dem-chinh-phuong-chan", "tb", "Chính phương chẵn",
  "Đếm các số chính phương dương chẵn không vượt quá n. Đó là 4, 16, 36 và các số (2k) nhân (2k).",
  "đếm số chính phương chẵn không vượt quá n", "n", N6,
  "c = 0\nk = 1\nwhile 4 * k * k <= n:\n    c += 1\n    k += 1\nprint(c)",
  "let c = 0n; let k = 1n; while (4n * k * k <= n) { c++; k++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt k thành (1)",
    "lặp lại cho đến khi ((((4) * (k)) * (k)) > (n))", ".thay đổi Tong một lượng (1)", ".thay đổi k một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-uoc-chinh-phuong", "tb", "Ước chính phương",
  "Đếm số ước dương của n mà bản thân ước đó là số chính phương.",
  "đếm số ước chính phương của n", "n", N6,
  "c = 0\ni = 1\nwhile i * i <= n:\n    if n % (i * i) == 0:\n        c += 1\n    i += 1\nprint(c)",
  "let c = 0n; for (let i = 1n; i * i <= n; i++) if (n % (i * i) === 0n) c++; const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi (((i) * (i)) > (n))",
    ".nếu (((n) chia lấy dư ((i) * (i))) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-hoan-hao-den", "nc", "Đếm số hoàn hảo",
  "Số hoàn hảo bằng tổng các ước dương nhỏ hơn chính nó. Đếm các số hoàn hảo từ 1 đến n.",
  "đếm số hoàn hảo không vượt quá n", "n", N2,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    i = 1\n    while i * i <= x:\n        if x % i == 0:\n            if i < x:\n                s += i\n            other = x // i\n            if other != i and other < x:\n                s += other\n        i += 1\n    if x > 1 and s == x:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (x > 1n && s === x) c++; } const out = c;",
  upto([".thay đổi Tong một lượng (0)"]))

Q("dem-so-thieu", "nc", "Đếm số thiếu",
  "Số thiếu là số lớn hơn tổng các ước dương nhỏ hơn nó. Đếm các số thiếu từ 1 đến n. Số 1 được tính là số thiếu.",
  "đếm số thiếu không vượt quá n", "n", N2,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    i = 1\n    while i * i <= x:\n        if x % i == 0:\n            if i < x:\n                s += i\n            other = x // i\n            if other != i and other < x:\n                s += other\n        i += 1\n    if s < x:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (s < x) c++; } const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-so-du-thua", "nc", "Đếm số dư thừa",
  "Số dư thừa là số nhỏ hơn tổng các ước dương nhỏ hơn nó. Đếm các số dư thừa từ 1 đến n.",
  "đếm số dư thừa không vượt quá n", "n", N2,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    i = 1\n    while i * i <= x:\n        if x % i == 0:\n            if i < x:\n                s += i\n            other = x // i\n            if other != i and other < x:\n                s += other\n        i += 1\n    if s > x:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (s > x) c++; } const out = c;",
  upto([".thay đổi Tong một lượng (0)"]))

Q("tong-phi-den-n", "nc", "Tổng phi đến n",
  "Với mỗi số từ 1 đến n, đếm các số không lớn hơn nó và nguyên tố cùng nhau với nó. Cộng các kết quả đó lại. Với số 1 thì kết quả riêng là 1.",
  "tính tổng hàm phi từ 1 đến n", "n", N5,
  "phi = list(range(n + 1))\nfor i in range(2, n + 1):\n    if phi[i] == i:\n        for j in range(i, n + 1, i):\n            phi[j] = phi[j] // i * (i - 1)\nprint(sum(phi[1:]))",
  "const nn = Number(n); const phi = Array.from({length: nn + 1}, (_, i) => BigInt(i)); for (let i = 2; i <= nn; i++) if (phi[i] === BigInt(i)) { for (let j = i; j <= nn; j += i) phi[j] = phi[j] / BigInt(i) * BigInt(i - 1); } let s = 0n; for (let i = 1; i <= nn; i++) s += phi[i]; const out = s;",
  upto([".thay đổi Tong một lượng (i)"]))

Q("dem-cap-nguyen-to-cung", "nc", "Cặp nguyên tố cùng nhau",
  "Đếm số cặp 1 ≤ x ≤ y ≤ n sao cho ước chung lớn nhất của x và y bằng 1.",
  "đếm số cặp nguyên tố cùng nhau", "n", ("n", 1, 250),
  "def g(x, y):\n    while y:\n        x, y = y, x % y\n    return x\nc = 0\nfor x in range(1, n + 1):\n    for y in range(x, n + 1):\n        if g(x, y) == 1:\n            c += 1\nprint(c)",
  "const g = (x0, y0) => { let x = x0; let y = y0; while (y) { const t = x % y; x = y; y = t; } return x; }; let c = 0n; for (let x = 1n; x <= n; x++) for (let y = x; y <= n; y++) if (g(x, y) === 1n) c++; const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-doi-xung-den-n", "tb", "Số đối xứng đến n",
  "Đếm các số từ 1 đến n đọc xuôi giống đọc ngược.",
  "đếm số đối xứng không vượt quá n", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    if str(x) == str(x)[::-1]:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { const t = x.toString(); let ok = true; for (let i = 0; i < t.length; i++) if (t[i] !== t[t.length - 1 - i]) ok = false; if (ok) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt dao thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..đặt dao thành (((dao) * (10)) + ((y) chia lấy dư (10)))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu ((dao) = (i)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-bat-dau-bang-1", "tb", "Số bắt đầu bằng 1",
  "Đếm các số từ 1 đến n có chữ số trái nhất bằng 1.",
  "đếm số bắt đầu bằng chữ số 1", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    while y >= 10:\n        y //= 10\n    if y == 1:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; while (y >= 10n) y /= 10n; if (y === 1n) c++; } const out = c;",
  upto([".đặt y thành (i)", ".lặp lại cho đến khi ((y) < (10))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu ((y) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-ket-thuc-bang-1", "de", "Số kết thúc bằng 1",
  "Đếm các số từ 1 đến n có chữ số hàng đơn vị bằng 1.",
  "đếm số kết thúc bằng 1", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    if x % 10 == 1:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) if (x % 10n === 1n) c++; const out = c;",
  upto([".nếu (((i) chia lấy dư (10)) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-chu-so-1", "tb", "Đếm chữ số một",
  "Đếm tổng số lần chữ số 1 xuất hiện khi viết mọi số từ 1 đến n. Không thêm chữ số 0 ở đầu.",
  "đếm số lần chữ số 1 xuất hiện", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    while y:\n        if y % 10 == 1:\n            c += 1\n        y //= 10\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; while (y > 0n) { if (y % 10n === 1n) c++; y /= 10n; } } const out = c;",
  upto([".đặt y thành (i)", ".lặp lại cho đến khi ((y) = (0))", "..nếu (((y) chia lấy dư (10)) = (1)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)"]))

Q("dem-chu-so-0-giua", "tb", "Đếm chữ số không",
  "Đếm tổng số lần chữ số 0 xuất hiện khi viết mọi số từ 1 đến n. Không đếm chữ số 0 giả ở đầu.",
  "đếm số lần chữ số 0 xuất hiện", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    while y:\n        if y % 10 == 0:\n            c += 1\n        y //= 10\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; while (y > 0n) { if (y % 10n === 0n) c++; y /= 10n; } } const out = c;",
  upto([".đặt y thành (i)", ".lặp lại cho đến khi ((y) = (0))", "..nếu (((y) chia lấy dư (10)) = (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)"]))

Q("dem-chia-ba-du-mot", "de", "Chia ba dư một",
  "Đếm các số từ 1 đến n chia 3 dư 1.",
  "đếm số chia 3 dư 1", "n", N6,
  "print((n + 2) // 3)",
  "const out = (n + 2n) / 3n;",
  sc_n("làm tròn xuống (((n) + (2)) / (3))"))

Q("tong-chia-ba-du-mot", "tb", "Tổng chia ba dư một",
  "Cộng các số từ 1 đến n chia 3 dư 1. Nếu không có số nào thì in 0.",
  "tính tổng các số chia 3 dư 1", "n", N6,
  "k = (n + 2) // 3\nprint(k * (3 * k - 1) // 2)",
  "const k = (n + 2n) / 3n; const out = k * (3n * k - 1n) / 2n;",
  sc_n("làm tròn xuống (((làm tròn xuống (((n) + (2)) / (3))) * (((3) * (làm tròn xuống (((n) + (2)) / (3)))) - (1))) / (2))"))

Q("cach-buoc-mot-hai-ba", "tb", "Cách bước một hai ba",
  "Một cầu thang có n bậc. Mỗi bước được bước 1, 2 hoặc 3 bậc. Hai cách khác thứ tự bước được tính khác nhau. Đếm số cách lên đúng n bậc.",
  "đếm số cách bước lên n bậc", "n", N35,
  "dp = [0] * (n + 1)\ndp[0] = 1\nfor i in range(1, n + 1):\n    for step in (1, 2, 3):\n        if i >= step:\n            dp[i] += dp[i - step]\nprint(dp[n])",
  "const nn = Number(n); const dp = Array.from({length: nn + 1}, () => 0n); dp[0] = 1n; for (let i = 1; i <= nn; i++) for (const step of [1, 2, 3]) if (i >= step) dp[i] += dp[i - step]; const out = dp[nn];",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "xoá hết các mục của [Dp]", "thêm (1) vào cuối [Dp]",
    "đặt i thành (1)", "lặp lại (n) lần",
    ".đặt s thành (0)",
    ".nếu ((i) > (0)) thì", "..thay đổi s một lượng (mục (i) của [Dp])", ".(hết nếu)",
    ".nếu ((i) > (1)) thì", "..thay đổi s một lượng (mục ((i) - (1)) của [Dp])", ".(hết nếu)",
    ".nếu ((i) > (2)) thì", "..thay đổi s một lượng (mục ((i) - (2)) của [Dp])", ".(hết nếu)",
    ".thêm (s) vào cuối [Dp]", ".thay đổi i một lượng (1)",
    "(hết lặp)", "nói (mục ((n) + (1)) của [Dp])"))

Q("so-phan-tich", "nc", "Số cách phân tích",
  "Phân tích n thành tổng các số nguyên dương, không kể thứ tự. Số 1 chỉ có một cách. Đếm số cách.",
  "đếm số cách phân tích n", "n", N45,
  "dp = [0] * (n + 1)\ndp[0] = 1\nfor coin in range(1, n + 1):\n    for x in range(coin, n + 1):\n        dp[x] += dp[x - coin]\nprint(dp[n])",
  "const nn = Number(n); const dp = Array.from({length: nn + 1}, () => 0n); dp[0] = 1n; for (let coin = 1; coin <= nn; coin++) for (let x = coin; x <= nn; x++) dp[x] += dp[x - coin]; const out = dp[nn];",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-dung-ba-uoc", "tb", "Đúng ba ước",
  "Số có đúng ba ước dương là bình phương của một số nguyên tố. Đếm các số như vậy không vượt quá n.",
  "đếm số có đúng ba ước không vượt quá n", "n", N6,
  "def P(x):\n    if x < 2:\n        return 0\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            return 0\n        i += 1\n    return 1\nc = 0\nx = 2\nwhile x * x <= n:\n    c += P(x)\n    x += 1\nprint(c)",
  "const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let c = 0n; for (let x = 2n; x * x <= n; x++) c += P(x); const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (2)",
    "lặp lại cho đến khi (((x) * (x)) > (n))",
    ".đặt ok thành (1)", ".đặt i thành (2)",
    ".lặp lại cho đến khi ((((i) * (i)) > (x)) hoặc ((ok) = (0)))",
    "..nếu (((x) chia lấy dư (i)) = (0)) thì", "...đặt ok thành (0)", "..(hết nếu)",
    "..thay đổi i một lượng (1)", ".(hết lặp)",
    ".thay đổi Tong một lượng (ok)", ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-cap-pitago", "nc", "Cặp Pitago",
  "Đếm số bộ ba 1 ≤ a ≤ b < c ≤ n sao cho a nhân a cộng b nhân b bằng c nhân c.",
  "đếm số bộ ba Pitago có cạnh huyền không quá n", "n", PIT,
  "ans = 0\nfor c in range(5, n + 1):\n    for a in range(1, c):\n        bb = c * c - a * a\n        lo = 1\n        hi = c - 1\n        b = 0\n        while lo <= hi:\n            mid = (lo + hi) // 2\n            if mid * mid == bb:\n                b = mid\n                break\n            if mid * mid < bb:\n                lo = mid + 1\n            else:\n                hi = mid - 1\n        if a <= b and b < c and a * a + b * b == c * c:\n            ans += 1\nprint(ans)",
  "let ans = 0n; for (let c = 5n; c <= n; c++) for (let a = 1n; a < c; a++) { const bb = c * c - a * a; let lo = 1n; let hi = c - 1n; let b = 0n; while (lo <= hi) { const mid = (lo + hi) / 2n; if (mid * mid === bb) { b = mid; break; } if (mid * mid < bb) lo = mid + 1n; else hi = mid - 1n; } if (a <= b && b < c && a * a + b * b === c * c) ans++; } const out = ans;",
  upto([".thay đổi Tong một lượng (0)"]))

Q("dem-tong-hai-binh", "tb", "Tổng hai bình phương",
  "Đếm số cách viết n thành x nhân x cộng y nhân y với 0 ≤ x ≤ y. Thứ tự x, y không đổi cách nếu đã sắp x không lớn hơn y.",
  "đếm số cách viết n thành tổng hai bình phương", "n", N6,
  "ans = 0\nx = 0\nwhile x * x <= n:\n    y = x\n    while x * x + y * y <= n:\n        if x * x + y * y == n:\n            ans += 1\n        y += 1\n    x += 1\nprint(ans)",
  "let ans = 0n; for (let x = 0n; x * x <= n; x++) for (let y = x; x * x + y * y <= n; y++) if (x * x + y * y === n) ans++; const out = ans;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (0)",
    "lặp lại cho đến khi (((x) * (x)) > (n))",
    ".đặt y thành (x)",
    ".lặp lại cho đến khi ((((x) * (x)) + ((y) * (y))) > (n))",
    "..nếu ((((x) * (x)) + ((y) * (y))) = (n)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    "..thay đổi y một lượng (1)",
    ".(hết lặp)",
    ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-tu-hinh-den", "tb", "Đếm số tự hình",
  "Số tự hình là số xuất hiện ở cuối bình phương của chính nó. Đếm các số tự hình từ 1 đến n.",
  "đếm số tự hình không vượt quá n", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    sq = x * x\n    m = 1\n    t = x\n    while t:\n        m *= 10\n        t //= 10\n    if sq % m == x:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let m = 1n; let t = x; while (t > 0n) { m *= 10n; t /= 10n; } if ((x * x) % m === x) c++; } const out = c;",
  upto([".đặt m thành (1)", ".đặt t thành (i)", ".lặp lại cho đến khi ((t) = (0))", "..đặt m thành ((m) * (10))", "..đặt t thành (làm tròn xuống ((t) / (10)))", ".(hết lặp)", ".nếu (((((i) * (i)) chia lấy dư (m)) = (i))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("so-mu-cua-nam", "tb", "Số mũ của năm",
  "Đếm số lần chia hết n cho 5 cho đến khi không còn chia hết. Nếu n không chia hết cho 5 thì in 0.",
  "đếm số lần chia n cho 5", "n", N6,
  "c = 0\nx = n\nwhile x % 5 == 0 and x > 0:\n    x //= 5\n    c += 1\nprint(c)",
  "let c = 0n; let x = n; while (x % 5n === 0n && x > 0n) { x /= 5n; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)",
    "lặp lại cho đến khi (không (((n) chia lấy dư (5)) = (0)))",
    ".đặt n thành (làm tròn xuống ((n) / (5)))", ".thay đổi Tong một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-xen-ke-chan-le", "tb", "Số xen kẽ chẵn lẻ",
  "Đếm các số từ 1 đến n mà các chữ số lần lượt đổi tính chẵn lẻ. Số một chữ số luôn được tính.",
  "đếm số có chữ số xen kẽ chẵn lẻ", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    prev = -1\n    ok = 1\n    digs = []\n    while y:\n        digs.append(y % 10)\n        y //= 10\n    digs.reverse()\n    for i in range(1, len(digs)):\n        if digs[i] % 2 == digs[i - 1] % 2:\n            ok = 0\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { const digs = []; let y = x; while (y > 0n) { digs.push(y % 10n); y /= 10n; } digs.reverse(); let ok = 1n; for (let i = 1; i < digs.length; i++) if ((digs[i] % 2n) === (digs[i - 1] % 2n)) ok = 0n; c += ok; } const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("dem-chu-so-bang-nhau", "de", "Chữ số bằng nhau",
  "Đếm các số từ 1 đến n mà mọi chữ số giống nhau, như 7, 11, 55 hoặc 222.",
  "đếm số có các chữ số bằng nhau", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    d = y % 10\n    ok = 1\n    while y:\n        if y % 10 != d:\n            ok = 0\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; const d = y % 10n; let ok = 1n; while (y > 0n) { if (y % 10n !== d) ok = 0n; y /= 10n; } c += ok; } const out = c;",
  upto([".đặt y thành (i)", ".đặt d thành ((i) chia lấy dư (10))", ".đặt ok thành (1)", ".lặp lại cho đến khi ((y) = (0))", "..nếu (không (((y) chia lấy dư (10)) = (d))) thì", "...đặt ok thành (0)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".thay đổi Tong một lượng (ok)"]))

Q("dem-tang-dung-mot", "tb", "Số tăng đúng một",
  "Đếm các số từ 1 đến n mà mỗi chữ số sau lớn hơn chữ số trước đúng 1, như 12, 89 hoặc 567. Số một chữ số cũng được tính.",
  "đếm số có chữ số tăng đúng một", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    digs = []\n    y = x\n    while y:\n        digs.append(y % 10)\n        y //= 10\n    digs.reverse()\n    ok = 1\n    for i in range(1, len(digs)):\n        if digs[i] != digs[i - 1] + 1:\n            ok = 0\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { const digs = []; let y = x; while (y > 0n) { digs.push(Number(y % 10n)); y /= 10n; } digs.reverse(); let ok = 1n; for (let i = 1; i < digs.length; i++) if (digs[i] !== digs[i - 1] + 1) ok = 0n; c += ok; } const out = c;",
  upto([".thay đổi Tong một lượng (1)"]))

Q("tong-lap-phuong-nho", "tb", "Tổng lập phương nhỏ",
  "Cộng các số lập phương dương không vượt quá n. Không cộng 0.",
  "tính tổng các lập phương không vượt quá n", "n", N6,
  "s = 0\nx = 1\nwhile x * x * x <= n:\n    s += x * x * x\n    x += 1\nprint(s)",
  "let s = 0n; let x = 1n; while (x * x * x <= n) { s += x * x * x; x++; } const out = s;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (1)",
    "lặp lại cho đến khi (((x) * (x)) * (x) > (n))", ".thay đổi Tong một lượng (((x) * (x)) * (x))", ".thay đổi x một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("cap-nguyen-to-sinh-doi", "nc", "Cặp nguyên tố sinh đôi",
  "Hai số nguyên tố hơn kém nhau 2 được gọi là một cặp sinh đôi. Đếm số cặp mà số lớn hơn không vượt quá n.",
  "đếm số cặp nguyên tố sinh đôi không vượt quá n", "n", N2,
  "def P(x):\n    if x < 2:\n        return 0\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            return 0\n        i += 1\n    return 1\nc = 0\nfor x in range(3, n + 1):\n    if P(x) and P(x - 2):\n        c += 1\nprint(c)",
  "const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let c = 0n; for (let x = 3n; x <= n; x++) if (P(x) === 1n && P(x - 2n) === 1n) c++; const out = c;",
  upto([".thay đổi Tong một lượng (0)"]))

Q("dem-tong-chu-chan", "tb", "Tổng chữ số chẵn",
  "Đếm các số từ 1 đến n có tổng chữ số là số chẵn.",
  "đếm số có tổng chữ số chẵn", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    y = x\n    while y:\n        s += y % 10\n        y //= 10\n    if s % 2 == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; let y = x; while (y > 0n) { s += y % 10n; y /= 10n; } if (s % 2n === 0n) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt s thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..thay đổi s một lượng ((y) chia lấy dư (10))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu (((s) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-tong-chu-chia-ba", "tb", "Tổng chữ số chia ba",
  "Đếm các số từ 1 đến n có tổng chữ số chia hết cho 3.",
  "đếm số có tổng chữ số chia hết cho 3", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    y = x\n    while y:\n        s += y % 10\n        y //= 10\n    if s % 3 == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; let y = x; while (y > 0n) { s += y % 10n; y /= 10n; } if (s % 3n === 0n) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt s thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..thay đổi s một lượng ((y) chia lấy dư (10))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu (((s) chia lấy dư (3)) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-so-co-chu-0", "tb", "Số có chữ số không",
  "Đếm các số từ 1 đến n có ít nhất một chữ số 0.",
  "đếm số có chứa chữ số 0", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    ok = 0\n    while y:\n        if y % 10 == 0:\n            ok = 1\n        y //= 10\n    c += ok\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let ok = 0n; while (y > 0n) { if (y % 10n === 0n) ok = 1n; y /= 10n; } c += ok; } const out = c;",
  upto([".đặt y thành (i)", ".đặt ok thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..nếu (((y) chia lấy dư (10)) = (0)) thì", "...đặt ok thành (1)", "..(hết nếu)", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".thay đổi Tong một lượng (ok)"]))

Q("so-chu-nhat", "tb", "Số chủ nhật",
  "Có a ngày liên tiếp. Ngày đầu là thứ b, với 0 là chủ nhật và 6 là thứ bảy, rồi lặp lại. Đếm số ngày chủ nhật.",
  "đếm số ngày chủ nhật", "ab", AB,
  "first = (7 - b % 7) % 7\nprint(0 if first >= a else (a - first - 1) // 7 + 1)",
  "const first = (7n - (b % 7n)) % 7n; const out = first >= a ? 0n : (a - first - 1n) / 7n + 1n;",
  B("hỏi [Nhập số ngày] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập thứ bắt đầu] và đợi", "đặt b thành (trả lời)",
    "đặt first thành (((7) - ((b) chia lấy dư (7))) chia lấy dư (7))",
    "đặt kq thành (0)",
    "nếu ((first) < (a)) thì", ".đặt kq thành ((làm tròn xuống ((((a) - (first)) - (1)) / (7))) + (1))", "(hết nếu)",
    "nói (kq)"))

Q("so-k-chu-chia-ba", "de", "Số k chữ số chia ba",
  "Đếm các số có đúng k chữ số và chia hết cho 3. Không tính số 0 ở đầu. Kết quả bằng 3 nhân 10 mũ (k trừ 1).",
  "đếm số có đúng k chữ số chia hết cho 3", "n", N12,
  "print(3 * 10 ** (n - 1))",
  "const out = 3n * 10n ** (n - 1n);",
  sc_n("((3) * (làm tròn xuống ((10) lũy thừa ((n) - (1)))))"))

Q("so-k-chu-chia-chin", "de", "Số k chữ số chia chín",
  "Đếm các số có đúng k chữ số và chia hết cho 9. Kết quả bằng 10 mũ (k trừ 1).",
  "đếm số có đúng k chữ số chia hết cho 9", "n", N12,
  "print(10 ** (n - 1))",
  "const out = 10n ** (n - 1n);",
  sc_n("làm tròn xuống ((10) lũy thừa ((n) - (1)))"))

Q("dem-bit-chan", "tb", "Số bit chẵn",
  "Đếm các số từ 1 đến n có số chữ số 1 trong dạng nhị phân là số chẵn.",
  "đếm số có số bit 1 chẵn", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    bits = 0\n    while y:\n        bits += y % 2\n        y //= 2\n    if bits % 2 == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let bits = 0n; while (y > 0n) { bits += y % 2n; y /= 2n; } if (bits % 2n === 0n) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt bits thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..thay đổi bits một lượng ((y) chia lấy dư (2))", "..đặt y thành (làm tròn xuống ((y) / (2)))", ".(hết lặp)", ".nếu (((bits) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-lon-hon-so-dao", "tb", "Lớn hơn số đảo",
  "Đảo các chữ số của một số rồi bỏ chữ số 0 ở đầu. Đếm các số từ 1 đến n lớn hơn đúng số đảo của nó.",
  "đếm số lớn hơn số đảo của chính nó", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    y = x\n    rev = 0\n    while y:\n        rev = rev * 10 + y % 10\n        y //= 10\n    if x > rev:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let rev = 0n; while (y > 0n) { rev = rev * 10n + y % 10n; y /= 10n; } if (x > rev) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt rev thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..đặt rev thành (((rev) * (10)) + ((y) chia lấy dư (10)))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu ((i) > (rev)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-chia-het-chu-cuoi", "tb", "Chia hết cho chữ số cuối",
  "Xét các số từ 1 đến n có chữ số cuối khác 0. Đếm số nào chia hết cho chính chữ số cuối của nó.",
  "đếm số chia hết cho chữ số cuối", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    d = x % 10\n    if d != 0 and x % d == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { const d = x % 10n; if (d !== 0n && x % d === 0n) c++; } const out = c;",
  upto([".đặt d thành ((i) chia lấy dư (10))", ".nếu ((không ((d) = (0))) và (((i) chia lấy dư (d)) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-harshad-den", "tb", "Đếm số Harshad",
  "Số Harshad chia hết cho tổng chữ số của nó. Đếm các số Harshad từ 1 đến n.",
  "đếm số Harshad không vượt quá n", "n", N2,
  "c = 0\nfor x in range(1, n + 1):\n    s = 0\n    y = x\n    while y:\n        s += y % 10\n        y //= 10\n    if s > 0 and x % s == 0:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; let y = x; while (y > 0n) { s += y % 10n; y /= 10n; } if (s > 0n && x % s === 0n) c++; } const out = c;",
  upto([".đặt y thành (i)", ".đặt s thành (0)", ".lặp lại cho đến khi ((y) = (0))", "..thay đổi s một lượng ((y) chia lấy dư (10))", "..đặt y thành (làm tròn xuống ((y) / (10)))", ".(hết lặp)", ".nếu (((s) > (0)) và (((i) chia lấy dư (s)) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("tong-so-luong-uoc", "nc", "Tổng số lượng ước",
  "Với mỗi số từ 1 đến n, đếm số ước dương của nó, rồi cộng các kết quả đó.",
  "tính tổng số ước của mọi số từ 1 đến n", "n", N5,
  "s = 0\ni = 1\nwhile i <= n:\n    s += n // i\n    i += 1\nprint(s)",
  "let s = 0n; for (let i = 1n; i <= n; i++) s += n / i; const out = s;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại cho đến khi ((i) > (n))", ".thay đổi Tong một lượng (làm tròn xuống ((n) / (i)))", ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)"))

Q("dem-so-fib-chan", "tb", "Fibonacci chẵn",
  "Đếm các giá trị Fibonacci khác nhau, không vượt quá n, và là số chẵn. Dãy bắt đầu bằng 1, 1.",
  "đếm số Fibonacci chẵn không vượt quá n", "n", N6,
  "a = b = 1\nvals = set()\nif 1 <= n and 1 % 2 == 0:\n    vals.add(1)\nwhile a + b <= n:\n    a, b = b, a + b\n    if b % 2 == 0:\n        vals.add(b)\nprint(len(vals))",
  "const vals = new Set(); let a = 1n; let b = 1n; while (a + b <= n) { const nxt = a + b; a = b; b = nxt; if (b % 2n === 0n) vals.add(b.toString()); } const out = BigInt(vals.size);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt a thành (1)", "đặt b thành (1)",
    "lặp lại cho đến khi (((a) + (b)) > (n))",
    ".đặt t thành ((a) + (b))", ".đặt a thành (b)", ".đặt b thành (t)",
    ".nếu (((b) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

Q("tong-fib-chan", "tb", "Tổng Fibonacci chẵn",
  "Cộng các giá trị Fibonacci chẵn khác nhau không vượt quá n. Dãy bắt đầu bằng 1, 1.",
  "tính tổng các Fibonacci chẵn không vượt quá n", "n", N6,
  "a = b = 1\ns = 0\nseen = set()\nwhile a + b <= n:\n    a, b = b, a + b\n    if b % 2 == 0 and b not in seen:\n        seen.add(b)\n        s += b\nprint(s)",
  "let a = 1n; let b = 1n; let s = 0n; const seen = new Set(); while (a + b <= n) { const nxt = a + b; a = b; b = nxt; if (b % 2n === 0n && !seen.has(b.toString())) { seen.add(b.toString()); s += b; } } const out = s;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt a thành (1)", "đặt b thành (1)",
    "lặp lại cho đến khi (((a) + (b)) > (n))",
    ".đặt t thành ((a) + (b))", ".đặt a thành (b)", ".đặt b thành (t)",
    ".nếu (((b) chia lấy dư (2)) = (0)) thì", "..thay đổi Tong một lượng (b)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

Q("dem-buoc-cong-chu", "de", "Bước cộng chữ số",
  "Mỗi bước thay n bằng tổng các chữ số của n. Đếm số bước cho đến khi n còn một chữ số.",
  "đếm số bước cộng chữ số về một chữ số", "n", N6,
  "c = 0\nwhile n >= 10:\n    s = 0\n    while n:\n        s += n % 10\n        n //= 10\n    n = s\n    c += 1\nprint(c)",
  "let c = 0n; let x = n; while (x >= 10n) { let s = 0n; while (x > 0n) { s += x % 10n; x /= 10n; } x = s; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)",
    "lặp lại cho đến khi ((n) < (10))",
    ".đặt s thành (0)",
    ".lặp lại cho đến khi ((n) = (0))",
    "..thay đổi s một lượng ((n) chia lấy dư (10))",
    "..đặt n thành (làm tròn xuống ((n) / (10)))",
    ".(hết lặp)",
    ".đặt n thành (s)", ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

Q("dem-cach-lat-dong", "tb", "Cách lấy từ hai đầu",
  "Có n viên bi xếp một hàng, giá trị không cần nhập vì mỗi cách chỉ quan tâm số viên lấy. Mỗi lượt lấy một viên ở một trong hai đầu. Đếm số cách lấy hết n viên. Hai thứ tự đầu khác nhau là hai cách.",
  "đếm số cách lấy hết n viên từ hai đầu", "n", ("n", 1, 20),
  "dp = [[0] * n for _ in range(n)]\nfor i in range(n):\n    dp[i][i] = 1\nfor length in range(2, n + 1):\n    for i in range(n - length + 1):\n        j = i + length - 1\n        dp[i][j] = dp[i + 1][j] + dp[i][j - 1]\nprint(dp[0][n - 1])",
  "const nn = Number(n); const dp = Array.from({length: nn}, () => Array(nn).fill(0n)); for (let i = 0; i < nn; i++) dp[i][i] = 1n; for (let length = 2; length <= nn; length++) for (let i = 0; i + length <= nn; i++) { const j = i + length - 1; dp[i][j] = dp[i + 1][j] + dp[i][j - 1]; } const out = dp[0][nn - 1];",
  sc_n("(1)"))

Q("dem-chia-4-du-2", "de", "Số dư hai khi chia bốn",
  "Xét các số từ 1 đến n. Một số được đếm khi chia cho 4 được số dư 2, như 2, 6 và 10.",
  "đếm số có dư 2 khi chia cho 4", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    if x % 4 == 2:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) if (x % 4n === 2n) c++; const out = c;",
  upto([".nếu (((i) chia lấy dư (4)) = (2)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-chia-6-du-1", "de", "Số dư một khi chia sáu",
  "Xét các số từ 1 đến n. Một số được đếm khi chia cho 6 được số dư 1, như 1, 7 và 13.",
  "đếm số có dư 1 khi chia cho 6", "n", N5,
  "c = 0\nfor x in range(1, n + 1):\n    if x % 6 == 1:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= n; x++) if (x % 6n === 1n) c++; const out = c;",
  upto([".nếu (((i) chia lấy dư (6)) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)"]))

Q("dem-mu-hai-den", "tb", "Đếm lũy thừa của hai",
  "Đếm các lũy thừa của 2 không vượt quá n, bắt đầu từ 2 mũ 0 bằng 1 nếu 1 không vượt quá n.",
  "đếm số lũy thừa của 2 không vượt quá n", "n", N6,
  "c = 0\nx = 1\nwhile x <= n:\n    c += 1\n    if x > n // 2:\n        break\n    x *= 2\nprint(c)",
  "let c = 0n; let x = 1n; while (x <= n) { c++; if (x > n / 2n) break; x *= 2n; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (1)",
    "lặp lại cho đến khi ((x) > (n))",
    ".thay đổi Tong một lượng (1)",
    ".nếu ((x) > (làm tròn xuống ((n) / (2)))) thì", "..đặt x thành ((n) + (1))", ".(hết nếu)",
    ".nếu không ((x) > (n)) thì", "..đặt x thành ((x) * (2))", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))
