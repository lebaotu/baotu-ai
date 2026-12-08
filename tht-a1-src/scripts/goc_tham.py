# 64 bài tham lam. Mỗi bài một cách chọn, không trùng mô phỏng hay dãy số.
N6 = ("n", 1, 1_000_000)
N40 = ("n", 2, 40)
IV = ("iv", 1, 80, 1000)
IVD = ("iv", 1, 80, 300)
COOK = ("cook", 60, 80)
ARR = ("arr", 1, 80, 0, 100)
ARR1 = ("arr", 1, 80, 1, 80)
ARRM = ("arr", 1, 80, 0, 1439)
ARRC = ("arr", 1, 40, 0, 999)
JUMP = ("arr", 1, 120, 0, 20)
BOAT = ("arrk", 1, 80, 1, 30, 30, 200)
CAP = ("arrk", 1, 80, 1, 40, 40, 200)
ARK = ("arrk", 1, 80, 0, 100, 1, 80)
KSTR = ("kstr", 0, 8, 1, 18, "0123456789")
ST = ("str", 1, 80, "abcdefghijklmnopqrstuvwxyz")

def G(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "thamlam", diff, title, rule, ask, mode, shape, py, js, sc)

def sc_notes(notes, reset):
    lines = ["hỏi [Nhập số tiền] và đợi", "đặt n thành (trả lời)", "đặt x thành (n)", "đặt Tong thành (0)"]
    for v in notes:
        lines.append(f"thay đổi Tong một lượng (làm tròn xuống ((x) / ({v})))")
        lines.append(f"đặt x thành ((x) chia lấy dư ({v}))")
    if reset:
        lines += ["nếu ((x) > (0)) thì", ".đặt Tong thành (0)", "(hết nếu)"]
    lines.append("nói (Tong)")
    return B(*lines)

G("doi-tien-viet", "de", "Đổi tiền Việt",
  "Chỉ dùng các tờ 500000, 200000, 100000, 50000, 20000, 10000, 5000, 2000 và 1000. Luôn lấy tờ lớn nhất còn lấy được. Nếu còn tiền lẻ không đổi được thì in 0, không thì in số tờ.",
  "đếm số tờ tiền cần dùng", "n", N6,
  "notes = [500000, 200000, 100000, 50000, 20000, 10000, 5000, 2000, 1000]\nc = 0\nx = n\nfor v in notes:\n    c += x // v\n    x %= v\nprint(0 if x else c)",
  "const notes = [500000n, 200000n, 100000n, 50000n, 20000n, 10000n, 5000n, 2000n, 1000n]; let c = 0n; let x = n; for (const v of notes) { c += x / v; x %= v; } const out = x === 0n ? c : 0n;",
  sc_notes([500000, 200000, 100000, 50000, 20000, 10000, 5000, 2000, 1000], True))

G("doi-xu-mot-nam", "de", "Đổi xu một năm",
  "Có các xu 25, 10, 5 và 1. Luôn lấy xu lớn nhất còn lấy được. Mọi số tiền đều đổi được. In số xu.",
  "đếm số xu cần dùng", "n", N6,
  "c = 0\nx = n\nfor v in (25, 10, 5, 1):\n    c += x // v\n    x %= v\nprint(c)",
  "let c = 0n; let x = n; for (const v of [25n, 10n, 5n, 1n]) { c += x / v; x %= v; } const out = c;",
  sc_notes([25, 10, 5, 1], False))

G("doi-xu-bon-ba-mot", "tb", "Đổi xu bốn ba một",
  "Chỉ có xu 4, 3 và 1. Luôn lấy xu lớn nhất còn lấy được, dù cách này chưa chắc ít xu nhất. In số xu theo đúng quy tắc đó.",
  "đếm số xu khi luôn lấy xu lớn", "n", N6,
  "c = 0\nx = n\nfor v in (4, 3, 1):\n    c += x // v\n    x %= v\nprint(c)",
  "let c = 0n; let x = n; for (const v of [4n, 3n, 1n]) { c += x / v; x %= v; } const out = c;",
  sc_notes([4, 3, 1], False))

G("sua-so-sau", "de", "Sửa số sáu",
  "Được đổi đúng một chữ số 6 thành 9, chọn chữ 6 đứng trước nhất. Nếu không có chữ 6 thì giữ nguyên số. In số sau khi sửa.",
  "cho biết số sau khi sửa một chữ 6", "n", N6,
  "print(int(str(n).replace('6', '9', 1)))",
  "const out = BigInt(n.toString().replace('6', '9'));",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt x thành (n)", "đặt moi thành (0)", "đặt kq thành (0)", "đặt bit thành (1)",
    "lặp lại cho đến khi ((x) = (0))",
    ".đặt d thành ((x) chia lấy dư (10))",
    ".nếu (((d) = (6)) và ((moi) = (0))) thì", "..đặt d thành (9)", "..đặt moi thành (1)", ".(hết nếu)",
    ".thay đổi kq một lượng ((d) * (bit))",
    ".đặt bit thành ((bit) * (10))",
    ".đặt x thành (làm tròn xuống ((x) / (10)))",
    "(hết lặp)",
    "nếu ((n) = (0)) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nói (kq)"))

G("tich-be-ba", "tb", "Tích bẻ thành ba",
  "Viết n thành tổng các số nguyên dương, n ít nhất là 2, sao cho tích các số đó lớn nhất. Cách làm là dùng thật nhiều số 3. Nếu n chia 3 dư 1 thì đổi một số 3 và số 1 thành hai số 2. In tích đó.",
  "tính tích lớn nhất khi bẻ n", "n", N40,
  "if n == 2:\n    print(1)\nelif n == 3:\n    print(2)\nelif n % 3 == 0:\n    print(3 ** (n // 3))\nelif n % 3 == 1:\n    print(3 ** (n // 3 - 1) * 4)\nelse:\n    print(3 ** (n // 3) * 2)",
  "let out = 0n; if (n === 2n) out = 1n; else if (n === 3n) out = 2n; else if (n % 3n === 0n) out = 3n ** (n / 3n); else if (n % 3n === 1n) out = (3n ** (n / 3n - 1n)) * 4n; else out = (3n ** (n / 3n)) * 2n;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt kq thành (1)", "đặt x thành (n)",
    "nếu ((n) = (2)) thì", ".đặt kq thành (1)", "(hết nếu)",
    "nếu ((n) = (3)) thì", ".đặt kq thành (2)", "(hết nếu)",
    "nếu ((n) > (3)) thì",
    ".lặp lại cho đến khi ((x) < (5))",
    "..nếu (((x) chia lấy dư (3)) = (1)) thì", "...đặt kq thành ((kq) * (4))", "...đặt x thành ((x) - (4))", "..(hết nếu)",
    "..nếu không (((x) chia lấy dư (3)) = (1)) thì",
    "...nếu (((x) chia lấy dư (3)) = (2)) thì", "....đặt kq thành ((kq) * (2))", "....đặt x thành ((x) - (2))", "...(hết nếu)",
    "...nếu (((x) chia lấy dư (3)) = (0)) thì", "....đặt kq thành ((kq) * (3))", "....đặt x thành ((x) - (3))", "...(hết nếu)",
    "..(hết nếu)",
    ".(hết lặp)",
    "(hết nếu)",
    "nói (kq)"))

