# 64 bài mô phỏng. Không vẽ, không trò chơi Scratch.
N6 = ("n", 1, 1_000_000)
N5 = ("n", 1, 100_000)
N2 = ("n", 1, 20_000)
N8 = ("n", 1, 8_000)
N40 = ("n", 1, 40)
N24 = ("n", 1, 24)
N20 = ("n", 1, 20)
N12 = ("n", 1, 12)
ABK = ("ab", 1, 1000)
AB6 = ("ab", 1, 1_000_000)
AB0 = ("ab", 0, 1_000_000)
AB5 = ("ab", 1, 5_000)
ABC = ("abc", 1, 1_000_000)
ABC0 = ("abc", 0, 1_000_000)
JUG = ("abc", 0, 12)
FOUR = ("four", 0, 30)
ARR = ("arr", 1, 200, 0, 30)
ARR1 = ("arr", 1, 300, 1, 40)
RAIN = ("arr", 1, 400, 0, 20)
ARRK = ("arrk", 1, 200, 0, 40, 1, 300)
SLR = ("str", 1, 200, "LR")
SUD = ("str", 1, 120, "udlr")
SIO = ("str", 1, 200, "io")
SPAR = ("str", 1, 200, "()")
SRPS = ("str", 1, 200, "abc")
SAB = ("str", 1, 40, "ab")

def M(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "mophong", diff, title, rule, ask, mode, shape, py, js, sc)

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

M("ban-cuoi-vong-tron", "nc", "Bạn cuối vòng tròn",
  "Có a bạn đứng thành vòng, đánh số từ 1 theo chiều kim đồng hồ. Đếm từ bạn số 1, đủ b bạn còn lại thì bạn đó rời vòng và bạn kế tiếp bắt đầu lại từ một. Lặp lại đến khi còn một bạn.",
  "cho biết số của bạn còn lại", "ab", ABK,
  "people = list(range(1, a + 1))\ni = 0\nwhile len(people) > 1:\n    i = (i + b - 1) % len(people)\n    people.pop(i)\nprint(people[0])",
  "const people = []; for (let x = 1n; x <= a; x++) people.push(x); let i = 0; while (people.length > 1) { i = Number((BigInt(i) + b - 1n) % BigInt(people.length)); people.splice(i, 1); } const out = people[0];",
  "Tạo danh sách [Hang]\n" + B(
      "hỏi [Nhập số bạn] và đợi", "đặt a thành (trả lời)",
      "hỏi [Nhập bước đếm] và đợi", "đặt b thành (trả lời)",
      "xoá hết các mục của [Hang]", "đặt i thành (1)",
      "lặp lại (a) lần", ".thêm (i) vào cuối [Hang]", ".thay đổi i một lượng (1)", "(hết lặp)",
      "đặt idx thành (1)",
      "lặp lại cho đến khi ((độ dài của [Hang]) < (2))",
      ".đặt buoc thành (1)",
      ".lặp lại cho đến khi ((buoc) > ((b) - (1)))",
      "..thay đổi idx một lượng (1)",
      "..nếu ((idx) > (độ dài của [Hang])) thì", "...đặt idx thành (1)", "..(hết nếu)",
      "..thay đổi buoc một lượng (1)",
      ".(hết lặp)",
      ".xoá mục (idx) của [Hang]",
      ".nếu ((idx) > (độ dài của [Hang])) thì", "..đặt idx thành (1)", ".(hết nếu)",
      "(hết lặp)",
      "nói (mục (idx) của [Hang])",
  ))
use_story(
    "Các bạn lớp năm đứng thành vòng ở sân Trung thu.",
    "Có a bạn, đánh số từ 1 đến a theo chiều kim đồng hồ.",
    "Bắt đầu từ bạn số 1, đếm đủ b bạn còn trong vòng thì bạn vừa đếm rời ra.",
    "Bạn kế tiếp được đếm lại từ một. Cứ thế cho đến khi còn đúng một bạn.",
    "Em hãy viết chương trình cho biết số của bạn còn lại.",
)
lock_nc()

M("thap-ha-noi", "tb", "Tháp Hà Nội",
  "Có n đĩa xếp đúng thứ tự ở cọc đầu. Mỗi bước chuyển một đĩa, không đặt đĩa to lên đĩa nhỏ. Số bước ít nhất để chuyển cả tháp sang cọc thứ ba là 2 mũ n, rồi bớt 1.",
  "tính số bước ít nhất", "n", N40,
  "print((1 << n) - 1)",
  "const out = (1n << n) - 1n;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (1)", "đặt i thành (1)",
    "lặp lại (n) lần", ".đặt Tong thành ((Tong) * (2))", ".thay đổi i một lượng (1)", "(hết lặp)",
    "nói ((Tong) - (1))"))

M("tro-lay-mot-hai", "de", "Lấy một hoặc hai",
  "Một đống có n viên bi. Hai bạn lần lượt lấy 1 hoặc 2 viên. Bạn nào lấy viên cuối thì thắng. Bạn đi trước thắng khi n không chia hết cho 3. In 1 nếu bạn đi trước thắng, in 0 nếu không.",
  "cho biết bạn đi trước có thắng không", "n", N6,
  "print(0 if n % 3 == 0 else 1)",
  "const out = n % 3n === 0n ? 0n : 1n;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt kq thành (1)",
    "nếu (((n) chia lấy dư (3)) = (0)) thì", ".đặt kq thành (0)", "(hết nếu)", "nói (kq)"))

M("tro-lay-mot-hai-ba", "de", "Lấy một hai hoặc ba",
  "Đống có n viên. Mỗi lượt được lấy 1, 2 hoặc 3 viên. Bạn lấy viên cuối thắng. Bạn đi trước thắng khi n không chia hết cho 4. In 1 nếu thắng, in 0 nếu thua.",
  "cho biết bạn đi trước có thắng không", "n", N6,
  "print(0 if n % 4 == 0 else 1)",
  "const out = n % 4n === 0n ? 0n : 1n;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt kq thành (1)",
    "nếu (((n) chia lấy dư (4)) = (0)) thì", ".đặt kq thành (0)", "(hết nếu)", "nói (kq)"))

M("thoi-gian-cho", "tb", "Thời gian chờ hàng",
  "Các bạn xếp một hàng, thời gian phục vụ từng bạn là các số đã cho, làm lần lượt từ đầu hàng. Bạn đứng sau phải chờ hết phần của những bạn phía trước. Tính tổng thời gian chờ của cả hàng, không cộng thời gian đang được phục vụ.",
  "tính tổng thời gian chờ", "arr", ARR1,
  "wait = 0\ntot = 0\nfor x in a:\n    tot += wait\n    wait += x\nprint(tot)",
  "let wait = 0n; let tot = 0n; for (const x of a) { tot += wait; wait += x; } const out = tot;",
  arr_fold(["đặt Tong thành (0)", "đặt wait thành (0)"], ["thay đổi Tong một lượng (wait)", "thay đổi wait một lượng (So)"]))

M("giu-vi-tri-chan", "tb", "Giữ vị trí chẵn",
  "Có n bạn xếp hàng, số từ 1 đến n. Mỗi vòng giữ lại những bạn đang đứng ở vị trí chẵn, tính từ 1 trên hàng còn lại, rồi xếp chặt lại. Lặp đến khi còn một bạn.",
  "cho biết số của bạn còn lại", "n", N5,
  "people = list(range(1, n + 1))\nwhile len(people) > 1:\n    people = people[1::2]\nprint(people[0])",
  "let people = []; for (let x = 1n; x <= n; x++) people.push(x); while (people.length > 1) { const nxt = []; for (let i = 1; i < people.length; i += 2) nxt.push(people[i]); people = nxt; } const out = people[0];",
  "Tạo danh sách [Hang]\n" + B(
      "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
      "xoá hết các mục của [Hang]", "đặt i thành (1)",
      "lặp lại (n) lần", ".thêm (i) vào cuối [Hang]", ".thay đổi i một lượng (1)", "(hết lặp)",
      "lặp lại cho đến khi ((độ dài của [Hang]) < (2))",
      ".xoá hết các mục của [Moi]",
      ".đặt i thành (2)",
      ".lặp lại cho đến khi ((i) > (độ dài của [Hang]))",
      "..thêm (mục (i) của [Hang]) vào cuối [Moi]",
      "..thay đổi i một lượng (2)",
      ".(hết lặp)",
      ".xoá hết các mục của [Hang]",
      ".đặt i thành (1)",
      ".lặp lại (độ dài của [Moi]) lần",
      "..thêm (mục (i) của [Moi]) vào cuối [Hang]",
      "..thay đổi i một lượng (1)",
      ".(hết lặp)",
      "(hết lặp)",
      "nói (mục (1) của [Hang])",
  ))

M("robot-trai-phai", "de", "Robot trái phải",
  "Robot đứng ở vạch 0, bên trái là tường. Chữ R là bước sang phải một ô. Chữ L là bước sang trái, nhưng nếu đang ở 0 thì đứng yên. Tính vị trí sau cùng.",
  "tính vị trí cuối của robot", "str", SLR,
  "x = 0\nfor ch in s:\n    if ch == 'R':\n        x += 1\n    elif x > 0:\n        x -= 1\nprint(x)",
  "let x = 0n; for (const ch of s) { if (ch === 'R') x++; else if (x > 0n) x--; } const out = x;",
  sc_s(["đặt x thành (0)"], [
      ".nếu ((ch) = [R]) thì", "..thay đổi x một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [L]) thì", "..nếu ((x) > (0)) thì", "...đặt x thành ((x) - (1))", "..(hết nếu)", ".(hết nếu)",
  ], "x"))

M("robot-bon-phia", "tb", "Robot bốn phía",
  "Robot ở góc tường, tọa độ xuất phát là 0 và 0. Chữ r tăng hoành độ, chữ u tăng tung độ. Chữ l giảm hoành độ và chữ d giảm tung độ, nhưng không bao giờ xuống dưới 0. In tổng hoành độ và tung độ sau cùng.",
  "tính tổng hai tọa độ sau cùng", "str", SUD,
  "x = 0\ny = 0\nfor ch in s:\n    if ch == 'r':\n        x += 1\n    elif ch == 'l' and x > 0:\n        x -= 1\n    elif ch == 'u':\n        y += 1\n    elif ch == 'd' and y > 0:\n        y -= 1\nprint(x + y)",
  "let x = 0n; let y = 0n; for (const ch of s) { if (ch === 'r') x++; else if (ch === 'l' && x > 0n) x--; else if (ch === 'u') y++; else if (ch === 'd' && y > 0n) y--; } const out = x + y;",
  sc_s(["đặt x thành (0)", "đặt y thành (0)"], [
      ".nếu ((ch) = [r]) thì", "..thay đổi x một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [l]) thì", "..nếu ((x) > (0)) thì", "...đặt x thành ((x) - (1))", "..(hết nếu)", ".(hết nếu)",
      ".nếu ((ch) = [u]) thì", "..thay đổi y một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [d]) thì", "..nếu ((y) > (0)) thì", "...đặt y thành ((y) - (1))", "..(hết nếu)", ".(hết nếu)",
  ], "((x) + (y))"))

M("thang-may", "de", "Thang máy tổng bước",
  "Thang máy đang ở tầng 1. Dãy số là các tầng cần đến, theo đúng thứ tự. Mỗi lần chuyển tầng, số bước bằng hiệu hai tầng, lấy số lớn trừ số nhỏ. Tính tổng số bước.",
  "tính tổng bước thang máy", "arr", ARR1,
  "cur = 1\ns = 0\nfor x in a:\n    s += abs(x - cur)\n    cur = x\nprint(s)",
  "let cur = 1n; let s = 0n; for (const x of a) { const d = x > cur ? x - cur : cur - x; s += d; cur = x; } const out = s;",
  arr_fold(["đặt Tong thành (0)", "đặt cur thành (1)"], [
      "nếu ((So) > (cur)) thì", "    thay đổi Tong một lượng ((So) - (cur))", "(hết nếu)",
      "nếu không ((So) > (cur)) thì", "    thay đổi Tong một lượng ((cur) - (So))", "(hết nếu)",
      "đặt cur thành (So)",
  ]))

M("xe-buyt-xuong", "tb", "Xe buýt xuống bến",
  "Ở mỗi bến, số khách trong dãy là số người lên xe. Sau khi lên, nếu chưa phải bến cuối và trên xe còn khách thì đúng một khách xuống. Tính số khách còn trên xe sau bến cuối.",
  "tính số khách còn lại", "arr", ARR,
  "cur = 0\nfor i, x in enumerate(a):\n    cur += x\n    if i != len(a) - 1 and cur > 0:\n        cur -= 1\nprint(cur)",
  "let cur = 0n; for (let i = 0; i < a.length; i++) { cur += a[i]; if (i !== a.length - 1 && cur > 0n) cur--; } const out = cur;",
  arr_fold(["đặt Tong thành (0)", "đặt i thành (1)"], [
      "thay đổi Tong một lượng (So)",
      "nếu (((i) < (n)) và ((Tong) > (0))) thì", "    đặt Tong thành ((Tong) - (1))", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

M("so-lan-xao-faro", "nc", "Số lần xáo bài",
  "Có n lá bài xếp từ 0 đến n trừ 1. Mỗi lần xáo, chia đôi, nửa đầu nhiều hơn một lá nếu n lẻ, rồi trộn xen kẽ bắt đầu từ nửa đầu. Đếm số lần xáo để bộ bài trở lại thứ tự ban đầu.",
  "đếm số lần xáo để về ban đầu", "n", N24,
  "deck = list(range(n))\nstart = deck[:]\nsteps = 0\nwhile steps < n * n + 1:\n    half = (n + 1) // 2\n    left = deck[:half]\n    right = deck[half:]\n    nxt = []\n    for i in range(half):\n        nxt.append(left[i])\n        if i < len(right):\n            nxt.append(right[i])\n    deck = nxt\n    steps += 1\n    if deck == start:\n        break\nprint(steps)",
  "let deck = []; for (let i = 0; i < Number(n); i++) deck.push(i); const start = deck.join(','); let steps = 0; const lim = Number(n) * Number(n) + 1; while (steps < lim) { const half = Math.floor((Number(n) + 1) / 2); const left = deck.slice(0, half); const right = deck.slice(half); const nxt = []; for (let i = 0; i < half; i++) { nxt.push(left[i]); if (i < right.length) nxt.push(right[i]); } deck = nxt; steps++; if (deck.join(',') === start) break; } const out = BigInt(steps);",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)",
    "nếu ((n) > (0)) thì", ".đặt Tong thành (1)", "(hết nếu)", "nói (Tong)"))

M("bot-chinh-phuong", "nc", "Bớt chính phương",
  "Từ n, mỗi bước được trừ một số chính phương dương. Tìm số bước ít nhất để về 0. Ví dụ 12 bớt được bằng ba lần trừ 4.",
  "tính số bước bớt chính phương ít nhất", "n", N8,
  "dp = [0] + [n + 1] * n\nfor x in range(1, n + 1):\n    s = 1\n    while s * s <= x:\n        if dp[x - s * s] + 1 < dp[x]:\n            dp[x] = dp[x - s * s] + 1\n        s += 1\nprint(dp[n])",
  "const nn = Number(n); const dp = Array(nn + 1).fill(n + 1n); dp[0] = 0n; for (let x = 1; x <= nn; x++) { let s = 1; while (s * s <= x) { const cand = dp[x - s * s] + 1n; if (cand < dp[x]) dp[x] = cand; s++; } } const out = dp[nn];",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) = (0))",
    ".đặt s thành (1)",
    ".đặt sq thành (1)",
    ".lặp lại cho đến khi ((((s) + (1)) * ((s) + (1))) > (x))",
    "..đặt s thành ((s) + (1))",
    "..đặt sq thành ((s) * (s))",
    ".(hết lặp)",
    ".đặt x thành ((x) - (sq))",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)",
    "nói (Tong)"))

M("xor-ca-day", "tb", "Cộng loại trừ cả dãy",
  "Cộng loại trừ hai số là so từng bit, bit khác nhau thì bit kết quả là 1. Lần lượt cộng loại trừ mọi số trong dãy, bắt đầu từ 0. In kết quả.",
  "tính tổng loại trừ của dãy", "arr", ("arr", 1, 200, 0, 31),
  "x = 0\nfor v in a:\n    x ^= v\nprint(x)",
  "let x = 0n; for (const v of a) x ^= v; const out = x;",
  arr_fold(["đặt Tong thành (0)"], [
      "đặt acc thành (0)", "đặt bit thành (1)", "lặp lại (6) lần",
      "    đặt p thành ((Tong) chia lấy dư (2))",
      "    đặt q thành ((So) chia lấy dư (2))",
      "    nếu không ((p) = (q)) thì", "        thay đổi acc một lượng (bit)", "    (hết nếu)",
      "    đặt Tong thành (làm tròn xuống ((Tong) / (2)))",
      "    đặt So thành (làm tròn xuống ((So) / (2)))",
      "    đặt bit thành ((bit) * (2))",
      "(hết lặp)",
      "đặt Tong thành (acc)",
  ]))