G("chon-viec-ket-thuc-som", "tb", "Chọn việc kết thúc sớm",
  "Mỗi việc có lúc bắt đầu và lúc kết thúc, lúc bắt đầu nhỏ hơn lúc kết thúc. Sắp các việc theo lúc kết thúc sớm dần. Nhận một việc nếu nó bắt đầu không sớm hơn lúc việc vừa nhận kết thúc. Lúc kết thúc ban đầu là 0. In số việc nhận được.",
  "đếm số việc nhận được", "iv", IV,
  "seg.sort(key=lambda t: (t[1], t[0]))\nend = 0\nc = 0\nfor l, r in seg:\n    if l >= end:\n        c += 1\n        end = r\nprint(c)",
  "const jobs = seg.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0]); let end = 0; let c = 0; for (const job of jobs) { if (job[0] >= end) { c++; end = job[1]; } } const out = BigInt(c);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt end thành (0)", "đặt i thành (1)",
    "lặp lại (n) lần",
    ".hỏi [Nhập lúc bắt đầu] và đợi", ".đặt l thành (trả lời)",
    ".hỏi [Nhập lúc kết thúc] và đợi", ".đặt r thành (trả lời)",
    ".nếu ((l) > ((end) - (1))) thì", "..thay đổi Tong một lượng (1)", "..đặt end thành (r)", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

G("chon-luc-bat-dau-som", "tb", "Chọn lúc bắt đầu sớm",
  "Quy tắc này sắp việc theo lúc bắt đầu, không theo lúc kết thúc. Nhận việc nếu lúc bắt đầu không sớm hơn lúc việc vừa nhận kết thúc. Đây là quy tắc đã nêu, không phải cách tối ưu theo lúc kết thúc. In số việc nhận được.",
  "đếm số việc theo lúc bắt đầu", "iv", IV,
  "seg.sort()\nend = 0\nc = 0\nfor l, r in seg:\n    if l >= end:\n        c += 1\n        end = r\nprint(c)",
  "const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let end = 0; let c = 0; for (const job of jobs) { if (job[0] >= end) { c++; end = job[1]; } } const out = BigInt(c);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("cap-doan-giao", "tb", "Cặp đoạn giao nhau",
  "Hai đoạn giao nhau khi đoạn này bắt đầu trước lúc đoạn kia kết thúc và ngược lại. Chạm đúng một mốc thì chưa gọi là giao. Đếm số cặp đoạn giao nhau.",
  "đếm số cặp đoạn giao nhau", "iv", IV,
  "c = 0\nfor i in range(n):\n    for j in range(i + 1, n):\n        l1, r1 = seg[i]\n        l2, r2 = seg[j]\n        if l1 < r2 and l2 < r1:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { if (seg[i][0] < seg[j][1] && seg[j][0] < seg[i][1]) c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("san-tau-it-nhat", "tb", "Sân tàu ít nhất",
  "Mỗi tàu vào sân lúc L và rời lúc R. Nếu một tàu đến đúng lúc tàu khác rời thì sân đó được dùng lại. Tìm số sân ít nhất để không có hai tàu cùng chiếm một sân.",
  "tính số sân tàu ít nhất", "iv", IV,
  "arrs = sorted(t[0] for t in seg)\ndeps = sorted(t[1] for t in seg)\ni = 0\nj = 0\ncur = 0\nbest = 0\nwhile i < n and j < n:\n    if arrs[i] < deps[j]:\n        cur += 1\n        if cur > best:\n            best = cur\n        i += 1\n    else:\n        cur -= 1\n        j += 1\nprint(best)",
  "const arrs = seg.map((t) => t[0]).sort((p, q) => p - q); const deps = seg.map((t) => t[1]).sort((p, q) => p - q); let i = 0, j = 0, cur = 0, best = 0; while (i < n && j < n) { if (arrs[i] < deps[j]) { cur++; if (cur > best) best = cur; i++; } else { cur--; j++; } } const out = BigInt(best);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (1)", "nói (Tong)"))

G("mot-viec-mot-ngay", "nc", "Một việc một ngày",
  "Mỗi việc chỉ làm được trong các ngày từ L đến trước R, và mỗi ngày chỉ làm một việc. Sắp việc theo ngày kết thúc. Với mỗi việc, chọn ngày còn trống sớm nhất trong khoảng đó. In số việc làm được.",
  "đếm số việc làm được mỗi ngày một việc", "iv", IVD,
  "seg.sort(key=lambda t: (t[1], t[0]))\nused = set()\nc = 0\nfor l, r in seg:\n    d = l\n    while d < r and d in used:\n        d += 1\n    if d < r:\n        used.add(d)\n        c += 1\nprint(c)",
  "const jobs = seg.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0]); const used = new Set(); let c = 0; for (const job of jobs) { let d = job[0]; while (d < job[1] && used.has(d)) d++; if (d < job[1]) { used.add(d); c++; } } const out = BigInt(c);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("do-dai-doan-gop", "tb", "Độ dài đoạn gộp",
  "Gộp các đoạn nếu đoạn sau bắt đầu không muộn hơn lúc đoạn đang gộp kết thúc, kể cả chạm mốc. Độ dài một đoạn là lúc kết thúc trừ lúc bắt đầu. In tổng độ dài sau khi gộp.",
  "tính tổng độ dài sau khi gộp đoạn", "iv", IV,
  "seg.sort()\ncur_l, cur_r = seg[0]\ncovered = 0\nfor l, r in seg[1:]:\n    if l <= cur_r:\n        if r > cur_r:\n            cur_r = r\n    else:\n        covered += cur_r - cur_l\n        cur_l, cur_r = l, r\ncovered += cur_r - cur_l\nprint(covered)",
  "const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let curL = jobs[0][0], curR = jobs[0][1], covered = 0; for (let i = 1; i < jobs.length; i++) { const l = jobs[i][0], r = jobs[i][1]; if (l <= curR) { if (r > curR) curR = r; } else { covered += curR - curL; curL = l; curR = r; } } covered += curR - curL; const out = BigInt(covered);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("so-cum-doan", "tb", "Số cụm đoạn",
  "Sắp đoạn theo lúc bắt đầu. Nếu đoạn sau bắt đầu không muộn hơn lúc cụm hiện tại kết thúc thì gộp vào cụm, kéo dài mốc kết thúc nếu cần. Nếu không thì mở cụm mới. In số cụm.",
  "đếm số cụm sau khi gộp đoạn", "iv", IV,
  "seg.sort()\nc = 1\ncur_r = seg[0][1]\nfor l, r in seg[1:]:\n    if l <= cur_r:\n        if r > cur_r:\n            cur_r = r\n    else:\n        c += 1\n        cur_r = r\nprint(c)",
  "const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let c = 1; let curR = jobs[0][1]; for (let i = 1; i < jobs.length; i++) { const l = jobs[i][0], r = jobs[i][1]; if (l <= curR) { if (r > curR) curR = r; } else { c++; curR = r; } } const out = BigInt(c);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (1)", "nói (Tong)"))

G("chia-banh-cho-ban", "tb", "Chia bánh cho bạn",
  "Dòng thứ hai là độ đói của từng bạn. Dòng thứ tư là kích thước từng chiếc bánh. Sắp bạn và bánh tăng dần. Mỗi bánh nhỏ nhất còn đủ độ đói thì phát cho bạn đói ít nhất chưa có bánh. In số bạn được bánh.",
  "đếm số bạn được bánh", "cook", COOK,
  "g.sort()\nsz.sort()\ni = 0\nj = 0\nc = 0\nwhile i < len(g) and j < len(sz):\n    if sz[j] >= g[i]:\n        c += 1\n        i += 1\n    j += 1\nprint(c)",
  "const need = g.slice().sort((p, q) => p - q); const cakes = sz.slice().sort((p, q) => p - q); let i = 0, j = 0, c = 0; while (i < need.length && j < cakes.length) { if (cakes[j] >= need[i]) { c++; i++; } j++; } const out = c;",
  B("hỏi [Nhập số bạn] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("chuot-tim-lo", "tb", "Chuột tìm lỗ",
  "Dòng thứ hai là vị trí chuột. Dòng thứ tư là vị trí lỗ. Ghép theo thứ tự sau khi sắp cả hai dãy tăng dần, chỉ ghép đến hết dãy ngắn hơn. In khoảng cách lớn nhất trong các cặp đã ghép. Khoảng cách là hiệu hai vị trí, lấy số lớn trừ số nhỏ.",
  "tính khoảng cách lớn nhất sau khi ghép", "cook", COOK,
  "g.sort()\nsz.sort()\nm0 = len(g) if len(g) < len(sz) else len(sz)\nbest = 0\nfor i in range(m0):\n    d = g[i] - sz[i] if g[i] >= sz[i] else sz[i] - g[i]\n    if d > best:\n        best = d\nprint(best)",
  "const mice = g.slice().sort((p, q) => p - q); const holes = sz.slice().sort((p, q) => p - q); const m0 = Math.min(mice.length, holes.length); let best = 0; for (let i = 0; i < m0; i++) { const d = mice[i] >= holes[i] ? mice[i] - holes[i] : holes[i] - mice[i]; if (d > best) best = d; } const out = best;",
  B("hỏi [Nhập số chuột] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("viec-loi-nhat", "tb", "Việc lời nhất",
  "Dòng thứ hai là tiền công của từng việc. Dòng thứ tư là hạn của việc đó, hạn là số ngày dương. Làm việc tiền công cao trước. Mỗi việc chiếm một ngày không muộn hơn hạn và chưa có việc khác. In tổng tiền công nhận được.",
  "tính tổng tiền công nhận được", "cook", COOK,
  "m0 = len(g) if len(g) < len(sz) else len(sz)\njobs = sorted(((g[i], sz[i]) for i in range(m0)), key=lambda t: -t[0])\nused = set()\nprofit = 0\nfor p, d in jobs:\n    slot = d\n    while slot > 0 and slot in used:\n        slot -= 1\n    if slot > 0:\n        used.add(slot)\n        profit += p\nprint(profit)",
  "const m0 = Math.min(g.length, sz.length); const jobs = []; for (let i = 0; i < m0; i++) jobs.push([g[i], sz[i]]); jobs.sort((p, q) => q[0] - p[0]); const used = new Set(); let profit = 0; for (const job of jobs) { let slot = job[1]; while (slot > 0 && used.has(slot)) slot--; if (slot > 0) { used.add(slot); profit += job[0]; } } const out = profit;",
  B("hỏi [Nhập số việc] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("hai-thanh-pho", "tb", "Hai thành phố",
  "Mỗi người có chi phí tới thành phố A ở dòng thứ hai và tới thành phố B ở dòng thứ tư, lấy theo dãy ngắn hơn. Gửi một nửa số người, làm tròn xuống, tới A. Chọn những người có chi phí A trừ chi phí B nhỏ nhất. Những người còn lại tới B. In tổng chi phí.",
  "tính tổng chi phí hai thành phố", "cook", COOK,
  "m0 = len(g) if len(g) < len(sz) else len(sz)\npeople = [(g[i] - sz[i], g[i], sz[i]) for i in range(m0)]\npeople.sort()\nhalf = m0 // 2\ncost = 0\nfor i in range(m0):\n    if i < half:\n        cost += people[i][1]\n    else:\n        cost += people[i][2]\nprint(cost)",
  "const m0 = Math.min(g.length, sz.length); const people = []; for (let i = 0; i < m0; i++) people.push([g[i] - sz[i], g[i], sz[i]]); people.sort((p, q) => p[0] - q[0]); const half = Math.floor(m0 / 2); let cost = 0; for (let i = 0; i < m0; i++) cost += i < half ? people[i][1] : people[i][2]; const out = cost;",
  B("hỏi [Nhập số người] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "nói (Tong)"))

G("tram-xang-mot-vong", "nc", "Trạm xăng một vòng",
  "Dòng thứ hai là số lít đổ được ở mỗi trạm. Dòng thứ tư là số lít tốn để tới trạm sau, lấy cùng độ dài. Đi một vòng theo thứ tự. Nếu tổng lít đổ nhỏ hơn tổng lít tốn thì in 0. Ngược lại in số thứ tự trạm xuất phát, tính từ 1, để không bao giờ hết xăng giữa đường.",
  "cho biết trạm xuất phát", "cook", COOK,
  "m0 = len(g) if len(g) < len(sz) else len(sz)\nif sum(g[:m0]) < sum(sz[:m0]):\n    print(0)\nelse:\n    tank = 0\n    start = 0\n    for i in range(m0):\n        tank += g[i] - sz[i]\n        if tank < 0:\n            tank = 0\n            start = i + 1\n    print(0 if start >= m0 else start + 1)",
  "const m0 = Math.min(g.length, sz.length); let totalG = 0; let totalS = 0; for (let i = 0; i < m0; i++) { totalG += g[i]; totalS += sz[i]; } let out = 0; if (totalG >= totalS) { let tank = 0; let start = 0; for (let i = 0; i < m0; i++) { tank += g[i] - sz[i]; if (tank < 0) { tank = 0; start = i + 1; } } out = start >= m0 ? 0 : start + 1; }",
  B("hỏi [Nhập số trạm] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (1)", "nói (Tong)"))

G("thuyen-cho-it-nhat", "tb", "Thuyền chở ít nhất",
  "Mỗi thuyền chở được tối đa k và không quá hai người. Sắp cân nặng tăng dần. Người nhẹ nhất và người nặng nhất đi cùng nếu tổng không quá k, không thì người nặng đi một mình. In số thuyền.",
  "tính số thuyền ít nhất", "arrk", BOAT,
  "b = sorted(a)\ni = 0\nj = len(b) - 1\nc = 0\nwhile i <= j:\n    if b[i] + b[j] <= k:\n        i += 1\n    j -= 1\n    c += 1\nprint(c)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let c = 0n; while (i <= j) { if (b[i] + b[j] <= k) i++; j--; c++; } const out = c;",
  arr_fold(["hỏi [Nhập sức thuyền] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (n)"], []))

G("ke-sach-theo-thu-tu", "de", "Kệ sách theo thứ tự",
  "Sách phải xếp đúng thứ tự trong dãy. Mỗi kệ chứa được tối đa k. Xếp từ trái sang phải, đầy kệ hiện tại thì mở kệ mới. In số kệ.",
  "tính số kệ sách", "arrk", CAP,
  "c = 1\ncur = 0\nfor x in a:\n    if cur + x <= k:\n        cur += x\n    else:\n        c += 1\n        cur = x\nprint(c)",
  "let c = 1n; let cur = 0n; for (const x of a) { if (cur + x <= k) cur += x; else { c++; cur = x; } } const out = c;",
  arr_fold(["hỏi [Nhập sức kệ] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (1)", "đặt cur thành (0)"], [
      "nếu (((cur) + (So)) > (k)) thì", "    thay đổi Tong một lượng (1)", "    đặt cur thành (So)", "(hết nếu)",
      "nếu không (((cur) + (So)) > (k)) thì", "    thay đổi cur một lượng (So)", "(hết nếu)",
  ]))

G("xep-thung-giam-dan", "tb", "Xếp thùng giảm dần",
  "Mỗi thùng chứa tối đa k. Sắp vật nặng trước. Mỗi vật bỏ vào thùng đầu tiên còn đủ chỗ. Không có thì mở thùng mới. In số thùng.",
  "tính số thùng khi xếp vật nặng trước", "arrk", CAP,
  "b = sorted(a, reverse=True)\nbins = []\nfor x in b:\n    placed = 0\n    for i in range(len(bins)):\n        if bins[i] + x <= k:\n            bins[i] += x\n            placed = 1\n            break\n    if not placed:\n        bins.append(x)\nprint(len(bins))",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const bins = []; for (const x of b) { let placed = false; for (let i = 0; i < bins.length; i++) { if (bins[i] + x <= k) { bins[i] += x; placed = true; break; } } if (!placed) bins.push(x); } const out = BigInt(bins.length);",
  arr_fold(["hỏi [Nhập sức thùng] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (1)", "đặt cur thành (0)"], [
      "nếu (((cur) + (So)) > (k)) thì", "    thay đổi Tong một lượng (1)", "    đặt cur thành (0)", "(hết nếu)",
      "thay đổi cur một lượng (So)",
  ]))

G("thung-cho-rong-nhat", "tb", "Thùng chỗ rộng nhất",
  "Sắp vật nặng trước. Mỗi vật bỏ vào thùng còn đủ chỗ và đang trống nhiều nhất. Không có thì mở thùng mới. In số thùng. Sức mỗi thùng là k.",
  "tính số thùng khi chọn chỗ rộng nhất", "arrk", CAP,
  "b = sorted(a, reverse=True)\nbins = []\nfor x in b:\n    best = -1\n    space = -1\n    for i in range(len(bins)):\n        rem = k - bins[i]\n        if rem >= x and rem > space:\n            space = rem\n            best = i\n    if best < 0:\n        bins.append(x)\n    else:\n        bins[best] += x\nprint(len(bins))",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const bins = []; for (const x of b) { let best = -1; let space = -1; for (let i = 0; i < bins.length; i++) { const rem = Number(k - bins[i]); if (Number(k - bins[i]) >= Number(x) && rem > space) { space = rem; best = i; } } if (best < 0) bins.push(x); else bins[best] += x; } const out = BigInt(bins.length);",
  arr_fold(["hỏi [Nhập sức thùng] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (1)"], []))

G("ghep-que-go", "nc", "Ghép que gỗ",
  "Mỗi bước lấy hai que ngắn nhất, ghép thành một que dài bằng tổng, và cộng tổng đó vào chi phí. Lặp đến khi còn một que. In tổng chi phí.",
  "tính chi phí ghép que", "arr", ARR1,
  "b = sorted(a)\ncost = 0\nwhile len(b) > 1:\n    x = b.pop(0)\n    y = b.pop(0)\n    cost += x + y\n    z = x + y\n    i = 0\n    while i < len(b) and b[i] < z:\n        i += 1\n    b.insert(i, z)\nprint(cost)",
  "const b = a.map((x) => Number(x)).sort((p, q) => p - q); let cost = 0; while (b.length > 1) { const x = b.shift(); const y = b.shift(); cost += x + y; const z = x + y; let i = 0; while (i < b.length && b[i] < z) i++; b.splice(i, 0, z); } const out = BigInt(cost);",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("cho-viec-ngan-nhat", "tb", "Chờ việc ngắn nhất",
  "Làm việc ngắn trước. Người sau phải chờ hết các việc đã làm trước đó. In tổng thời gian chờ, không cộng thời gian đang làm.",
  "tính tổng thời gian chờ khi làm việc ngắn trước", "arr", ARR1,
  "b = sorted(a)\nwait = 0\ntot = 0\nfor x in b:\n    tot += wait\n    wait += x\nprint(tot)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let wait = 0n; let tot = 0n; for (const x of b) { tot += wait; wait += x; } const out = tot;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("viec-xong-truoc-han", "tb", "Việc xong trước hạn",
  "Mọi việc phải xong không muộn hơn thời điểm k. Làm việc ngắn trước. Nhận thêm một việc nếu tổng thời gian vẫn không vượt k. In số việc làm được.",
  "đếm số việc ngắn làm kịp hạn", "arrk", ARK,
  "t = 0\nc = 0\nfor x in sorted(a):\n    if t + x <= k:\n        t += x\n        c += 1\n    else:\n        break\nprint(c)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let t = 0n; let c = 0n; for (const x of b) { if (t + x <= k) { t += x; c++; } else break; } const out = c;",
  arr_fold(["hỏi [Nhập hạn] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)", "đặt t thành (0)", "đặt dung thành (1)"], [
      "nếu ((dung) = (1)) thì",
      "    nếu (((t) + (So)) > (k)) thì", "        đặt dung thành (0)", "    (hết nếu)",
      "    nếu ((dung) = (1)) thì", "        thay đổi t một lượng (So)", "        thay đổi Tong một lượng (1)", "    (hết nếu)",
      "(hết nếu)",
  ]))

G("hai-nhom-lech-nhau", "tb", "Hai nhóm lệch nhau",
  "Sắp số lớn trước. Mỗi số bỏ vào nhóm đang có tổng nhỏ hơn, nếu bằng nhau thì bỏ vào nhóm thứ nhất. In hiệu hai tổng, lấy tổng lớn trừ tổng nhỏ.",
  "tính độ lệch hai nhóm", "arr", ARR,
  "b = sorted(a, reverse=True)\nx = 0\ny = 0\nfor v in b:\n    if x <= y:\n        x += v\n    else:\n        y += v\nprint(x - y if x >= y else y - x)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let x = 0n; let y = 0n; for (const v of b) { if (x <= y) x += v; else y += v; } const out = x >= y ? x - y : y - x;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("chia-luot-lon-nho", "de", "Chia lượt lớn nhỏ",
  "Sắp số lớn trước. Lượt chẵn tính từ 0 cộng vào, lượt lẻ trừ đi. In kết quả. Người đi trước luôn nhận các số ở lượt chẵn.",
  "tính phần hơn của lượt đi trước", "arr", ARR,
  "b = sorted(a, reverse=True)\ns = 0\nfor i, x in enumerate(b):\n    if i % 2 == 0:\n        s += x\n    else:\n        s -= x\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i++) s += i % 2 === 0 ? b[i] : -b[i]; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("tong-k-so-lon", "de", "Tổng k số lớn",
  "Sắp dãy giảm dần. Cộng k số đầu. Nếu k lớn hơn số phần tử thì cộng cả dãy. In tổng đó.",
  "tính tổng k số lớn nhất", "arrk", ARK,
  "b = sorted(a, reverse=True)\nkk = k if k < len(b) else len(b)\ns = 0\nfor i in range(kk):\n    s += b[i]\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; let s = 0n; for (let i = 0; i < kk; i++) s += b[i]; const out = s;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("tong-xen-ke", "de", "Tổng xen kẽ",
  "Sắp dãy giảm dần. Cộng các số ở vị trí 1, 3, 5, tính từ 1. In tổng đó.",
  "tính tổng các số xen kẽ sau khi sắp", "arr", ARR,
  "b = sorted(a, reverse=True)\ns = 0\nfor i in range(0, len(b), 2):\n    s += b[i]\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i += 2) s += b[i]; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("mua-hai-tang-mot", "tb", "Mua hai tặng một",
  "Sắp giá giảm dần. Trong mỗi nhóm ba món, món rẻ nhất được tặng. Món đứng ở vị trí 3, 6, 9 tính từ 1 không phải trả. In số tiền phải trả.",
  "tính số tiền phải trả", "arr", ARR1,
  "b = sorted(a, reverse=True)\ns = 0\nfor i, x in enumerate(b):\n    if i % 3 != 2:\n        s += x\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i++) if (i % 3 !== 2) s += b[i]; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("qua-duoc-tang", "tb", "Quà được tặng",
  "Sắp giá giảm dần. Cứ mua hai món thì món thứ ba được tặng. In tổng giá các món được tặng, là các vị trí 3, 6, 9 tính từ 1.",
  "tính tổng giá quà được tặng", "arr", ARR1,
  "b = sorted(a, reverse=True)\ns = 0\nfor i in range(2, len(b), 3):\n    s += b[i]\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 2; i < b.length; i += 3) s += b[i]; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("giam-gia-k-mon", "tb", "Giảm giá k món",
  "Sắp giá giảm dần. k món đầu, hoặc cả dãy nếu k lớn hơn, chỉ phải trả một nửa giá, lấy phần nguyên. Các món còn lại trả đủ. In tổng tiền.",
  "tính tiền sau khi giảm k món đắt", "arrk", ARK,
  "b = sorted(a, reverse=True)\nkk = k if k < len(b) else len(b)\ns = 0\nfor i, x in enumerate(b):\n    if i < kk:\n        s += x // 2\n    else:\n        s += x\nprint(s)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; let s = 0n; for (let i = 0; i < b.length; i++) s += i < kk ? b[i] / 2n : b[i]; const out = s;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (1)"], [
      "nếu ((i) < ((k) + (1))) thì", "    thay đổi Tong một lượng (làm tròn xuống ((So) / (2)))", "(hết nếu)",
      "nếu không ((i) < ((k) + (1))) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

G("cap-tong-khong-vuot", "tb", "Cặp có tổng không vượt",
  "Sắp dãy tăng dần. Đếm số cặp hai vị trí khác nhau có tổng không vượt quá k. Hai con trỏ đi từ hai đầu.",
  "đếm số cặp có tổng không vượt quá k", "arrk", ARK,
  "b = sorted(a)\ni = 0\nj = len(b) - 1\nc = 0\nwhile i < j:\n    if b[i] + b[j] <= k:\n        c += j - i\n        i += 1\n    else:\n        j -= 1\nprint(c)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let c = 0n; while (i < j) { if (b[i] + b[j] <= k) { c += BigInt(j - i); i++; } else j--; } const out = c;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("cap-tong-sat-k", "tb", "Cặp tổng sát k",
  "Sắp dãy tăng dần. Tìm tổng lớn nhất của hai vị trí khác nhau mà tổng không vượt quá k. Nếu không có cặp nào thì in 0.",
  "cho biết tổng cặp lớn nhất không vượt quá k", "arrk", ARK,
  "b = sorted(a)\ni = 0\nj = len(b) - 1\nbest = 0\nwhile i < j:\n    s = b[i] + b[j]\n    if s <= k:\n        if s > best:\n            best = s\n        i += 1\n    else:\n        j -= 1\nprint(best)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let best = 0n; while (i < j) { const s = b[i] + b[j]; if (s <= k) { if (s > best) best = s; i++; } else j--; } const out = best;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("cap-hieu-khong-vuot", "tb", "Cặp hiệu không vượt",
  "Sắp dãy tăng dần. Đếm số cặp hai vị trí khác nhau mà số lớn trừ số nhỏ không vượt quá k.",
  "đếm số cặp có hiệu không vượt quá k", "arrk", ARK,
  "b = sorted(a)\nj = 0\nc = 0\nfor i in range(len(b)):\n    while b[i] - b[j] > k:\n        j += 1\n    c += i - j\nprint(c)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let j = 0; let c = 0n; for (let i = 0; i < b.length; i++) { while (b[i] - b[j] > k) j++; c += BigInt(i - j); } const out = c;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("cua-so-phu-diem", "tb", "Cửa sổ phủ điểm",
  "Sắp các điểm trên một đường. Tìm một đoạn dài không quá k phủ được nhiều điểm nhất. In số điểm đó.",
  "đếm nhiều điểm nhất trong một đoạn dài k", "arrk", ARK,
  "b = sorted(a)\nj = 0\nbest = 0\nfor i in range(len(b)):\n    while b[i] - b[j] > k:\n        j += 1\n    if i - j + 1 > best:\n        best = i - j + 1\nprint(best)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let j = 0; let best = 0n; for (let i = 0; i < b.length; i++) { while (b[i] - b[j] > k) j++; const got = BigInt(i - j + 1); if (got > best) best = got; } const out = best;",
  arr_fold(["hỏi [Nhập độ dài] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (1)"], []))

G("nhom-diem-gan-nhau", "de", "Nhóm điểm gần nhau",
  "Sắp các điểm tăng dần. Điểm đầu mở một nhóm. Nếu điểm sau cách điểm liền trước hơn k thì mở nhóm mới. In số nhóm.",
  "đếm số nhóm điểm", "arrk", ARK,
  "b = sorted(a)\nc = 1\nfor i in range(1, len(b)):\n    if b[i] - b[i - 1] > k:\n        c += 1\nprint(c)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let c = 1n; for (let i = 1; i < b.length; i++) if (b[i] - b[i - 1] > k) c++; const out = c;",
  arr_fold(["hỏi [Nhập khoảng cách] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (1)"], []))

G("bo-den-du-tong", "tb", "Bỏ đến đủ tổng",
  "Được bỏ bớt các số. Muốn tổng phần còn lại không vượt quá k và số lần bỏ ít nhất. Cách làm là bỏ số lớn trước. In số số đã bỏ.",
  "đếm số phần tử cần bỏ", "arrk", ARK,
  "b = sorted(a, reverse=True)\ns = sum(a)\nc = 0\ni = 0\nwhile s > k and i < len(b):\n    s -= b[i]\n    i += 1\n    c += 1\nprint(c)",
  "const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (const x of a) s += x; let c = 0n; let i = 0; while (s > k && i < b.length) { s -= b[i]; i++; c++; } const out = c;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("do-trai-k-so-nho", "de", "Độ trải k số nhỏ",
  "Sắp dãy tăng dần. Lấy k số nhỏ nhất, hoặc cả dãy nếu k lớn hơn. In số lớn trừ số nhỏ trong nhóm vừa lấy.",
  "tính độ trải của k số nhỏ nhất", "arrk", ARK,
  "b = sorted(a)\nkk = k if k < len(b) else len(b)\nprint(0 if kk == 0 else b[kk - 1] - b[0])",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; const out = kk === 0 ? 0n : b[kk - 1] - b[0];",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("tong-lech-tung-cap", "tb", "Tổng lệch từng cặp",
  "Sắp dãy tăng dần. Ghép số thứ nhất với số thứ hai, số thứ ba với số thứ tư, và cứ thế. Nếu còn lẻ một số thì bỏ số đó. Mỗi cặp lấy số lớn trừ số nhỏ. In tổng các hiệu.",
  "tính tổng lệch các cặp liền sau khi sắp", "arr", ARR,
  "b = sorted(a)\ns = 0\nfor i in range(0, len(b) - 1, 2):\n    s += b[i + 1] - b[i]\nprint(s)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let s = 0n; for (let i = 0; i + 1 < b.length; i += 2) s += b[i + 1] - b[i]; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("cap-hai-dau-lon", "tb", "Cặp hai đầu lớn",
  "Sắp dãy tăng dần. Ghép số nhỏ nhất đang còn với số lớn nhất đang còn. Nếu còn một số thì nhóm đó chỉ có một số. In tổng lớn nhất trong các nhóm vừa ghép.",
  "cho biết tổng cặp hai đầu lớn nhất", "arr", ARR,
  "b = sorted(a)\ni = 0\nj = len(b) - 1\nbest = 0\nwhile i <= j:\n    s = b[i] if i == j else b[i] + b[j]\n    if s > best:\n        best = s\n    i += 1\n    j -= 1\nprint(best)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let best = 0n; while (i <= j) { const s = i === j ? b[i] : b[i] + b[j]; if (s > best) best = s; i++; j--; } const out = best;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("nuot-da-nho", "tb", "Nuốt đá nhỏ",
  "Hành tinh có khối lượng ban đầu là k. Sắp các đá tăng dần. Nếu khối lượng không nhỏ hơn viên đá thì nuốt và cộng thêm đúng khối lượng viên đó. Nếu có viên không nuốt được thì in 0. Nuốt hết thì in 1.",
  "cho biết có nuốt hết đá không", "arrk", ARK,
  "mass = k\nok = 1\nfor x in sorted(a):\n    if mass >= x:\n        mass += x\n    else:\n        ok = 0\n        break\nprint(ok)",
  "let mass = k; let ok = 1n; const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); for (const x of b) { if (ok === 1n) { if (mass >= x) mass += x; else ok = 0n; } } const out = ok;",
  arr_fold(["hỏi [Nhập khối lượng] và đợi", "đặt mass thành (trả lời)", "đặt Tong thành (1)"], [
      "nếu ((mass) < (So)) thì", "    đặt Tong thành (0)", "(hết nếu)",
      "nếu ((mass) > ((So) - (1))) thì", "    thay đổi mass một lượng (So)", "(hết nếu)",
  ]))

G("tong-lech-trung-vi", "tb", "Tổng lệch trung vị",
  "Sắp dãy tăng dần. Số ở giữa, nếu số phần tử chẵn thì lấy số đứng ngay trước vị trí giữa, gọi là mốc. Với mỗi số, cộng hiệu so với mốc, lấy số lớn trừ số nhỏ. In tổng các hiệu.",
  "tính tổng lệch so với số giữa", "arr", ARR,
  "b = sorted(a)\nmed = b[(len(b) - 1) // 2]\ns = 0\nfor x in b:\n    s += x - med if x >= med else med - x\nprint(s)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const med = b[Math.floor((b.length - 1) / 2)]; let s = 0n; for (const x of b) s += x >= med ? x - med : med - x; const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("diem-hop-giua", "de", "Điểm họp giữa",
  "Sắp dãy tăng dần. Điểm họp là số đứng ở giữa. Nếu số phần tử chẵn thì lấy số đứng ngay trước vị trí giữa. In số đó.",
  "cho biết điểm họp", "arr", ARR,
  "b = sorted(a)\nprint(b[(len(b) - 1) // 2])",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const out = b[Math.floor((b.length - 1) / 2)];",
  arr_fold(["đặt Tong thành (0)", "đặt seen thành (0)"], [
      "nếu ((seen) = (0)) thì", "    đặt Tong thành (So)", "    đặt seen thành (1)", "(hết nếu)",
  ]))

G("bu-len-so-lon", "de", "Bù lên số lớn",
  "Mỗi bước được tăng một số thêm 1. Muốn mọi số bằng số lớn nhất của dãy. In tổng số bước, bằng tổng của số lớn nhất trừ từng số.",
  "tính số bước để mọi số bằng số lớn nhất", "arr", ARR,
  "m = max(a)\ns = 0\nfor x in a:\n    s += m - x\nprint(s)",
  "let m = a[0]; for (const x of a) if (x > m) m = x; let s = 0n; for (const x of a) s += m - x; const out = s;",
  arr_fold(["đặt Tong thành (0)", "đặt m thành (0)", "đặt seen thành (0)"], [
      "nếu ((seen) = (0)) thì", "    đặt m thành (So)", "    đặt seen thành (1)", "(hết nếu)",
      "nếu ((So) > (m)) thì", "    đặt m thành (So)", "(hết nếu)",
  ]))

G("bu-den-boi", "de", "Bù đến bội",
  "Với mỗi số, nếu chưa chia hết cho k thì cộng thêm cho tới bội gần nhất của k phía trên. In tổng phần phải cộng.",
  "tính tổng phần bù đến bội của k", "arrk", ("arrk", 1, 80, 0, 100, 1, 50),
  "s = 0\nfor x in a:\n    r = x % k\n    if r:\n        s += k - r\nprint(s)",
  "let s = 0n; for (const x of a) { const r = x % k; if (r !== 0n) s += k - r; } const out = s;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], [
      "đặt r thành ((So) chia lấy dư (k))",
      "nếu ((r) > (0)) thì", "    thay đổi Tong một lượng ((k) - (r))", "(hết nếu)",
  ]))

G("lai-mua-ban", "de", "Lãi mua bán",
  "Mỗi ngày có một giá. Chỉ mua một lần rồi bán một lần sau đó. Nếu giá không bao giờ tăng sau ngày đã qua thì in 0. In phần lãi lớn nhất.",
  "tính lãi lớn nhất", "arr", ARR,
  "best = 0\nlow = a[0]\nfor x in a:\n    if x < low:\n        low = x\n    gain = x - low\n    if gain > best:\n        best = gain\nprint(best)",
  "let best = 0n; let low = a[0]; for (const x of a) { if (x < low) low = x; const gain = x - low; if (gain > best) best = gain; } const out = best;",
  arr_fold(["đặt Tong thành (0)", "đặt low thành (0)", "đặt seen thành (0)"], [
      "nếu ((seen) = (0)) thì", "    đặt low thành (So)", "    đặt seen thành (1)", "(hết nếu)",
      "nếu ((So) < (low)) thì", "    đặt low thành (So)", "(hết nếu)",
      "nếu (((So) - (low)) > (Tong)) thì", "    đặt Tong thành ((So) - (low))", "(hết nếu)",
  ]))

G("chia-keo-theo-diem", "tb", "Chia kẹo theo điểm",
  "Mỗi bạn ít nhất một viên. Nếu điểm cao hơn bạn bên trái thì phải có nhiều kẹo hơn bạn đó. Nếu điểm cao hơn bạn bên phải thì cũng phải nhiều hơn. Đi một lượt trái sang phải rồi một lượt phải sang trái. In tổng số kẹo.",
  "tính tổng số kẹo cần chia", "arr", ARR,
  "can = [1] * n\nfor i in range(1, n):\n    if a[i] > a[i - 1]:\n        can[i] = can[i - 1] + 1\nfor i in range(n - 2, -1, -1):\n    if a[i] > a[i + 1] and can[i] <= can[i + 1]:\n        can[i] = can[i + 1] + 1\nprint(sum(can))",
  "const nn = a.length; const can = Array(nn).fill(1); for (let i = 1; i < nn; i++) if (a[i] > a[i - 1]) can[i] = can[i - 1] + 1; for (let i = nn - 2; i >= 0; i--) if (a[i] > a[i + 1] && can[i] <= can[i + 1]) can[i] = can[i + 1] + 1; let out = 0n; for (const x of can) out += BigInt(x);",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (1)"]))

G("tang-de-khac-nhau", "tb", "Tăng để khác nhau",
  "Sắp dãy tăng dần. Duyệt từ trái sang phải. Nếu số hiện tại không lớn hơn số đã chiếm trước đó thì tăng nó lên đúng bằng số đã chiếm cộng 1. In tổng phần đã tăng.",
  "tính tổng phần tăng để các số khác nhau", "arr", ARR,
  "b = sorted(a)\nmoves = 0\nprev = 0\nfirst = True\nfor x in b:\n    if first:\n        prev = x\n        first = False\n    elif x <= prev:\n        prev += 1\n        moves += prev - x\n    else:\n        prev = x\nprint(moves)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let moves = 0n; let prev = 0n; let first = true; for (const x of b) { if (first) { prev = x; first = false; } else if (x <= prev) { prev += 1n; moves += prev - x; } else prev = x; } const out = moves;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("chu-vi-tam-giac-lon", "tb", "Chu vi tam giác lớn",
  "Sắp dãy tăng dần. Tìm ba số đứng gần cuối nhất mà hai số nhỏ cộng lại lớn hơn số lớn. In chu vi, là tổng ba số. Nếu không có ba số như vậy thì in 0.",
  "tính chu vi tam giác lớn nhất", "arr", ARR,
  "b = sorted(a)\nans = 0\ni = len(b) - 1\nwhile i >= 2:\n    if b[i - 2] + b[i - 1] > b[i]:\n        ans = b[i - 2] + b[i - 1] + b[i]\n        break\n    i -= 1\nprint(ans)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let ans = 0n; for (let i = b.length - 1; i >= 2; i--) { if (b[i - 2] + b[i - 1] > b[i]) { ans = b[i - 2] + b[i - 1] + b[i]; break; } } const out = ans;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("lay-o-hai-dau", "tb", "Lấy ở hai đầu",
  "Có đúng k lượt, hoặc hết dãy nếu k lớn hơn. Mỗi lượt lấy số ở đầu trái hoặc đầu phải, luôn lấy đầu đang lớn hơn. Nếu bằng nhau thì lấy đầu trái. In tổng đã lấy.",
  "tính tổng khi luôn lấy đầu lớn hơn", "arrk", ARK,
  "b = list(a)\ns = 0\nkk = k if k < len(b) else len(b)\nfor _ in range(kk):\n    if b[0] >= b[-1]:\n        s += b.pop(0)\n    else:\n        s += b.pop()\nprint(s)",
  "const b = a.slice(); let s = 0n; const kk = k < BigInt(b.length) ? Number(k) : b.length; for (let t = 0; t < kk; t++) { if (b[0] >= b[b.length - 1]) s += b.shift(); else s += b.pop(); } const out = s;",
  arr_fold(["hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("bot-de-con-mot-nua", "nc", "Bỏ để còn một nửa",
  "Cần bỏ ít nhất một nửa số phần tử, làm tròn lên. Mỗi lần bỏ hết mọi phần tử mang cùng một giá trị. Ưu tiên giá trị xuất hiện nhiều trước. In số giá trị khác nhau đã bỏ.",
  "đếm số giá trị cần bỏ", "arr", ARR,
  "from collections import Counter\nfreqs = sorted(Counter(a).values(), reverse=True)\nremoved = 0\nkinds = 0\nneed = (n + 1) // 2\nfor f in freqs:\n    if removed >= need:\n        break\n    removed += f\n    kinds += 1\nprint(kinds)",
  "const cnt = new Map(); for (const x of a) { const key = x.toString(); cnt.set(key, (cnt.get(key) ?? 0) + 1); } const freqs = Array.from(cnt.values()).sort((p, q) => q - p); let removed = 0; let kinds = 0; const need = Math.floor((a.length + 1) / 2); for (const f of freqs) { if (removed >= need) break; removed += f; kinds++; } const out = BigInt(kinds);",
  arr_fold(["đặt Tong thành (1)"], []))

G("ghep-so-lon-nhat", "nc", "Ghép số lớn nhất",
  "Ghép các số trong dãy thành một số. Sắp sao cho xâu của số này nối số kia lớn hơn khi đổi ngược hai số. Bỏ các chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "ghép thành số lớn nhất", "arr", ARRC,
  "from functools import cmp_to_key\ndef cmp(x, y):\n    p = str(x) + str(y)\n    q = str(y) + str(x)\n    return (q > p) - (p > q)\nparts = [str(x) for x in sorted(a, key=cmp_to_key(cmp))]\ns = ''.join(parts).lstrip('0')\nprint(int(s) if s else 0)",
  "const parts = a.map((x) => x.toString()); parts.sort((x, y) => { const p = x + y; const q = y + x; if (p > q) return -1; if (p < q) return 1; return 0; }); const t = parts.join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("ghep-so-be-nhat", "nc", "Ghép số bé nhất",
  "Ghép các số thành một số nhỏ nhất. Sắp sao cho xâu của số này nối số kia nhỏ hơn khi đổi ngược. Bỏ chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "ghép thành số nhỏ nhất", "arr", ARRC,
  "from functools import cmp_to_key\ndef cmp(x, y):\n    p = str(x) + str(y)\n    q = str(y) + str(x)\n    return (p > q) - (q > p)\nparts = [str(x) for x in sorted(a, key=cmp_to_key(cmp))]\ns = ''.join(parts).lstrip('0')\nprint(int(s) if s else 0)",
  "const parts = a.map((x) => x.toString()); parts.sort((x, y) => { const p = x + y; const q = y + x; if (p < q) return -1; if (p > q) return 1; return 0; }); const t = parts.join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("xoa-chu-so-cho-lon", "nc", "Xóa chữ số cho lớn",
  "Xâu là một số, có thể có chữ 0. Được xóa đúng k chữ số. Xóa sao cho số còn lại lớn nhất, rồi bỏ chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "cho biết số lớn nhất sau khi xóa k chữ số", "kstr", KSTR,
  "need = len(s) - k\nstack = []\nfor ch in s:\n    while stack and k > 0 and stack[-1] < ch:\n        stack.pop()\n        k -= 1\n    stack.append(ch)\nstack = stack[:need]\nout = ''.join(stack).lstrip('0')\nprint(int(out) if out else 0)",
  "let kk = k; const need = s.length - kk; const stack = []; for (const ch of s) { while (stack.length && kk > 0 && stack[stack.length - 1] < ch) { stack.pop(); kk--; } stack.push(ch); } const t = stack.slice(0, need).join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);",
  B("hỏi [Nhập k] và đợi", "đặt k thành (trả lời)", "hỏi [Nhập số] và đợi", "đặt s thành (trả lời)",
    "nói (0)"))

G("nhay-it-buoc-nhat", "nc", "Nhảy ít bước nhất",
  "Đứng ở ô đầu. Số ở một ô là tầm nhảy tối đa từ ô đó. Tìm số lần nhảy ít nhất để tới hoặc vượt ô cuối. Nếu không tới được thì in 0. Dãy một ô thì in 0.",
  "tính số lần nhảy ít nhất", "arr", JUMP,
  "if n <= 1:\n    print(0)\nelse:\n    jumps = 0\n    cur_end = 0\n    far = 0\n    for i in range(n - 1):\n        if i + a[i] > far:\n            far = i + a[i]\n        if i == cur_end:\n            jumps += 1\n            cur_end = far\n            if cur_end >= n - 1:\n                break\n    print(jumps if cur_end >= n - 1 else 0)",
  "let out = 0n; const nn = a.length; if (nn > 1) { let jumps = 0; let curEnd = 0; let far = 0; for (let i = 0; i < nn - 1; i++) { const reach = i + Number(a[i]); if (reach > far) far = reach; if (i === curEnd) { jumps++; curEnd = far; if (curEnd >= nn - 1) break; } } if (curEnd >= nn - 1) out = BigInt(jumps); }",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("k-chuyen-som-nhat", "nc", "K chuyến sớm nhất",
  "Mỗi máy ở dòng thứ hai làm một chuyến mất đúng số thời gian ghi trên đó. Cần hoàn thành k chuyến. Các máy chạy cùng lúc. In thời gian nhỏ nhất để tổng số chuyến không nhỏ hơn k.",
  "tính thời gian nhỏ nhất để xong k chuyến", "arrk", ("arrk", 1, 40, 1, 1000, 1, 80),
  "lo = 1\nhi = min(a) * k\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    trips = 0\n    for x in a:\n        trips += mid // x\n    if trips >= k:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)",
  "let mn = a[0]; for (const x of a) if (x < mn) mn = x; let lo = 1n; let hi = mn * k; while (lo < hi) { const mid = (lo + hi) / 2n; let trips = 0n; for (const x of a) trips += mid / x; if (trips >= k) hi = mid; else lo = mid + 1n; } const out = lo;",
  arr_fold(["hỏi [Nhập số chuyến] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (k)"], []))

G("chia-doan-k-phan", "nc", "Chia đoạn k phần",
  "Cắt dãy thành không quá k đoạn liền nhau. Nếu k lớn hơn n thì mỗi phần tử một đoạn. Tìm cách cắt sao cho tổng lớn nhất của một đoạn là nhỏ nhất. In tổng đó.",
  "tính tổng đoạn lớn nhất nhỏ nhất", "arrk", ("arrk", 1, 60, 0, 100, 1, 30),
  "lo = max(a)\nhi = sum(a)\nkk = k if k < n else n\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    parts = 1\n    cur = 0\n    for x in a:\n        if cur + x > mid:\n            parts += 1\n            cur = x\n        else:\n            cur += x\n    if parts <= kk:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)",
  "let lo = a[0]; let hi = 0n; for (const x of a) { if (x > lo) lo = x; hi += x; } let kk = k < n ? k : n; while (lo < hi) { const mid = (lo + hi) / 2n; let parts = 1n; let cur = 0n; for (const x of a) { if (cur + x > mid) { parts++; cur = x; } else cur += x; } if (parts <= kk) hi = mid; else lo = mid + 1n; } const out = lo;",
  arr_fold(["hỏi [Nhập số đoạn] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("tui-the-bai", "nc", "Túi thẻ bài",
  "Có k điểm năng lượng. Sắp thẻ tăng dần. Mua thẻ rẻ nếu đủ năng lượng, mất đúng giá thẻ và được 1 điểm. Nếu không mua được và đang có điểm, đồng thời còn thẻ hai phía, thì bán thẻ đắt nhất để lấy lại năng lượng và mất 1 điểm. In số điểm cao nhất từng có.",
  "cho biết điểm cao nhất", "arrk", ARK,
  "b = sorted(a)\ni = 0\nj = len(b) - 1\npower = k\nscore = 0\nbest = 0\nwhile i <= j:\n    if power >= b[i]:\n        power -= b[i]\n        i += 1\n        score += 1\n        if score > best:\n            best = score\n    elif score > 0 and i < j:\n        power += b[j]\n        j -= 1\n        score -= 1\n    else:\n        break\nprint(best)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let power = k; let score = 0n; let best = 0n; while (i <= j) { if (power >= b[i]) { power -= b[i]; i++; score++; if (score > best) best = score; } else if (score > 0n && i < j) { power += b[j]; j--; score--; } else break; } const out = best;",
  arr_fold(["hỏi [Nhập năng lượng] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("may-chiu-tai-it", "tb", "Máy chịu tải ít",
  "Có k máy. Sắp việc nặng trước. Mỗi việc giao cho máy đang có tổng tải nhỏ nhất. In tổng tải của máy nặng nhất sau khi giao hết.",
  "tính tải lớn nhất sau khi giao việc", "arrk", ("arrk", 1, 40, 1, 100, 1, 12),
  "kk = k if k > 0 else 1\nloads = [0] * kk\nfor x in sorted(a, reverse=True):\n    j = 0\n    for i in range(kk):\n        if loads[i] < loads[j]:\n            j = i\n    loads[j] += x\nprint(max(loads))",
  "const kk = Number(k); const loads = Array(kk).fill(0n); const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); for (const x of b) { let j = 0; for (let i = 1; i < kk; i++) if (loads[i] < loads[j]) j = i; loads[j] += x; } let out = 0n; for (const v of loads) if (v > out) out = v;",
  arr_fold(["hỏi [Nhập số máy] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], ["thay đổi Tong một lượng (So)"]))

G("nhay-tram-xa-nhat", "tb", "Nhảy trạm xa nhất",
  "Các số là vị trí trạm, xuất phát từ 0. Mỗi bước nhảy được không quá k và phải đáp đúng một trạm hoặc điểm 0. Luôn nhảy xa nhất có thể. In số bước để tới trạm xa nhất. Nếu có khoảng trống lớn hơn k thì in 0.",
  "tính số bước nhảy tới trạm xa nhất", "arrk", ("arrk", 1, 80, 0, 500, 1, 500),
  "pts = sorted(set([0] + list(a)))\ni = 0\nhops = 0\npossible = 1\nwhile i < len(pts) - 1:\n    j = i\n    while j + 1 < len(pts) and pts[j + 1] - pts[i] <= k:\n        j += 1\n    if j == i:\n        possible = 0\n        break\n    hops += 1\n    i = j\nprint(hops if possible else 0)",
  "const pts = Array.from(new Set([0n, ...a])).sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let hops = 0n; let possible = true; while (i < pts.length - 1) { let j = i; while (j + 1 < pts.length && pts[j + 1] - pts[i] <= k) j++; if (j === i) { possible = false; break; } hops++; i = j; } const out = possible ? hops : 0n;",
  arr_fold(["hỏi [Nhập tầm nhảy] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)"], []))

G("lech-phut-nho-nhat", "tb", "Lệch phút nhỏ nhất",
  "Các số là số phút trong ngày, từ 0 đến 1439. Nếu có hai mốc trùng nhau thì in 0. Nếu chỉ một mốc thì in 1440. Ngược lại sắp các mốc, kể cả khoảng từ mốc cuối vòng về mốc đầu qua hết một ngày 1440 phút. In khoảng nhỏ nhất.",
  "tính khoảng phút nhỏ nhất", "arr", ARRM,
  "b = sorted(a)\nsame = False\nfor i in range(1, len(b)):\n    if b[i] == b[i - 1]:\n        same = True\nif same or len(b) == 0:\n    print(0)\nelif len(b) == 1:\n    print(1440)\nelse:\n    best = b[0] + 1440 - b[-1]\n    for i in range(1, len(b)):\n        d = b[i] - b[i - 1]\n        if d < best:\n            best = d\n    print(best)",
  "const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let same = false; for (let i = 1; i < b.length; i++) if (b[i] === b[i - 1]) same = true; let out = 0n; if (!same && b.length === 1) out = 1440n; else if (!same && b.length > 1) { out = b[0] + 1440n - b[b.length - 1]; for (let i = 1; i < b.length; i++) { const d = b[i] - b[i - 1]; if (d < out) out = d; } }",
  arr_fold(["đặt Tong thành (1440)"], []))

G("xep-chu-cach-nhau", "tb", "Xếp chữ cách nhau",
  "Xâu chữ thường. Có thể xếp lại các chữ. In 1 nếu xếp được để không có hai chữ giống nhau đứng kề. Điều này đúng khi chữ xuất hiện nhiều nhất không quá một nửa độ dài, làm tròn lên. Ngược lại in 0.",
  "cho biết có xếp được các chữ cách nhau không", "str", ST,
  "from collections import Counter\nmost = max(Counter(s).values())\nprint(1 if most <= (len(s) + 1) // 2 else 0)",
  "const cnt = new Map(); let most = 0; for (const ch of s) { const v = (cnt.get(ch) ?? 0) + 1; cnt.set(ch, v); if (v > most) most = v; } const out = most <= Math.floor((s.length + 1) / 2) ? 1n : 0n;",
  B("hỏi [Nhập xâu] và đợi", "đặt s thành (trả lời)", "đặt Tong thành (1)", "nói (Tong)"))

G("doi-cho-de-xep", "nc", "Đổi chỗ để xếp",
  "Nếu có hai số bằng nhau thì in 0. Nếu mọi số khác nhau, hoán vị về dãy tăng dần bằng cách đổi các số chưa đứng đúng chỗ theo từng vòng. Số lần đổi ít nhất trong một vòng có t số là t trừ 1. In tổng số lần đổi.",
  "tính số lần đổi ít nhất để sắp tăng", "arr", ARR,
  "if len(set(a)) != len(a):\n    print(0)\nelse:\n    b = sorted(a)\n    pos = {v: i for i, v in enumerate(b)}\n    seen = [0] * len(a)\n    swaps = 0\n    for i in range(len(a)):\n        if seen[i] or pos[a[i]] == i:\n            seen[i] = 1\n            continue\n        c = 0\n        j = i\n        while not seen[j]:\n            seen[j] = 1\n            j = pos[a[j]]\n            c += 1\n        if c > 1:\n            swaps += c - 1\n    print(swaps)",
  "const vals = a.slice(); const uniq = new Set(vals.map((x) => x.toString())); let out = 0n; if (uniq.size === vals.length) { const sorted = vals.slice().sort((x, y) => (x < y ? -1 : x > y ? 1 : 0)); const pos = new Map(); for (let i = 0; i < sorted.length; i++) pos.set(sorted[i].toString(), i); const seen = Array(vals.length).fill(false); let swaps = 0; for (let i = 0; i < vals.length; i++) { if (seen[i] || pos.get(vals[i].toString()) === i) { seen[i] = true; continue; } let cyc = 0; let j = i; while (!seen[j]) { seen[j] = true; j = pos.get(vals[j].toString()); cyc++; } if (cyc > 1) swaps += cyc - 1; } out = BigInt(swaps); }",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

G("cap-cung-tinh-chan", "de", "Cặp cùng tính chẵn",
  "Hai số cùng chẵn hoặc cùng lẻ thì ghép được một cặp. Ghép nhiều nhất có thể. Số cặp bằng số chẵn chia 2, cộng số lẻ chia 2. In số cặp.",
  "đếm số cặp cùng tính chẵn lẻ", "arr", ARR,
  "e = 0\no = 0\nfor x in a:\n    if x % 2 == 0:\n        e += 1\n    else:\n        o += 1\nprint(e // 2 + o // 2)",
  "let e = 0n; let o = 0n; for (const x of a) { if (x % 2n === 0n) e++; else o++; } const out = e / 2n + o / 2n;",
  arr_fold(["đặt e thành (0)", "đặt o thành (0)"], [
      "nếu (((So) chia lấy dư (2)) = (0)) thì", "    thay đổi e một lượng (1)", "(hết nếu)",
      "nếu không (((So) chia lấy dư (2)) = (0)) thì", "    thay đổi o một lượng (1)", "(hết nếu)",
  ], "((làm tròn xuống ((e) / (2))) + (làm tròn xuống ((o) / (2))))"))