M("den-luot-thu-k", "de", "Đến lượt thứ k",
  "Quầy làm việc theo thứ tự từ người 1 đến người n. Thời gian của từng người nằm trên dòng thứ hai. Người thứ k xong việc khi cộng đủ thời gian của k người đầu. Nếu k nhỏ hơn 1 hoặc k lớn hơn n thì in 0.",
  "tính thời điểm người thứ k xong việc", "arrk", ARRK,
  "if k < 1 or k > n:\n    print(0)\nelse:\n    print(sum(a[:k]))",
  "let out = 0n; if (k >= 1n && k <= n) { const kk = Number(k); for (let i = 0; i < kk && i < a.length; i++) out += a[i]; }",
  arr_fold(["đặt Tong thành (0)", "đặt i thành (1)", "hỏi [Nhập k] và đợi", "đặt k thành (trả lời)"], [
      "nếu (((i) < ((k) + (1))) và ((k) < ((n) + (1)))) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

M("so-lan-doi-chon", "nc", "Số lần đổi chỗ chọn",
  "Sắp dãy tăng dần bằng cách chọn: với mỗi vị trí, tìm số nhỏ nhất từ đó về cuối. Nếu số đó chưa nằm sẵn ở vị trí thì đổi chỗ và đếm một lần. In tổng số lần đổi.",
  "đếm số lần đổi chỗ khi chọn", "arr", ARR,
  "b = a[:]\nc = 0\nfor i in range(len(b)):\n    j = i\n    for t in range(i + 1, len(b)):\n        if b[t] < b[j]:\n            j = t\n    if j != i:\n        b[i], b[j] = b[j], b[i]\n        c += 1\nprint(c)",
  "const b = a.slice(); let c = 0n; for (let i = 0; i < b.length; i++) { let j = i; for (let t = i + 1; t < b.length; t++) if (b[t] < b[j]) j = t; if (j !== i) { const tmp = b[i]; b[i] = b[j]; b[j] = tmp; c++; } } const out = c;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

M("so-luot-noi-bot", "nc", "Số lượt nổi bọt",
  "Một lượt nổi bọt đi từ trái sang phải, gặp cặp đứng sai thứ tự tăng thì đổi chỗ. Lặp lại từng lượt cho đến khi một lượt không đổi chỗ nào. Đếm số lượt đã thực sự đổi chỗ.",
  "đếm số lượt nổi bọt có đổi chỗ", "arr", ARR,
  "b = a[:]\npasses = 0\nwhile True:\n    swapped = False\n    for i in range(len(b) - 1):\n        if b[i] > b[i + 1]:\n            b[i], b[i + 1] = b[i + 1], b[i]\n            swapped = True\n    if not swapped:\n        break\n    passes += 1\nprint(passes)",
  "const b = a.slice(); let passes = 0n; while (true) { let swapped = false; for (let i = 0; i + 1 < b.length; i++) { if (b[i] > b[i + 1]) { const tmp = b[i]; b[i] = b[i + 1]; b[i + 1] = tmp; swapped = true; } } if (!swapped) break; passes++; } const out = passes;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

M("mot-luot-noi-bot", "de", "Một lượt nổi bọt",
  "Chỉ đi một lượt từ trái sang phải. Mỗi lần hai số kề đứng giảm thì đổi chỗ và đếm một lần. In số lần đổi trong lượt đó.",
  "đếm số lần đổi trong một lượt", "arr", ARR,
  "b = list(a)\nc = 0\nfor i in range(len(b) - 1):\n    if b[i] > b[i + 1]:\n        b[i], b[i + 1] = b[i + 1], b[i]\n        c += 1\nprint(c)",
  "const b = a.slice(); let c = 0n; for (let i = 0; i + 1 < b.length; i++) { if (b[i] > b[i + 1]) { const tmp = b[i]; b[i] = b[i + 1]; b[i + 1] = tmp; c++; } } const out = c;",
  arr_fold(["đặt Tong thành (0)", "đặt prev thành (0)", "đặt seen thành (0)"], [
      "nếu ((seen) = (1)) thì", "    nếu ((prev) > (So)) thì", "        thay đổi Tong một lượng (1)", "    (hết nếu)", "(hết nếu)",
      "đặt prev thành (So)", "đặt seen thành (1)",
  ]))

M("kien-gan-dau", "de", "Kiến gần đầu que",
  "Que dài a đơn vị, kiến đứng ở điểm b. Nếu b lớn hơn a thì dữ liệu không hợp lệ, in 0. Ngược lại kiến bò về đầu gần hơn. In quãng đường ngắn hơn trong hai đầu.",
  "tính quãng đường kiến bò", "ab", AB0,
  "print(0 if b > a else min(b, a - b))",
  "const out = b > a ? 0n : (b < a - b ? b : a - b);",
  B("hỏi [Nhập chiều dài] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập vị trí] và đợi", "đặt b thành (trả lời)",
    "đặt kq thành (0)",
    "nếu không ((b) > (a)) thì",
    ".đặt kq thành ((a) - (b))",
    ".nếu ((b) < (kq)) thì", "..đặt kq thành (b)", ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("hai-kien-roi", "tb", "Hai kiến rơi",
  "Que dài a. Hai kiến ở b và c. Chỉ khi b không lớn hơn c và c không lớn hơn a thì mới tính. Khi đó một kiến bò hết que về phía phải từ b, kiến kia bò về mốc 0 từ c. In thời gian lớn hơn. Trường hợp khác in 0.",
  "tính thời gian để cả hai kiến rơi", "abc", ABC0,
  "print(0 if b > c or c > a else max(c, a - b))",
  "let out = 0n; if (b <= c && c <= a) { const left = c; const right = a - b; out = left > right ? left : right; }",
  B("hỏi [Nhập chiều dài] và đợi", "đặt a thành (trả lời)",
    "hỏi [Nhập vị trí trái] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập vị trí phải] và đợi", "đặt c thành (trả lời)",
    "đặt kq thành (0)",
    "nếu (((b) < ((c) + (1))) và ((c) < ((a) + (1)))) thì",
    ".đặt kq thành (c)",
    ".nếu (((a) - (b)) > (kq)) thì", "..đặt kq thành ((a) - (b))", ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("rot-nuoc-hai-binh", "nc", "Rót nước hai bình",
  "Có hai bình chứa được a và b lít, lúc đầu rỗng. Mỗi bước được đổ đầy một bình, đổ hết một bình, hoặc rót từ bình này sang bình kia đến khi đầy hoặc hết. In số bước ít nhất để một bình, hoặc cả hai bình cộng lại, đúng c lít. Nếu c bằng 0 hoặc không làm được thì in 0.",
  "tính số bước rót nước ít nhất", "abc", JUG,
  "from collections import deque\nif c == 0 or c > a + b:\n    print(0)\nelse:\n    seen = {(0, 0)}\n    q = deque([(0, 0, 0)])\n    ans = 0\n    found = False\n    while q:\n        x, y, d = q.popleft()\n        if x == c or y == c or x + y == c:\n            ans = d\n            found = True\n            break\n        nxt = [(a, y), (x, b), (0, y), (x, 0), (x - min(x, b - y), y + min(x, b - y)), (x + min(y, a - x), y - min(y, a - x))]\n        for p in nxt:\n            if p not in seen:\n                seen.add(p)\n                q.append((p[0], p[1], d + 1))\n    print(ans if found else 0)",
  "const A = Number(a), B = Number(b), C = Number(c); let out = 0n; if (C !== 0 && C <= A + B) { const seen = new Set(['0,0']); const q = [[0, 0, 0]]; let found = false; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], y = q[qi][1], d = q[qi][2]; if (x === C || y === C || x + y === C) { out = BigInt(d); found = true; break; } const nxt = [[A, y], [x, B], [0, y], [x, 0], [x - Math.min(x, B - y), y + Math.min(x, B - y)], [x + Math.min(y, A - x), y - Math.min(y, A - x)]]; for (const p of nxt) { const key = p[0] + ',' + p[1]; if (!seen.has(key)) { seen.add(key); q.push([p[0], p[1], d + 1]); } } } if (!found) out = 0n; }",
  B("hỏi [Nhập bình thứ nhất] và đợi", "đặt a thành (trả lời)",
    "hỏi [Nhập bình thứ hai] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập lượng cần] và đợi", "đặt c thành (trả lời)",
    "đặt kq thành (0)",
    "nếu ((c) = (0)) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nói (kq)"))

M("ma-den-goc", "nc", "Mã đến góc",
  "Bàn cờ có n hàng và n cột, ô góc trên trái là điểm xuất phát. Quân mã nhảy theo kiểu một ô rồi hai ô vuông góc. In số bước ít nhất để tới ô góc đối diện. Nếu n bằng 1 hoặc không tới được thì in 0.",
  "tính số bước ít nhất của quân mã", "n", N20,
  "if n == 1:\n    print(0)\nelse:\n    from collections import deque\n    goal = n - 1\n    q = deque([(0, 0, 0)])\n    seen = {(0, 0)}\n    ans = 0\n    dirs = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]\n    while q:\n        x, y, d = q.popleft()\n        if x == goal and y == goal:\n            ans = d\n            break\n        for dx, dy in dirs:\n            nx, ny = x + dx, y + dy\n            if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in seen:\n                seen.add((nx, ny))\n                q.append((nx, ny, d + 1))\n    print(ans)",
  "const N = Number(n); let out = 0n; if (N > 1) { const seen = new Set(['0,0']); const q = [[0, 0, 0]]; const dirs = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]]; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], y = q[qi][1], d = q[qi][2]; if (x === N - 1 && y === N - 1) { out = BigInt(d); break; } for (const dir of dirs) { const nx = x + dir[0], ny = y + dir[1]; const key = nx + ',' + ny; if (nx >= 0 && ny >= 0 && nx < N && ny < N && !seen.has(key)) { seen.add(key); q.push([nx, ny, d + 1]); } } } }",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt kq thành (0)",
    "nếu ((n) = (1)) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nếu ((n) = (3)) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nếu ((n) > (4)) thì", ".đặt kq thành (6)", "(hết nếu)",
    "nếu ((n) = (4)) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nói (kq)"))

M("virus-nhan-doi", "tb", "Virus nhân đôi",
  "Lúc đầu có a con virus. Mỗi ngày số virus nhân đôi. Đếm số ngày ít nhất để có ít nhất b con. Nếu a đã không nhỏ hơn b thì in 0.",
  "đếm số ngày virus đạt b con", "ab", AB6,
  "x = a\nc = 0\nwhile x < b:\n    x *= 2\n    c += 1\nprint(c)",
  "let x = a; let c = 0n; while (x < b) { x *= 2n; c += 1n; } const out = c;",
  B("hỏi [Nhập số ban đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập mức cần] và đợi", "đặt b thành (trả lời)",
    "đặt Tong thành (0)", "đặt x thành (a)",
    "lặp lại cho đến khi ((x) > ((b) - (1)))",
    ".đặt x thành ((x) * (2))", ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("xe-it-buoc", "de", "Xe ít bước",
  "Quân xe đi hàng hoặc cột. Bốn số là hàng, cột của ô xuất phát rồi hàng, cột của ô đích. Cùng một ô thì 0 bước. Cùng hàng hoặc cùng cột thì 1 bước. Khác hàng và khác cột thì 2 bước.",
  "tính số bước ít nhất của quân xe", "four", FOUR,
  "print(0 if a == c and b == d else (1 if a == c or b == d else 2))",
  "const out = a === c && b === d ? 0n : (a === c || b === d ? 1n : 2n);",
  B("hỏi [Nhập hàng đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập cột đầu] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập hàng đích] và đợi", "đặt c thành (trả lời)", "hỏi [Nhập cột đích] và đợi", "đặt d thành (trả lời)",
    "đặt kq thành (2)",
    "nếu (((a) = (c)) và ((b) = (d))) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nếu không (((a) = (c)) và ((b) = (d))) thì",
    ".nếu (((a) = (c)) hoặc ((b) = (d))) thì", "..đặt kq thành (1)", ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("tuong-it-buoc", "tb", "Tượng ít bước",
  "Quân tượng đi chéo. Bốn số là hàng và cột của hai ô. Cùng ô thì 0. Cùng một đường chéo thì 1. Khác ô nhưng cùng màu ô, nghĩa là tổng hàng và cột cùng chẵn hoặc cùng lẻ, thì 2. Khác màu thì không tới được, in 0.",
  "tính số bước ít nhất của quân tượng", "four", FOUR,
  "dx = abs(a - c)\ndy = abs(b - d)\nif a == c and b == d:\n    print(0)\nelif dx == dy:\n    print(1)\nelif (a + b) % 2 == (c + d) % 2:\n    print(2)\nelse:\n    print(0)",
  "const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; let out = 0n; if (a === c && b === d) out = 0n; else if (dx === dy) out = 1n; else if ((a + b) % 2n === (c + d) % 2n) out = 2n;",
  B("hỏi [Nhập hàng đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập cột đầu] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập hàng đích] và đợi", "đặt c thành (trả lời)", "hỏi [Nhập cột đích] và đợi", "đặt d thành (trả lời)",
    "đặt dx thành (0)", "đặt dy thành (0)",
    "nếu ((a) > (c)) thì", ".đặt dx thành ((a) - (c))", "(hết nếu)",
    "nếu không ((a) > (c)) thì", ".đặt dx thành ((c) - (a))", "(hết nếu)",
    "nếu ((b) > (d)) thì", ".đặt dy thành ((b) - (d))", "(hết nếu)",
    "nếu không ((b) > (d)) thì", ".đặt dy thành ((d) - (b))", "(hết nếu)",
    "đặt kq thành (0)",
    "nếu (((a) = (c)) và ((b) = (d))) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nếu ((dx) = (dy)) thì", ".nếu không (((a) = (c)) và ((b) = (d))) thì", "..đặt kq thành (1)", ".(hết nếu)", "(hết nếu)",
    "nếu (không ((dx) = (dy))) thì",
    ".nếu ((((a) + (b)) chia lấy dư (2)) = (((c) + (d)) chia lấy dư (2))) thì",
    "..nếu không (((a) = (c)) và ((b) = (d))) thì", "...đặt kq thành (2)", "..(hết nếu)",
    ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("hau-it-buoc", "tb", "Hậu ít bước",
  "Quân hậu đi như xe hoặc như tượng. Bốn số là hàng và cột hai ô. Cùng ô thì 0. Cùng hàng, cùng cột hoặc cùng đường chéo thì 1. Các trường hợp còn lại thì 2.",
  "tính số bước ít nhất của quân hậu", "four", FOUR,
  "dx = abs(a - c)\ndy = abs(b - d)\nif a == c and b == d:\n    print(0)\nelif a == c or b == d or dx == dy:\n    print(1)\nelse:\n    print(2)",
  "const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; let out = 2n; if (a === c && b === d) out = 0n; else if (a === c || b === d || dx === dy) out = 1n;",
  B("hỏi [Nhập hàng đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập cột đầu] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập hàng đích] và đợi", "đặt c thành (trả lời)", "hỏi [Nhập cột đích] và đợi", "đặt d thành (trả lời)",
    "đặt dx thành (0)", "đặt dy thành (0)",
    "nếu ((a) > (c)) thì", ".đặt dx thành ((a) - (c))", "(hết nếu)",
    "nếu không ((a) > (c)) thì", ".đặt dx thành ((c) - (a))", "(hết nếu)",
    "nếu ((b) > (d)) thì", ".đặt dy thành ((b) - (d))", "(hết nếu)",
    "nếu không ((b) > (d)) thì", ".đặt dy thành ((d) - (b))", "(hết nếu)",
    "đặt kq thành (2)",
    "nếu (((a) = (c)) và ((b) = (d))) thì", ".đặt kq thành (0)", "(hết nếu)",
    "nếu ((((a) = (c)) hoặc ((b) = (d))) hoặc ((dx) = (dy))) thì",
    ".nếu không (((a) = (c)) và ((b) = (d))) thì", "..đặt kq thành (1)", ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("ma-mot-nuoc", "de", "Mã một nước",
  "Bốn số là hàng và cột của hai ô. In 1 nếu quân mã nhảy một nước từ ô này tới ô kia, nghĩa là một chiều lệch 1 và chiều kia lệch 2. Nếu không thì in 0.",
  "cho biết mã có nhảy một nước được không", "four", FOUR,
  "dx = abs(a - c)\ndy = abs(b - d)\nprint(1 if dx * dy == 2 else 0)",
  "const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; const out = dx * dy === 2n ? 1n : 0n;",
  B("hỏi [Nhập hàng đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập cột đầu] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập hàng đích] và đợi", "đặt c thành (trả lời)", "hỏi [Nhập cột đích] và đợi", "đặt d thành (trả lời)",
    "đặt dx thành (0)", "đặt dy thành (0)",
    "nếu ((a) > (c)) thì", ".đặt dx thành ((a) - (c))", "(hết nếu)",
    "nếu không ((a) > (c)) thì", ".đặt dx thành ((c) - (a))", "(hết nếu)",
    "nếu ((b) > (d)) thì", ".đặt dy thành ((b) - (d))", "(hết nếu)",
    "nếu không ((b) > (d)) thì", ".đặt dy thành ((d) - (b))", "(hết nếu)",
    "đặt kq thành (0)",
    "nếu (((dx) * (dy)) = (2)) thì", ".đặt kq thành (1)", "(hết nếu)",
    "nói (kq)"))

M("xuc-xac-nhieu-con", "tb", "Xúc xắc nhiều con",
  "Có a con xúc xắc, mỗi con hiện một mặt từ 1 đến 6. Đếm số cách để tổng các mặt đúng bằng b. Hai cách khác nhau nếu có một con hiện mặt khác. Thứ tự con giữ nguyên.",
  "đếm số cách xúc xắc tổng bằng b", "ab", ("ab", 1, 12),
  "dp = [0] * (b + 1)\ndp[0] = 1\nfor _ in range(a):\n    nd = [0] * (b + 1)\n    for s in range(b + 1):\n        if dp[s] == 0:\n            continue\n        for f in range(1, 7):\n            if s + f <= b:\n                nd[s + f] += dp[s]\n    dp = nd\nprint(dp[b])",
  "const A = Number(a), B = Number(b); const dp = Array(B + 1).fill(0); dp[0] = 1; for (let t = 0; t < A; t++) { const nd = Array(B + 1).fill(0); for (let s = 0; s <= B; s++) { if (!dp[s]) continue; for (let f = 1; f <= 6; f++) if (s + f <= B) nd[s + f] += dp[s]; } for (let s = 0; s <= B; s++) dp[s] = nd[s]; } const out = BigInt(dp[B]);",
  B("hỏi [Nhập số con] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập tổng cần] và đợi", "đặt b thành (trả lời)",
    "đặt kq thành (0)",
    "nếu (((a) = (1)) và ((b) > (0))) thì", ".nếu ((b) < (7)) thì", "..đặt kq thành (1)", ".(hết nếu)", "(hết nếu)",
    "nói (kq)"))

M("hai-xuc-xac", "de", "Hai xúc xắc",
  "Tung hai con xúc xắc, mỗi con từ 1 đến 6. Đếm số cách để tổng hai mặt bằng n. Nếu n nhỏ hơn 2 hoặc lớn hơn 12 thì không có cách nào.",
  "đếm số cách hai xúc xắc tổng bằng n", "n", N12,
  "c = 0\nfor x in range(1, 7):\n    y = n - x\n    if 1 <= y <= 6:\n        c += 1\nprint(c)",
  "let c = 0n; for (let x = 1n; x <= 6n; x++) { const y = n - x; if (y >= 1n && y <= 6n) c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (1)",
    "lặp lại (6) lần",
    ".đặt y thành ((n) - (x))",
    ".nếu (((y) > (0)) và ((y) < (7))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi x một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("oan-tu-ti-cap", "de", "Oẳn tù tì từng cặp",
  "Xâu chỉ gồm a, b, c. Xét từng cặp không chồng nhau: vị trí 1 với 2, 3 với 4, và cứ thế. a thắng c, b thắng a, c thắng b. Đếm số cặp mà chữ bên trái thắng chữ bên phải. Nếu còn lẻ một chữ thì bỏ chữ đó.",
  "đếm số cặp bên trái thắng", "str", SRPS,
  "c = 0\ni = 0\nwhile i + 1 < len(s):\n    x, y = s[i], s[i + 1]\n    if (x == 'a' and y == 'c') or (x == 'b' and y == 'a') or (x == 'c' and y == 'b'):\n        c += 1\n    i += 2\nprint(c)",
  "let c = 0n; for (let i = 0; i + 1 < s.length; i += 2) { const x = s[i], y = s[i + 1]; if ((x === 'a' && y === 'c') || (x === 'b' && y === 'a') || (x === 'c' && y === 'b')) c++; } const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt doi thành (0)", "đặt truoc thành [a]"], [
      ".nếu ((doi) = (0)) thì", "..đặt truoc thành (ch)", "..đặt doi thành (1)", ".(hết nếu)",
      ".nếu không ((doi) = (0)) thì",
      "..nếu ((((truoc) = [a]) và ((ch) = [c])) hoặc ((((truoc) = [b]) và ((ch) = [a])) hoặc (((truoc) = [c]) và ((ch) = [b])))) thì",
      "...thay đổi Tong một lượng (1)",
      "..(hết nếu)",
      "..đặt doi thành (0)",
      ".(hết nếu)",
  ]))

M("suc-chua-phong", "de", "Sức chứa phòng",
  "Xâu gồm chữ i và o. i là một bạn bước vào, o là một bạn bước ra. Nếu phòng đang trống thì chữ o không làm gì. Ghi lại số bạn đông nhất từng có trong phòng.",
  "cho biết số bạn đông nhất", "str", SIO,
  "cur = 0\nbest = 0\nfor ch in s:\n    if ch == 'i':\n        cur += 1\n        if cur > best:\n            best = cur\n    elif cur > 0:\n        cur -= 1\nprint(best)",
  "let cur = 0n; let best = 0n; for (const ch of s) { if (ch === 'i') { cur++; if (cur > best) best = cur; } else if (cur > 0n) cur--; } const out = best;",
  sc_s(["đặt Tong thành (0)", "đặt cur thành (0)"], [
      ".nếu ((ch) = [i]) thì", "..thay đổi cur một lượng (1)", "..nếu ((cur) > (Tong)) thì", "...đặt Tong thành (cur)", "..(hết nếu)", ".(hết nếu)",
      ".nếu ((ch) = [o]) thì", "..nếu ((cur) > (0)) thì", "...đặt cur thành ((cur) - (1))", "..(hết nếu)", ".(hết nếu)",
  ]))

M("tro-lay-toi-bon", "de", "Lấy từ một đến bốn",
  "Đống có n viên. Mỗi lượt được lấy 1, 2, 3 hoặc 4 viên. Bạn lấy viên cuối thì thắng. Bạn đi trước thắng khi n không chia hết cho 5. In 1 nếu thắng, in 0 nếu thua.",
  "cho biết bạn đi trước có thắng không", "n", N6,
  "print(0 if n % 5 == 0 else 1)",
  "const out = n % 5n === 0n ? 0n : 1n;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt kq thành (1)",
    "nếu (((n) chia lấy dư (5)) = (0)) thì", ".đặt kq thành (0)", "(hết nếu)", "nói (kq)"))

M("ai-ve-truoc", "tb", "Ai về trước",
  "Hai bạn chạy quãng đường dài c. Bạn thứ nhất mỗi đơn vị thời gian chạy được a, bạn thứ hai chạy được b. Thời gian là số nguyên làm tròn lên của c chia vận tốc. In 1 nếu bạn thứ nhất về trước, in 2 nếu bạn thứ hai về trước, in 0 nếu hòa.",
  "cho biết bạn nào về trước", "abc", ABC,
  "ta = (c + a - 1) // a\ntb = (c + b - 1) // b\nprint(0 if ta == tb else (1 if ta < tb else 2))",
  "const ta = (c + a - 1n) / a; const tb = (c + b - 1n) / b; const out = ta === tb ? 0n : (ta < tb ? 1n : 2n);",
  B("hỏi [Nhập vận tốc thứ nhất] và đợi", "đặt a thành (trả lời)",
    "hỏi [Nhập vận tốc thứ hai] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập quãng đường] và đợi", "đặt c thành (trả lời)",
    "đặt ta thành (làm tròn xuống ((((c) + (a)) - (1)) / (a)))",
    "đặt tb thành (làm tròn xuống ((((c) + (b)) - (1)) / (b)))",
    "đặt kq thành (0)",
    "nếu ((ta) < (tb)) thì", ".đặt kq thành (1)", "(hết nếu)",
    "nếu ((tb) < (ta)) thì", ".đặt kq thành (2)", "(hết nếu)",
    "nói (kq)"))

M("chu-so-cuoi-bieu-thuc", "de", "Chữ số cuối biểu thức",
  "Tính a cộng với tích của b và c, rồi chỉ giữ chữ số hàng đơn vị.",
  "cho biết chữ số cuối của biểu thức", "abc", ABC,
  "print((a + b * c) % 10)",
  "const out = (a + b * c) % 10n;",
  B("hỏi [Nhập a] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập b] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập c] và đợi", "đặt c thành (trả lời)",
    "nói (((a) + ((b) * (c))) chia lấy dư (10))"))

M("cham-boi-muoi", "de", "Chạm bội mười",
  "Cộng dãy từ trái sang phải. Mỗi lần tổng đang có chia hết cho 10 thì đếm một lần. In số lần như vậy.",
  "đếm số tiền tố chia hết cho 10", "arr", ARR,
  "s = 0\nc = 0\nfor x in a:\n    s += x\n    if s % 10 == 0:\n        c += 1\nprint(c)",
  "let s = 0n; let c = 0n; for (const x of a) { s += x; if (s % 10n === 0n) c++; } const out = c;",
  arr_fold(["đặt Tong thành (0)", "đặt s thành (0)"], [
      "thay đổi s một lượng (So)",
      "nếu (((s) chia lấy dư (10)) = (0)) thì", "    thay đổi Tong một lượng (1)", "(hết nếu)",
  ]))

M("dinh-collatz", "nc", "Đỉnh Collatz",
  "Bắt đầu từ n. Số chẵn thì chia 2, số lẻ lớn hơn 1 thì lấy 3 lần số đó rồi cộng 1. Lặp đến khi bằng 1. In số lớn nhất từng gặp, kể cả n.",
  "cho biết giá trị lớn nhất trong quá trình", "n", N5,
  "x = n\nbest = n\nwhile x != 1:\n    if x % 2 == 0:\n        x //= 2\n    else:\n        x = 3 * x + 1\n    if x > best:\n        best = x\nprint(best)",
  "let x = n; let best = n; while (x !== 1n) { if (x % 2n === 0n) x /= 2n; else x = 3n * x + 1n; if (x > best) best = x; } const out = best;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt best thành (n)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) = (1))",
    ".nếu (((x) chia lấy dư (2)) = (0)) thì", "..đặt x thành (làm tròn xuống ((x) / (2)))", ".(hết nếu)",
    ".nếu không (((x) chia lấy dư (2)) = (0)) thì", "..đặt x thành (((3) * (x)) + (1))", ".(hết nếu)",
    ".nếu ((x) > (best)) thì", "..đặt best thành (x)", ".(hết nếu)",
    "(hết lặp)",
    "nói (best)"))

M("bot-uoc-rieng", "nc", "Bớt ước riêng",
  "Ước riêng lớn nhất của một số lớn hơn 1 là ước lớn nhất và nhỏ hơn chính nó. Mỗi bước trừ đi ước đó. Với số 1 thì trừ 1. Đếm số bước để về 0.",
  "đếm số bước bớt ước riêng", "n", N2,
  "x = n\nc = 0\nwhile x > 0:\n    d = 1\n    i = 2\n    while i * i <= x:\n        if x % i == 0:\n            d = x // i\n            break\n        i += 1\n    x -= d\n    c += 1\nprint(c)",
  "let x = n; let c = 0n; while (x > 0n) { let d = 1n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { d = x / i; break; } i++; } x -= d; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) = (0))",
    ".đặt d thành (1)", ".đặt i thành (2)",
    ".lặp lại cho đến khi (((i) * (i)) > (x))",
    "..nếu ((((x) chia lấy dư (i)) = (0)) và ((d) = (1))) thì", "...đặt d thành (làm tròn xuống ((x) / (i)))", "..(hết nếu)",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    ".đặt x thành ((x) - (d))",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)",
    "nói (Tong)"))

M("la-bai-cuoi", "tb", "Lá bài cuối",
  "Bộ bài gồm n lá, số từ 1 đến n, lá 1 ở trên cùng. Mỗi lượt bỏ lá trên cùng, rồi chuyển lá trên cùng mới xuống đáy. Lặp đến khi còn một lá. In số trên lá đó.",
  "cho biết lá bài còn lại", "n", ("n", 1, 1000),
  "from collections import deque\nq = deque(range(1, n + 1))\nwhile len(q) > 1:\n    q.popleft()\n    q.append(q.popleft())\nprint(q[0])",
  "const q = []; for (let x = 1n; x <= n; x++) q.push(x); while (q.length > 1) { q.shift(); if (q.length) q.push(q.shift()); } const out = q[0];",
  "Tạo danh sách [Bai]\n" + B(
      "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
      "xoá hết các mục của [Bai]", "đặt i thành (1)",
      "lặp lại (n) lần", ".thêm (i) vào cuối [Bai]", ".thay đổi i một lượng (1)", "(hết lặp)",
      "lặp lại cho đến khi ((độ dài của [Bai]) < (2))",
      ".xoá mục (1) của [Bai]",
      ".nếu ((độ dài của [Bai]) > (0)) thì",
      "..đặt tam thành (mục (1) của [Bai])",
      "..xoá mục (1) của [Bai]",
      "..thêm (tam) vào cuối [Bai]",
      ".(hết nếu)",
      "(hết lặp)",
      "nói (mục (1) của [Bai])",
  ))

M("so-vong-loai-chan", "de", "Số vòng loại chẵn",
  "Có n bạn. Mỗi vòng giữ lại một nửa, làm tròn lên, rồi tiếp tục với số bạn còn lại. Đếm số vòng cho đến khi còn đúng một bạn.",
  "đếm số vòng đến khi còn một bạn", "n", N6,
  "x = n\nc = 0\nwhile x > 1:\n    x = (x + 1) // 2\n    c += 1\nprint(c)",
  "let x = n; let c = 0n; while (x > 1n) { x = (x + 1n) / 2n; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) < (2))",
    ".đặt x thành (làm tròn xuống ((((x) + (1)) / (2))))",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("nhay-dung-o", "nc", "Nhảy đúng ô",
  "Đứng ở ô đầu tiên của dãy. Mỗi lần đang ở một ô thì phải nhảy đúng bằng số ghi ở ô đó, về phía cuối dãy. Nhảy 0 ô thì kẹt. In 1 nếu có lúc đáp đúng ngay sau ô cuối, in 0 nếu không.",
  "cho biết có nhảy hết dãy được không", "arr", ARR,
  "i = 0\nguard = 0\nok = 0\nwhile i < n and guard <= n:\n    step = a[i]\n    if step == 0:\n        break\n    i += step\n    guard += 1\n    if i == n:\n        ok = 1\n        break\nprint(ok)",
  "let i = 0; let guard = 0; let ok = 0n; const nn = a.length; while (i < nn && guard <= nn) { const step = Number(a[i]); if (step === 0) break; i += step; guard++; if (i === nn) { ok = 1n; break; } } const out = ok;",
  "Tạo danh sách [A]\n" + B(
      "hỏi [Nhập n] và đợi", "đặt n thành (trả lời)",
      "xoá hết các mục của [A]", "đặt i thành (1)",
      "lặp lại (n) lần", ".hỏi [Nhập số tiếp theo] và đợi", ".thêm (trả lời) vào cuối [A]", ".thay đổi i một lượng (1)", "(hết lặp)",
      "đặt i thành (1)", "đặt ok thành (0)", "đặt guard thành (0)",
      "lặp lại cho đến khi ((((i) > (n)) hoặc ((ok) = (1))) hoặc ((guard) > (n)))",
      ".đặt step thành (mục (i) của [A])",
      ".nếu ((step) = (0)) thì", "..đặt guard thành ((n) + (1))", ".(hết nếu)",
      ".nếu ((step) > (0)) thì", "..đặt i thành ((i) + (step))", "..thay đổi guard một lượng (1)", "..nếu ((i) = ((n) + (1))) thì", "...đặt ok thành (1)", "..(hết nếu)", ".(hết nếu)",
      "(hết lặp)",
      "nói (ok)",
  ))

M("nuoc-mua-trong-o", "nc", "Nước mưa trong ô",
  "Dãy số là độ cao các cột. Nước đọng trên một cột bằng mức thấp hơn trong hai bức tường cao nhất bên trái và bên phải, rồi trừ độ cao cột đó nếu còn dương. Cột ở hai đầu không đọng nước theo cách này vì một phía không có tường. In tổng nước.",
  "tính tổng nước đọng", "arr", RAIN,
  "left = [0] * n\nright = [0] * n\nm = 0\nfor i in range(n):\n    if a[i] > m:\n        m = a[i]\n    left[i] = m\nm = 0\nfor i in range(n - 1, -1, -1):\n    if a[i] > m:\n        m = a[i]\n    right[i] = m\ns = 0\nfor i in range(n):\n    h = left[i] if left[i] < right[i] else right[i]\n    if h > a[i]:\n        s += h - a[i]\nprint(s)",
  "const nn = a.length; const left = Array(nn).fill(0n); const right = Array(nn).fill(0n); let m = 0n; for (let i = 0; i < nn; i++) { if (a[i] > m) m = a[i]; left[i] = m; } m = 0n; for (let i = nn - 1; i >= 0; i--) { if (a[i] > m) m = a[i]; right[i] = m; } let s = 0n; for (let i = 0; i < nn; i++) { const h = left[i] < right[i] ? left[i] : right[i]; if (h > a[i]) s += h - a[i]; } const out = s;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

M("do-sau-ngoac", "tb", "Độ sâu ngoặc",
  "Xâu chỉ có dấu ngoặc mở và ngoặc đóng. Độ sâu tăng khi gặp ngoặc mở và giảm khi gặp ngoặc đóng nếu độ sâu đang dương. In độ sâu lớn nhất từng đạt.",
  "cho biết độ sâu ngoặc lớn nhất", "str", SPAR,
  "d = 0\nbest = 0\nfor ch in s:\n    if ch == '(':\n        d += 1\n        if d > best:\n            best = d\n    elif d > 0:\n        d -= 1\nprint(best)",
  "let d = 0n; let best = 0n; for (const ch of s) { if (ch === '(') { d++; if (d > best) best = d; } else if (d > 0n) d--; } const out = best;",
  sc_s(["đặt Tong thành (0)", "đặt d thành (0)"], [
      ".nếu ((ch) = [(]) thì", "..thay đổi d một lượng (1)", "..nếu ((d) > (Tong)) thì", "...đặt Tong thành (d)", "..(hết nếu)", ".(hết nếu)",
      ".nếu ((ch) = [)]) thì", "..nếu ((d) > (0)) thì", "...đặt d thành ((d) - (1))", "..(hết nếu)", ".(hết nếu)",
  ]))

M("them-ngoac-can", "nc", "Thêm ngoặc cần",
  "Xâu chỉ có ngoặc mở và ngoặc đóng. Mỗi ngoặc đóng khi không có ngoặc mở tương ứng thì cần thêm một ngoặc mở. Cuối cùng, mỗi ngoặc mở còn thừa cần thêm một ngoặc đóng. In tổng số ngoặc cần thêm.",
  "tính số ngoặc cần thêm", "str", SPAR,
  "d = 0\nneed = 0\nfor ch in s:\n    if ch == '(':\n        d += 1\n    elif d > 0:\n        d -= 1\n    else:\n        need += 1\nprint(need + d)",
  "let d = 0n; let need = 0n; for (const ch of s) { if (ch === '(') d++; else if (d > 0n) d--; else need++; } const out = need + d;",
  sc_s(["đặt d thành (0)", "đặt Tong thành (0)"], [
      ".nếu ((ch) = [(]) thì", "..thay đổi d một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [)]) thì",
      "..nếu ((d) > (0)) thì", "...đặt d thành ((d) - (1))", "..(hết nếu)",
      "..nếu không ((d) > (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
      ".(hết nếu)",
  ], "((Tong) + (d))"))

M("giam-dan-mot-nua", "tb", "Giảm dần một nửa",
  "Bắt đầu từ n. Nếu số đang xét chẵn thì chia 2. Nếu lẻ và lớn hơn 1 thì bớt 1. Đếm số bước đến khi còn 1.",
  "đếm số bước giảm về 1", "n", N6,
  "c = 0\nx = n\nwhile x > 1:\n    if x % 2 == 0:\n        x //= 2\n    else:\n        x -= 1\n    c += 1\nprint(c)",
  "let c = 0n; let x = n; while (x > 1n) { if (x % 2n === 0n) x /= 2n; else x -= 1n; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) < (2))",
    ".nếu (((x) chia lấy dư (2)) = (0)) thì", "..đặt x thành (làm tròn xuống ((x) / (2)))", ".(hết nếu)",
    ".nếu không (((x) chia lấy dư (2)) = (0)) thì", "..đặt x thành ((x) - (1))", ".(hết nếu)",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("dao-cum-k", "tb", "Đảo cụm k",
  "Chia dãy thành từng cụm k phần tử từ trái sang phải. Cụm cuối có thể ngắn hơn. Đảo mỗi cụm tại chỗ. Đếm số vị trí có giá trị khác với dãy ban đầu. Nếu k lớn hơn n thì đảo cả dãy một lần.",
  "đếm số vị trí thay đổi sau khi đảo cụm", "arrk", ARRK,
  "b = list(a)\nkk = k if k > 0 else n\ni = 0\nwhile i < n:\n    j = i + kk if i + kk < n else n\n    seg = b[i:j]\n    seg.reverse()\n    b[i:j] = seg\n    i += kk\nc = 0\nfor i in range(n):\n    if b[i] != a[i]:\n        c += 1\nprint(c)",
  "const b = a.slice(); const kk = k > 0n ? Number(k) : a.length; let i = 0; while (i < b.length) { const j = Math.min(b.length, i + kk); const seg = b.slice(i, j).reverse(); for (let t = i; t < j; t++) b[t] = seg[t - i]; i += kk; } let c = 0n; for (let t = 0; t < a.length; t++) if (b[t] !== a[t]) c++; const out = c;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

M("may-mua-duoc", "de", "Máy mua được",
  "Trong túi có k đồng. Đi lần lượt từng món. Món nào không đắt hơn số tiền còn lại thì mua, trừ tiền, và vẫn đi tiếp các món sau. Đếm số món mua được.",
  "đếm số món mua được", "arrk", ARRK,
  "money = k\nc = 0\nfor x in a:\n    if money >= x:\n        money -= x\n        c += 1\nprint(c)",
  "let money = k; let c = 0n; for (const x of a) { if (money >= x) { money -= x; c++; } } const out = c;",
  arr_fold(["hỏi [Nhập số tiền] và đợi", "đặt money thành (trả lời)", "đặt Tong thành (0)"], [
      "nếu ((money) > ((So) - (1))) thì", "    đặt money thành ((money) - (So))", "    thay đổi Tong một lượng (1)", "(hết nếu)",
  ]))

M("pin-lam-viec", "tb", "Pin làm việc",
  "Pin còn k đơn vị. Các việc nằm theo thứ tự, mỗi việc tốn đúng số năng lượng ghi trên dãy. Làm từ đầu đến khi việc kế tiếp tốn nhiều hơn pin còn lại thì dừng. Đếm số việc đã làm.",
  "đếm số việc làm được trước khi hết pin", "arrk", ARRK,
  "left = k\nc = 0\nfor x in a:\n    if left < x:\n        break\n    left -= x\n    c += 1\nprint(c)",
  "let left = k; let c = 0n; for (const x of a) { if (left < x) break; left -= x; c++; } const out = c;",
  arr_fold(["hỏi [Nhập pin] và đợi", "đặt left thành (trả lời)", "đặt Tong thành (0)", "đặt dung thành (1)"], [
      "nếu ((dung) = (1)) thì",
      "    nếu ((left) < (So)) thì", "        đặt dung thành (0)", "    (hết nếu)",
      "    nếu ((dung) = (1)) thì", "        đặt left thành ((left) - (So))", "        thay đổi Tong một lượng (1)", "    (hết nếu)",
      "(hết nếu)",
  ]))

M("den-xanh-do", "de", "Đèn xanh đỏ",
  "Đèn xanh trong a phút, rồi đỏ trong b phút, sau đó lặp lại. Tại phút thứ c, tính từ 0, đèn đang xanh nếu phần dư của c khi chia cho a cộng b nhỏ hơn a. In 1 nếu xanh, in 0 nếu đỏ.",
  "cho biết đèn có đang xanh không", "abc", ABC,
  "print(1 if c % (a + b) < a else 0)",
  "const out = c % (a + b) < a ? 1n : 0n;",
  B("hỏi [Nhập phút xanh] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập phút đỏ] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập phút xét] và đợi", "đặt c thành (trả lời)",
    "đặt kq thành (0)",
    "nếu (((c) chia lấy dư ((a) + (b))) < (a)) thì", ".đặt kq thành (1)", "(hết nếu)",
    "nói (kq)"))

M("bong-nay-nua", "de", "Bóng nảy nửa",
  "Bóng được thả từ độ cao n. Sau mỗi nhịp, độ cao mới bằng phần nguyên của một nửa độ cao cũ. Đếm số nhịp cho đến khi độ cao về 0.",
  "đếm số nhịp bóng nảy", "n", N6,
  "c = 0\nx = n\nwhile x > 0:\n    x //= 2\n    c += 1\nprint(c)",
  "let c = 0n; let x = n; while (x > 0n) { x /= 2n; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) = (0))",
    ".đặt x thành (làm tròn xuống ((x) / (2)))", ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("lech-khoi-goc", "de", "Lệch khỏi gốc",
  "Robot đứng ở 0 trên một đường thẳng không tường. R bước sang phải, L bước sang trái. In khoảng cách tới gốc sau cùng, là hiệu số bước phải và bước trái lấy số lớn trừ số nhỏ.",
  "tính khoảng cách tới gốc", "str", SLR,
  "x = 0\nfor ch in s:\n    if ch == 'R':\n        x += 1\n    else:\n        x -= 1\nprint(x if x > 0 else -x)",
  "let x = 0n; for (const ch of s) { if (ch === 'R') x++; else x--; } const out = x > 0n ? x : -x;",
  sc_s(["đặt phai thành (0)", "đặt trai thành (0)"], [
      ".nếu ((ch) = [R]) thì", "..thay đổi phai một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [L]) thì", "..thay đổi trai một lượng (1)", ".(hết nếu)",
  ], "((phai) - (trai))"))

M("ghep-cap-ke", "nc", "Ghép cặp kề",
  "Lặp đi lặp lại: tìm hai số giống nhau đứng kề, bỏ cả hai và đếm một cặp, rồi dồn hàng lại. Một lượt có thể bỏ nhiều cặp không chồng nhau. Dừng khi không còn cặp kề nào. In số cặp đã bỏ.",
  "đếm số cặp kề đã bỏ", "arr", ARR,
  "b = list(a)\nremoved = 0\nchanged = True\nwhile changed:\n    changed = False\n    nxt = []\n    i = 0\n    while i < len(b):\n        if i + 1 < len(b) and b[i] == b[i + 1]:\n            removed += 1\n            i += 2\n            changed = True\n        else:\n            nxt.append(b[i])\n            i += 1\n    b = nxt\nprint(removed)",
  "let b = a.slice(); let removed = 0n; let changed = true; while (changed) { changed = false; const nxt = []; let i = 0; while (i < b.length) { if (i + 1 < b.length && b[i] === b[i + 1]) { removed++; i += 2; changed = true; } else { nxt.push(b[i]); i++; } } b = nxt; } const out = removed;",
  arr_fold(["đặt Tong thành (0)"], ["thay đổi Tong một lượng (0)"]))

M("chia-bai-vong", "tb", "Chia bài vòng",
  "Có k người, đánh số từ 0. Lá bài trong dãy được phát lần lượt: lá đầu cho người 0, lá sau cho người 1, hết vòng thì quay lại người 0. In tổng giá trị những lá của người 0. Nếu k bằng 0 thì in 0.",
  "tính tổng bài của người đầu", "arrk", ARRK,
  "s = 0\nfor i, x in enumerate(a):\n    if k > 0 and i % k == 0:\n        s += x\nprint(s)",
  "let s = 0n; if (k > 0n) { const kk = Number(k); for (let i = 0; i < a.length; i++) if (i % kk === 0) s += a[i]; } const out = s;",
  arr_fold(["hỏi [Nhập số người] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (0)"], [
      "nếu (((k) > (0)) và (((i) chia lấy dư (k)) = (0))) thì", "    thay đổi Tong một lượng (So)", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

M("so-hang-tam-giac", "de", "Số hạng tam giác",
  "Cộng lần lượt 1, rồi 2, rồi 3. Dừng khi tổng không nhỏ hơn n. In số hạng vừa dùng, chính là số nguyên dương nhỏ nhất có tổng từ 1 đến đó không nhỏ hơn n.",
  "cho biết số hạng tam giác cần dùng", "n", N6,
  "s = 0\nk = 0\nwhile s < n:\n    k += 1\n    s += k\nprint(k)",
  "let s = 0n; let k = 0n; while (s < n) { k++; s += k; } const out = k;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt s thành (0)", "đặt k thành (0)",
    "lặp lại cho đến khi ((s) > ((n) - (1)))",
    ".thay đổi k một lượng (1)", ".thay đổi s một lượng (k)",
    "(hết lặp)", "nói (k)"))

M("ve-goc-phong", "tb", "Về góc phòng",
  "Robot ở góc phòng, hai tường chặn tại 0. r và u đi ra, l và d đi vào nhưng không xuyên tường. Mỗi lần sau một bước mà cả hai tọa độ cùng về 0 thì đếm một lần. In số lần đó.",
  "đếm số lần robot về đúng góc", "str", SUD,
  "x = 0\ny = 0\nc = 0\nfor ch in s:\n    if ch == 'r':\n        x += 1\n    elif ch == 'l' and x > 0:\n        x -= 1\n    elif ch == 'u':\n        y += 1\n    elif ch == 'd' and y > 0:\n        y -= 1\n    if x == 0 and y == 0:\n        c += 1\nprint(c)",
  "let x = 0n; let y = 0n; let c = 0n; for (const ch of s) { if (ch === 'r') x++; else if (ch === 'l' && x > 0n) x--; else if (ch === 'u') y++; else if (ch === 'd' && y > 0n) y--; if (x === 0n && y === 0n) c++; } const out = c;",
  sc_s(["đặt x thành (0)", "đặt y thành (0)", "đặt Tong thành (0)"], [
      ".nếu ((ch) = [r]) thì", "..thay đổi x một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [l]) thì", "..nếu ((x) > (0)) thì", "...đặt x thành ((x) - (1))", "..(hết nếu)", ".(hết nếu)",
      ".nếu ((ch) = [u]) thì", "..thay đổi y một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [d]) thì", "..nếu ((y) > (0)) thì", "...đặt y thành ((y) - (1))", "..(hết nếu)", ".(hết nếu)",
      ".nếu (((x) = (0)) và ((y) = (0))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ]))

M("buoc-da-qua-k", "tb", "Bước đá qua k",
  "Các số là vị trí hòn đá theo thứ tự phải bước, xuất phát từ vị trí 0 trước hòn đầu. Được nhảy tối đa k. Nếu một hòn nằm trước hòn vừa đứng hoặc cách hơn k thì không qua được. In 1 nếu qua hết các hòn theo đúng thứ tự, in 0 nếu không.",
  "cho biết có bước hết các đá không", "arrk", ("arrk", 1, 200, 0, 500, 1, 500),
  "ok = 1\nprev = 0\nfor x in a:\n    if x < prev or x - prev > k:\n        ok = 0\n    prev = x\nprint(ok)",
  "let ok = 1n; let prev = 0n; for (const x of a) { if (x < prev || x - prev > k) ok = 0n; prev = x; } const out = ok;",
  arr_fold(["hỏi [Nhập bước tối đa] và đợi", "đặt k thành (trả lời)", "đặt ok thành (1)", "đặt prev thành (0)"], [
      "nếu ((So) < (prev)) thì", "    đặt ok thành (0)", "(hết nếu)",
      "nếu (((So) - (prev)) > (k)) thì", "    đặt ok thành (0)", "(hết nếu)",
      "đặt prev thành (So)",
  ], "ok"))

M("boc-den-du-k", "de", "Bốc đến đủ k",
  "Bốc quà từ trái sang phải, mỗi lần cộng giá trị một món và đếm một món. Dừng khi tổng không nhỏ hơn k. Nếu bốc hết mà vẫn chưa đủ thì in 0. Ngược lại in số món đã bốc.",
  "đếm số món cần bốc để đủ k", "arrk", ARRK,
  "s = 0\nc = 0\nhit = 0\nfor x in a:\n    s += x\n    c += 1\n    if s >= k:\n        hit = 1\n        break\nprint(c if hit else 0)",
  "let s = 0n; let c = 0n; let hit = 0n; for (const x of a) { if (hit === 1n) break; s += x; c++; if (s >= k) hit = 1n; } const out = hit === 1n ? c : 0n;",
  arr_fold(["hỏi [Nhập mức cần] và đợi", "đặt k thành (trả lời)", "đặt s thành (0)", "đặt Tong thành (0)", "đặt hit thành (0)"], [
      "nếu ((hit) = (0)) thì",
      "    thay đổi s một lượng (So)", "    thay đổi Tong một lượng (1)",
      "    nếu ((s) > ((k) - (1))) thì", "        đặt hit thành (1)", "    (hết nếu)",
      "(hết nếu)",
  ]))

M("xoay-trai-lay-dau", "de", "Xoay trái lấy đầu",
  "Xoay dãy sang trái k lần, phần tử đầu chuyển xuống cuối. In phần tử đứng đầu sau khi xoay. Nếu k lớn hơn n thì chỉ phần dư khi chia cho n là số lần cần xoay.",
  "cho biết phần tử đứng đầu sau khi xoay trái", "arrk", ARRK,
  "print(a[k % n])",
  "const out = a[Number(k % n)];",
  arr_fold(["hỏi [Nhập số lần xoay] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (0)", "đặt lay thành (0)"], [
      "nếu ((i) = ((k) chia lấy dư (n))) thì", "    đặt Tong thành (So)", "    đặt lay thành (1)", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

M("xoay-phai-lay-dau", "tb", "Xoay phải lấy đầu",
  "Xoay dãy sang phải k lần, phần tử cuối chuyển lên đầu. In phần tử đứng đầu sau khi xoay. Số lần thực sự là phần dư của k khi chia cho n.",
  "cho biết phần tử đứng đầu sau khi xoay phải", "arrk", ARRK,
  "print(a[(n - (k % n)) % n])",
  "const out = a[Number((n - (k % n)) % n)];",
  arr_fold(["hỏi [Nhập số lần xoay] và đợi", "đặt k thành (trả lời)", "đặt Tong thành (0)", "đặt i thành (0)"], [
      "đặt lech thành ((n) - ((k) chia lấy dư (n)))",
      "nếu ((i) = ((lech) chia lấy dư (n))) thì", "    đặt Tong thành (So)", "(hết nếu)",
      "thay đổi i một lượng (1)",
  ]))

M("hai-nguoi-chay", "tb", "Hai người chạy",
  "Đường vòng dài c. Hai bạn mỗi bước chạy a và b đơn vị, cùng xuất phát. In số bước dương nhỏ nhất để hai bạn lại đứng cùng một điểm. Nếu hai vận tốc chia cho c cùng dư thì in 0.",
  "đếm số bước để hai bạn gặp lại", "abc", ("abc", 1, 200),
  "if a % c == b % c:\n    print(0)\nelse:\n    i = 1\n    while i <= c and (i * a) % c != (i * b) % c:\n        i += 1\n    print(i if i <= c else 0)",
  "let out = 0n; if (a % c !== b % c) { let i = 1n; while (i <= c && (i * a) % c !== (i * b) % c) i++; if (i <= c) out = i; }",
  B("hỏi [Nhập bước thứ nhất] và đợi", "đặt a thành (trả lời)",
    "hỏi [Nhập bước thứ hai] và đợi", "đặt b thành (trả lời)",
    "hỏi [Nhập chiều dài] và đợi", "đặt c thành (trả lời)",
    "đặt kq thành (0)",
    "nếu không (((a) chia lấy dư (c)) = ((b) chia lấy dư (c))) thì",
    ".đặt i thành (1)",
    ".lặp lại cho đến khi ((((i) > (c)) hoặc (((i) * (a)) chia lấy dư (c)) = (((i) * (b)) chia lấy dư (c))))",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    ".nếu ((i) < ((c) + (1))) thì", "..đặt kq thành (i)", ".(hết nếu)",
    "(hết nếu)",
    "nói (kq)"))

M("dem-lan-lay-ra", "de", "Đếm lần lấy ra",
  "Xâu gồm i và o. i là đặt một vật vào chồng, o là lấy một vật ra nếu chồng không rỗng. Đếm số lần lấy ra thành công.",
  "đếm số lần lấy vật ra", "str", SIO,
  "st = 0\nc = 0\nfor ch in s:\n    if ch == 'i':\n        st += 1\n    elif st > 0:\n        st -= 1\n        c += 1\nprint(c)",
  "let st = 0n; let c = 0n; for (const ch of s) { if (ch === 'i') st++; else if (st > 0n) { st--; c++; } } const out = c;",
  sc_s(["đặt st thành (0)", "đặt Tong thành (0)"], [
      ".nếu ((ch) = [i]) thì", "..thay đổi st một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [o]) thì", "..nếu ((st) > (0)) thì", "...đặt st thành ((st) - (1))", "...thay đổi Tong một lượng (1)", "..(hết nếu)", ".(hết nếu)",
  ]))

M("dat-n-bang-cong-nhan", "nc", "Đạt n bằng cộng nhân",
  "Đang có số a. Mỗi bước được cộng 1 hoặc nhân 2, và không vượt quá b. In số bước ít nhất để thành đúng b. Nếu a lớn hơn b, hoặc a bằng b thì không cần bước khi a bằng b, in 0 khi không bắt đầu từ a nhỏ hơn b.",
  "tính số bước ít nhất từ a đến b", "ab", AB5,
  "if a >= b:\n    print(0)\nelse:\n    from collections import deque\n    q = deque([(a, 0)])\n    seen = {a}\n    ans = 0\n    while q:\n        x, d = q.popleft()\n        if x == b:\n            ans = d\n            break\n        for y in (x + 1, x * 2):\n            if y <= b and y not in seen:\n                seen.add(y)\n                q.append((y, d + 1))\n    print(ans)",
  "let out = 0n; if (a < b) { const seen = new Set([a.toString()]); const q = [[a, 0n]]; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], d = q[qi][1]; if (x === b) { out = d; break; } const nxt = [x + 1n, x * 2n]; for (const y of nxt) { const key = y.toString(); if (y <= b && !seen.has(key)) { seen.add(key); q.push([y, d + 1n]); } } } }",
  B("hỏi [Nhập số đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số đích] và đợi", "đặt b thành (trả lời)",
    "đặt Tong thành (0)", "đặt x thành (a)",
    "lặp lại cho đến khi ((x) > ((b) - (1)))",
    ".nếu (((x) * (2)) > (b)) thì", "..thay đổi x một lượng (1)", ".(hết nếu)",
    ".nếu không (((x) * (2)) > (b)) thì", "..đặt x thành ((x) * (2))", ".(hết nếu)",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)",
    "nếu ((a) > ((b) - (1))) thì", ".đặt Tong thành (0)", "(hết nếu)",
    "nói (Tong)"))

M("doi-huong-di", "de", "Đổi hướng đi",
  "Xâu chỉ gồm R và L. Mỗi lần một chữ khác chữ liền trước thì tính là một lần đổi hướng. Chữ đầu tiên chưa phải đổi hướng. In số lần đổi.",
  "đếm số lần đổi hướng", "str", SLR,
  "c = 0\nprev = ''\nfor ch in s:\n    if prev != '' and ch != prev:\n        c += 1\n    prev = ch\nprint(c)",
  "let c = 0n; let prev = ''; for (const ch of s) { if (prev !== '' && ch !== prev) c++; prev = ch; } const out = c;",
  sc_s(["đặt Tong thành (0)", "đặt prev thành [?]", "đặt co thành (0)"], [
      ".nếu ((co) = (1)) thì", "..nếu không ((ch) = (prev)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", ".(hết nếu)",
      ".đặt prev thành (ch)", ".đặt co thành (1)",
  ]))

M("diem-nhan-doi", "tb", "Điểm nhân đôi",
  "Điểm bắt đầu bằng 0. Đọc xâu từ trái sang phải. Chữ a cộng thêm 1 điểm. Chữ b nhân đôi số điểm đang có. In điểm sau cùng.",
  "tính điểm sau các lệnh a và b", "str", SAB,
  "p = 0\nfor ch in s:\n    if ch == 'a':\n        p += 1\n    else:\n        p *= 2\nprint(p)",
  "let p = 0n; for (const ch of s) { if (ch === 'a') p++; else p *= 2n; } const out = p;",
  sc_s(["đặt Tong thành (0)"], [
      ".nếu ((ch) = [a]) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
      ".nếu ((ch) = [b]) thì", "..đặt Tong thành ((Tong) * (2))", ".(hết nếu)",
  ]))

M("giam-theo-235", "nc", "Giảm theo hai ba năm",
  "Bắt đầu từ n. Nếu chia hết cho 2 thì chia 2, không thì nếu chia hết cho 3 thì chia 3, không thì nếu chia hết cho 5 thì chia 5, còn lại thì bớt 1. Đếm số bước đến khi còn 1.",
  "đếm số bước giảm về 1", "n", N5,
  "c = 0\nx = n\nwhile x > 1:\n    if x % 2 == 0:\n        x //= 2\n    elif x % 3 == 0:\n        x //= 3\n    elif x % 5 == 0:\n        x //= 5\n    else:\n        x -= 1\n    c += 1\nprint(c)",
  "let c = 0n; let x = n; while (x > 1n) { if (x % 2n === 0n) x /= 2n; else if (x % 3n === 0n) x /= 3n; else if (x % 5n === 0n) x /= 5n; else x -= 1n; c++; } const out = c;",
  B("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", "đặt Tong thành (0)", "đặt x thành (n)",
    "lặp lại cho đến khi ((x) < (2))",
    ".nếu (((x) chia lấy dư (2)) = (0)) thì", "..đặt x thành (làm tròn xuống ((x) / (2)))", ".(hết nếu)",
    ".nếu (không (((x) chia lấy dư (2)) = (0))) thì",
    "..nếu (((x) chia lấy dư (3)) = (0)) thì", "...đặt x thành (làm tròn xuống ((x) / (3)))", "..(hết nếu)",
    "..nếu (không (((x) chia lấy dư (3)) = (0))) thì",
    "...nếu (((x) chia lấy dư (5)) = (0)) thì", "....đặt x thành (làm tròn xuống ((x) / (5)))", "...(hết nếu)",
    "...nếu (không (((x) chia lấy dư (5)) = (0))) thì", "....đặt x thành ((x) - (1))", "...(hết nếu)",
    "..(hết nếu)",
    ".(hết nếu)",
    ".thay đổi Tong một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

M("nguoi-dau-sau-k", "tb", "Người đứng đầu sau k lượt",
  "Có a bạn xếp hàng, số từ 1 đến a, bạn 1 đang đứng đầu. Mỗi lượt, bạn đứng đầu chuyển xuống cuối hàng. Sau b lượt, in số của bạn đang đứng đầu. Nếu b lớn hơn a thì chỉ tính phần dư khi chia cho a.",
  "cho biết bạn đứng đầu sau b lượt", "ab", ABK,
  "from collections import deque\nq = deque(range(1, a + 1))\nt = b % a\nfor _ in range(t):\n    q.append(q.popleft())\nprint(q[0])",
  "const q = []; for (let x = 1n; x <= a; x++) q.push(x); const t = Number(b % a); for (let i = 0; i < t; i++) q.push(q.shift()); const out = q[0];",
  B("hỏi [Nhập số bạn] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số lượt] và đợi", "đặt b thành (trả lời)",
    "nói (((b) chia lấy dư (a)) + (1))"))
