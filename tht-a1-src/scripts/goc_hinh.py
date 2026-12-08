# 64 bài lưới và bảng. Không vẽ hình.
MAT = ("mat", 1, 12, 0, 30)
BIN = ("mat", 1, 10, 0, 1)
PROD = ("mat", 1, 6, 0, 9)
N6 = ("n", 1, 1_000_000)
G6 = ("grid", 1, 1_000_000)
GS = ("grid", 1, 300)
GP = ("grid", 1, 12)
FOUR = ("four", 0, 1_000_000)
ABC = ("abc", 1, 80)
NMX = ("nmx", 1, 1_000_000)

def H(pid, diff, title, rule, ask, mode, shape, py, js, sc):
    add(pid, "hinhluoi", diff, title, rule, ask, mode, shape, py, js, sc)

def sc_mat(init, inner, say="Tong"):
    lines = [
        "hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)",
        "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
        *init,
        "đặt r thành (1)",
        "lặp lại (n) lần",
        ".đặt c thành (1)",
        ".lặp lại (m) lần",
        "..hỏi [Nhập một ô] và đợi",
        "..đặt So thành (trả lời)",
        *inner,
        "..thay đổi c một lượng (1)",
        ".(hết lặp)",
        ".thay đổi r một lượng (1)",
        "(hết lặp)",
        f"nói ({say})",
    ]
    return B(*lines)

def sc_ab3(rest):
    return B(
        "hỏi [Nhập số thứ nhất] và đợi", "đặt a thành (trả lời)",
        "hỏi [Nhập số thứ hai] và đợi", "đặt b thành (trả lời)",
        "hỏi [Nhập số thứ ba] và đợi", "đặt c thành (trả lời)",
        *rest,
    )

def sc_four(rest):
    return B(
        "hỏi [Nhập số thứ nhất] và đợi", "đặt a thành (trả lời)",
        "hỏi [Nhập số thứ hai] và đợi", "đặt b thành (trả lời)",
        "hỏi [Nhập số thứ ba] và đợi", "đặt c thành (trả lời)",
        "hỏi [Nhập số thứ tư] và đợi", "đặt d thành (trả lời)",
        *rest,
    )

H("dem-o-duong", "de", "Đếm ô dương",
  "Bảng có các số tự nhiên. Ô dương là ô lớn hơn 0. Cần đếm những ô đó.",
  "đếm số ô dương", "mat", MAT,
  "c = 0\nfor row in g:\n    for x in row:\n        if x > 0:\n            c += 1\nprint(c)",
  "let c = 0n; for (const row of g) for (const x of row) if (x > 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((So) > (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("dem-o-so-khong", "de", "Đếm ô số không",
  "Đếm số ô mang giá trị 0 trên bảng.",
  "đếm số ô bằng 0", "mat", MAT,
  "c = 0\nfor row in g:\n    for x in row:\n        if x == 0:\n            c += 1\nprint(c)",
  "let c = 0n; for (const row of g) for (const x of row) if (x === 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((So) = (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("tong-moi-o", "de", "Tổng mọi ô",
  "Cộng giá trị của mọi ô trên bảng.",
  "tính tổng các ô", "mat", MAT,
  "s = 0\nfor row in g:\n    for x in row:\n        s += x\nprint(s)",
  "let s = 0n; for (const row of g) for (const x of row) s += x; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (So)"]))

H("o-to-nhat", "de", "Ô to nhất",
  "Tìm số lớn nhất xuất hiện trên bảng.",
  "cho biết ô lớn nhất", "mat", MAT,
  "best = g[0][0]\nfor row in g:\n    for x in row:\n        if x > best:\n            best = x\nprint(best)",
  "let best = g[0][0]; for (const row of g) for (const x of row) if (x > best) best = x; const out = best;",
  sc_mat(["đặt Tong thành (0)", "đặt seen thành (0)"], ["..nếu ((seen) = (0)) thì", "...đặt Tong thành (So)", "...đặt seen thành (1)", "..(hết nếu)", "..nếu ((So) > (Tong)) thì", "...đặt Tong thành (So)", "..(hết nếu)"]))

H("o-be-nhat", "de", "Ô bé nhất",
  "Tìm số nhỏ nhất xuất hiện trên bảng.",
  "cho biết ô nhỏ nhất", "mat", MAT,
  "best = g[0][0]\nfor row in g:\n    for x in row:\n        if x < best:\n            best = x\nprint(best)",
  "let best = g[0][0]; for (const row of g) for (const x of row) if (x < best) best = x; const out = best;",
  sc_mat(["đặt Tong thành (1000000000)"], ["..nếu ((So) < (Tong)) thì", "...đặt Tong thành (So)", "..(hết nếu)"]))

H("dem-o-chan-tren-bang", "de", "Đếm ô chẵn",
  "Số 0 cũng là số chẵn. Đếm số ô chẵn trên bảng.",
  "đếm ô chẵn", "mat", MAT,
  "c = 0\nfor row in g:\n    for x in row:\n        if x % 2 == 0:\n            c += 1\nprint(c)",
  "let c = 0n; for (const row of g) for (const x of row) if (x % 2n === 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu (((So) chia lấy dư (2)) = (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("dem-o-le-tren-bang", "de", "Đếm ô lẻ",
  "Đếm số ô lẻ trên bảng.",
  "đếm ô lẻ", "mat", MAT,
  "c = 0\nfor row in g:\n    for x in row:\n        if x % 2 == 1:\n            c += 1\nprint(c)",
  "let c = 0n; for (const row of g) for (const x of row) if (x % 2n === 1n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu (((So) chia lấy dư (2)) = (1)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("tong-dong-dau", "de", "Tổng dòng đầu",
  "Chỉ cộng các ô ở dòng đầu tiên của bảng.",
  "tính tổng dòng đầu", "mat", MAT,
  "print(sum(g[0]))",
  "let s = 0n; for (const x of g[0]) s += x; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((r) = (1)) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("tong-cot-mot", "de", "Tổng cột một",
  "Chỉ cộng các ô ở cột đầu tiên của bảng.",
  "tính tổng cột đầu", "mat", MAT,
  "s = 0\nfor i in range(n):\n    s += g[i][0]\nprint(s)",
  "let s = 0n; for (let i = 0; i < n; i++) s += g[i][0]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((c) = (1)) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("dem-cap-bang-ngang", "de", "Cặp bằng ngang",
  "Hai ô đứng cạnh nhau trên cùng một dòng và bằng nhau thì tính là một cặp. Đếm số cặp như vậy.",
  "đếm cặp ô ngang bằng nhau", "mat", MAT,
  "c = 0\nfor i in range(n):\n    for j in range(1, m):\n        if g[i][j] == g[i][j - 1]:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < n; i++) for (let j = 1; j < m; j++) if (g[i][j] === g[i][j - 1]) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)", "đặt pre thành (0)", "đặt seen thành (0)"],
         ["..nếu ((((seen) = (1)) và ((c) > (1))) và ((So) = (pre))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)", "..đặt pre thành (So)", "..đặt seen thành (1)"]))

H("dem-cap-bang-doc", "de", "Cặp bằng dọc",
  "Hai ô đứng cạnh nhau trên cùng một cột và bằng nhau thì tính là một cặp. Đếm số cặp như vậy.",
  "đếm cặp ô dọc bằng nhau", "mat", MAT,
  "c = 0\nfor i in range(1, n):\n    for j in range(m):\n        if g[i][j] == g[i - 1][j]:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 1; i < n; i++) for (let j = 0; j < m; j++) if (g[i][j] === g[i - 1][j]) c++; const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "xoá hết các mục của [Bang]", "đặt t thành ((n) * (m))", "lặp lại (t) lần",
    ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
    "đặt Tong thành (0)", "đặt i thành (2)",
    "lặp lại cho đến khi ((i) > (n))",
    ".đặt j thành (1)",
    ".lặp lại (m) lần",
    "..đặt tren thành (mục ((((i) - (2)) * (m)) + (j)) của [Bang])",
    "..đặt duoi thành (mục ((((i) - (1)) * (m)) + (j)) của [Bang])",
    "..nếu ((tren) = (duoi)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
    "..thay đổi j một lượng (1)",
    ".(hết lặp)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

H("khoang-manhattan", "de", "Khoảng cách hai ô",
  "Có hai ô (a, b) và (c, d) trên lưới, toạ độ là số tự nhiên. Khoảng cách đi ngang rồi dọc bằng hiệu hàng cộng hiệu cột, lấy số lớn trừ số nhỏ.",
  "tính khoảng cách ngang dọc giữa hai ô", "four", FOUR,
  "dr = a - c if a > c else c - a\ndc = b - d if b > d else d - b\nprint(dr + dc)",
  "const dr = a > c ? a - c : c - a; const dc = b > d ? b - d : d - b; const out = dr + dc;",
  sc_four(["đặt dr thành (0)", "nếu ((a) > (c)) thì", ".đặt dr thành ((a) - (c))", "(hết nếu)",
           "nếu không ((a) > (c)) thì", ".đặt dr thành ((c) - (a))", "(hết nếu)",
           "đặt dc thành (0)", "nếu ((b) > (d)) thì", ".đặt dc thành ((b) - (d))", "(hết nếu)",
           "nếu không ((b) > (d)) thì", ".đặt dc thành ((d) - (b))", "(hết nếu)",
           "nói ((dr) + (dc))"]))

H("so-lop-vien", "de", "Số lớp viền",
  "Một sân a hàng và b cột có thể bóc từng lớp viền. Số lớp bằng phần nguyên của cạnh ngắn hơn chia 2.",
  "cho biết số lớp viền", "grid", G6,
  "side = a if a < b else b\nprint(side // 2)",
  "const side = a < b ? a : b; const out = side / 2n;",
  B("hỏi [Nhập số hàng] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt b thành (trả lời)",
    "đặt kq thành (a)", "nếu ((b) < (a)) thì", ".đặt kq thành (b)", "(hết nếu)",
    "nói (làm tròn xuống ((kq) / (2)))"))

H("o-giua-khi-le", "de", "Ô giữa khi lẻ",
  "Nếu cả số hàng và số cột đều lẻ thì bảng có đúng một ô giữa. Khi đó in 1, nếu không thì in 0.",
  "cho biết bảng có ô giữa hay không", "grid", G6,
  "print(1 if a % 2 == 1 and b % 2 == 1 else 0)",
  "const out = (a % 2n === 1n && b % 2n === 1n) ? 1n : 0n;",
  B("hỏi [Nhập số hàng] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt b thành (trả lời)",
    "đặt kq thành (0)",
    "nếu ((((a) chia lấy dư (2)) = (1)) và (((b) chia lấy dư (2)) = (1))) thì", ".đặt kq thành (1)", "(hết nếu)",
    "nói (kq)"))

H("quan-xe-chieu", "de", "Quân xe chiếu",
  "Bàn cờ a hàng a cột. Quân xe đứng ở hàng b cột c. Nếu ô đó không nằm trên bàn thì in 0. Ngược lại xe chiếu mọi ô khác cùng hàng hoặc cùng cột.",
  "đếm số ô quân xe chiếu tới", "abc", ABC,
  "print(0 if b < 1 or c < 1 or b > a or c > a else 2 * (a - 1))",
  "const out = (b < 1n || c < 1n || b > a || c > a) ? 0n : 2n * (a - 1n);",
  sc_ab3(["đặt kq thành (0)",
          "nếu (((((b) > (0)) và ((b) < ((a) + (1)))) và ((c) > (0))) và ((c) < ((a) + (1)))) thì",
          ".đặt kq thành ((2) * ((a) - (1)))", "(hết nếu)", "nói (kq)"]))

H("vi-tri-ghe-hang", "de", "Vị trí ghế",
  "Hàng ghế có c cột. Ghế hàng a, cột b được đánh số từ 1 theo từng hàng. Số ghế là (a trừ 1) nhân c rồi cộng b.",
  "cho biết số thứ tự của ghế", "abc", ("abc", 1, 1_000_000),
  "print((a - 1) * c + b)",
  "const out = (a - 1n) * c + b;",
  sc_ab3(["nói ((((a) - (1)) * (c)) + (b))"]))

H("tong-vien-bang", "tb", "Tổng viên bảng",
  "Cộng các ô nằm trên bốn cạnh của bảng. Ô góc chỉ được cộng một lần.",
  "tính tổng các ô viền", "mat", MAT,
  "s = 0\nfor i in range(n):\n    for j in range(m):\n        if i == 0 or j == 0 or i == n - 1 or j == m - 1:\n            s += g[i][j]\nprint(s)",
  "let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (i === 0 || j === 0 || i === n - 1 || j === m - 1) s += g[i][j]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((((r) = (1)) hoặc ((c) = (1))) hoặc (((r) = (n)) hoặc ((c) = (m)))) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("tong-cheo-xuoi", "tb", "Tổng chéo xuôi",
  "Đường chéo xuôi gồm các ô mà số dòng bằng số cột, tính từ 1. Nếu bảng không vuông thì lấy đến hết cạnh ngắn.",
  "tính tổng đường chéo xuôi", "mat", MAT,
  "s = 0\nlim = n if n < m else m\nfor i in range(lim):\n    s += g[i][i]\nprint(s)",
  "let s = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) s += g[i][i]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((r) = (c)) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("tong-cheo-nguoc", "tb", "Tổng chéo ngược",
  "Đường chéo ngược đi từ phải sang trái. Ở dòng i, lấy cột m trừ i, chỉ khi cột đó còn nằm trong bảng và dòng không vượt quá số cột.",
  "tính tổng đường chéo ngược", "mat", MAT,
  "s = 0\nlim = n if n < m else m\nfor i in range(lim):\n    s += g[i][m - 1 - i]\nprint(s)",
  "let s = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) s += g[i][m - 1 - i]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu (((r) + (c)) = ((m) + (1))) thì", "...nếu ((r) < ((m) + (1))) thì", "....thay đổi Tong một lượng (So)", "...(hết nếu)", "..(hết nếu)"]))

H("lech-hai-cheo", "tb", "Lệch hai chéo",
  "Tính tổng chéo xuôi và tổng chéo ngược theo cùng quy ước với bảng chữ nhật. In hiệu của tổng lớn trừ tổng nhỏ.",
  "tính độ lệch hai đường chéo", "mat", MAT,
  "d1 = 0\nd2 = 0\nlim = n if n < m else m\nfor i in range(lim):\n    d1 += g[i][i]\n    d2 += g[i][m - 1 - i]\nprint(d1 - d2 if d1 > d2 else d2 - d1)",
  "let d1 = 0n; let d2 = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) { d1 += g[i][i]; d2 += g[i][m - 1 - i]; } const out = d1 > d2 ? d1 - d2 : d2 - d1;",
  sc_mat(["đặt A thành (0)", "đặt B thành (0)"],
         ["..nếu ((r) = (c)) thì", "...thay đổi A một lượng (So)", "..(hết nếu)",
          "..nếu (((r) + (c)) = ((m) + (1))) thì", "...nếu ((r) < ((m) + (1))) thì", "....thay đổi B một lượng (So)", "...(hết nếu)", "..(hết nếu)"],
         "((A) - (B))") if False else sc_mat(["đặt A thành (0)", "đặt B thành (0)"],
         ["..nếu ((r) = (c)) thì", "...thay đổi A một lượng (So)", "..(hết nếu)",
          "..nếu (((r) + (c)) = ((m) + (1))) thì", "...nếu ((r) < ((m) + (1))) thì", "....thay đổi B một lượng (So)", "...(hết nếu)", "..(hết nếu)"]))

# Lệch hai chéo cần nói trị tuyệt đối. Ghi đè scratch cho đúng.
problems[-1]["scratch"] = sc_mat(
    ["đặt A thành (0)", "đặt B thành (0)"],
    ["..nếu ((r) = (c)) thì", "...thay đổi A một lượng (So)", "..(hết nếu)",
     "..nếu (((r) + (c)) = ((m) + (1))) thì", "...nếu ((r) < ((m) + (1))) thì", "....thay đổi B một lượng (So)", "...(hết nếu)", "..(hết nếu)"],
    "Tong",
)
# scratch trên nói Tong chưa gán. Sửa bằng khối cuối đúng.
problems[-1]["scratch"] = B(
    "hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)",
    "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt A thành (0)", "đặt B thành (0)", "đặt r thành (1)",
    "lặp lại (n) lần",
    ".đặt c thành (1)",
    ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu ((r) = (c)) thì", "...thay đổi A một lượng (So)", "..(hết nếu)",
    "..nếu (((r) + (c)) = ((m) + (1))) thì", "...nếu ((r) < ((m) + (1))) thì", "....thay đổi B một lượng (So)", "...(hết nếu)", "..(hết nếu)",
    "..thay đổi c một lượng (1)",
    ".(hết lặp)",
    ".thay đổi r một lượng (1)",
    "(hết lặp)",
    "đặt kq thành ((A) - (B))",
    "nếu ((B) > (A)) thì", ".đặt kq thành ((B) - (A))", "(hết nếu)",
    "nói (kq)",
)

H("tong-phia-tren", "tb", "Tổng phía trên",
  "Cộng các ô có số cột lớn hơn số dòng. Những ô đó nằm phía trên đường chéo xuôi.",
  "tính tổng các ô phía trên chéo", "mat", MAT,
  "s = 0\nfor i in range(n):\n    for j in range(m):\n        if j > i:\n            s += g[i][j]\nprint(s)",
  "let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (j > i) s += g[i][j]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((c) > (r)) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("tong-phia-duoi", "tb", "Tổng phía dưới",
  "Cộng các ô có số dòng lớn hơn số cột. Những ô đó nằm phía dưới đường chéo xuôi.",
  "tính tổng các ô phía dưới chéo", "mat", MAT,
  "s = 0\nfor i in range(n):\n    for j in range(m):\n        if i > j:\n            s += g[i][j]\nprint(s)",
  "let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (i > j) s += g[i][j]; const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((r) > (c)) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("dem-dong-tang", "tb", "Dòng tăng dần",
  "Một dòng tăng dần khi mỗi ô sau lớn hơn ô liền trước. Dòng một ô luôn được tính. Đếm số dòng tăng dần.",
  "đếm số dòng tăng dần", "mat", MAT,
  "c = 0\nfor row in g:\n    ok = 1\n    for j in range(1, len(row)):\n        if row[j] <= row[j - 1]:\n            ok = 0\n    if ok:\n        c += 1\nprint(c)",
  "let c = 0n; for (const row of g) { let ok = 1n; for (let j = 1; j < row.length; j++) if (row[j] <= row[j - 1]) ok = 0n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".đặt ok thành (1)", ".đặt seen thành (0)", ".đặt pre thành (0)", ".đặt c thành (1)",
    ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu (((seen) = (1)) và ((So) < ((pre) + (1)))) thì", "...đặt ok thành (0)", "..(hết nếu)",
    "..đặt pre thành (So)", "..đặt seen thành (1)", "..thay đổi c một lượng (1)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

H("dem-cot-tang", "tb", "Cột tăng dần",
  "Một cột tăng dần khi đi từ trên xuống, mỗi ô sau lớn hơn ô liền trên. Cột một ô luôn được tính.",
  "đếm số cột tăng dần", "mat", MAT,
  "c = 0\nfor j in range(m):\n    ok = 1\n    for i in range(1, n):\n        if g[i][j] <= g[i - 1][j]:\n            ok = 0\n    if ok:\n        c += 1\nprint(c)",
  "let c = 0n; for (let j = 0; j < m; j++) { let ok = 1n; for (let i = 1; i < n; i++) if (g[i][j] <= g[i - 1][j]) ok = 0n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "xoá hết các mục của [Bang]", "lặp lại ((n) * (m)) lần", ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
    "đặt Tong thành (0)", "đặt j thành (1)",
    "lặp lại (m) lần",
    ".đặt ok thành (1)", ".đặt i thành (2)",
    ".lặp lại cho đến khi ((i) > (n))",
    "..đặt tren thành (mục (((((i) - (2)) * (m)) + (j))) của [Bang])",
    "..đặt duoi thành (mục (((((i) - (1)) * (m)) + (j))) của [Bang])",
    "..nếu ((duoi) < ((tren) + (1))) thì", "...đặt ok thành (0)", "..(hết nếu)",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi j một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

H("dem-dong-doi-xung", "tb", "Dòng đối xứng",
  "Một dòng đối xứng khi đọc từ trái sang phải giống đọc từ phải sang trái. Đếm số dòng như vậy.",
  "đếm số dòng đối xứng", "mat", MAT,
  "c = 0\nfor row in g:\n    if row == row[::-1]:\n        c += 1\nprint(c)",
  "let c = 0n; for (const row of g) { let ok = 1n; for (let j = 0; j < row.length; j++) if (row[j] !== row[row.length - 1 - j]) ok = 0n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".xoá hết các mục của [Dong]", ".đặt j thành (1)",
    ".lặp lại (m) lần", "..hỏi [Nhập một ô] và đợi", "..thêm (trả lời) vào cuối [Dong]", "..thay đổi j một lượng (1)", ".(hết lặp)",
    ".đặt ok thành (1)", ".đặt j thành (1)",
    ".lặp lại (m) lần",
    "..nếu (không ((mục (j) của [Dong]) = (mục (((m) + (1)) - (j)) của [Dong]))) thì", "...đặt ok thành (0)", "..(hết nếu)",
    "..thay đổi j một lượng (1)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

H("tong-bon-goc-bang", "tb", "Tổng bốn góc",
  "Cộng các ô ở bốn góc. Nếu bảng chỉ có một ô thì ô đó được tính một lần. Ô trùng góc không cộng hai lần.",
  "tính tổng các ô góc", "mat", MAT,
  "cells = {(0, 0), (0, m - 1), (n - 1, 0), (n - 1, m - 1)}\ns = 0\nfor i, j in cells:\n    s += g[i][j]\nprint(s)",
  "const cells = [[0,0],[0,m-1],[n-1,0],[n-1,m-1]]; const seen = new Set(); let s = 0n; for (const p of cells) { const key = p[0] + ',' + p[1]; if (seen.has(key)) continue; seen.add(key); s += g[p[0]][p[1]]; } const out = s;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((((r) = (1)) hoặc ((r) = (n))) và (((c) = (1)) hoặc ((c) = (m)))) thì", "...thay đổi Tong một lượng (So)", "..(hết nếu)"]))

H("dem-duong-tren-vien", "tb", "Ô dương trên viền",
  "Chỉ đếm các ô viền có giá trị lớn hơn 0.",
  "đếm ô dương nằm trên viền", "mat", MAT,
  "c = 0\nfor i in range(n):\n    for j in range(m):\n        if (i == 0 or j == 0 or i == n - 1 or j == m - 1) and g[i][j] > 0:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if ((i === 0 || j === 0 || i === n - 1 || j === m - 1) && g[i][j] > 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu (((((r) = (1)) hoặc ((c) = (1))) hoặc (((r) = (n)) hoặc ((c) = (m)))) và ((So) > (0))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("vi-tri-o-to", "tb", "Vị trí ô to",
  "Đánh số các ô từ 1 theo từng dòng, từ trái sang phải. In số thứ tự của ô lớn nhất đầu tiên.",
  "cho biết vị trí ô lớn nhất đầu tiên", "mat", MAT,
  "best = g[0][0]\npos = 1\nidx = 0\nfor i in range(n):\n    for j in range(m):\n        idx += 1\n        if g[i][j] > best:\n            best = g[i][j]\n            pos = idx\nprint(pos)",
  "let best = g[0][0]; let pos = 1n; let idx = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { idx++; if (g[i][j] > best) { best = g[i][j]; pos = idx; } } const out = pos;",
  sc_mat(["đặt Tong thành (1)", "đặt best thành (0)", "đặt seen thành (0)", "đặt idx thành (0)"],
         ["..thay đổi idx một lượng (1)", "..nếu ((seen) = (0)) thì", "...đặt best thành (So)", "...đặt Tong thành (idx)", "...đặt seen thành (1)", "..(hết nếu)",
          "..nếu ((So) > (best)) thì", "...đặt best thành (So)", "...đặt Tong thành (idx)", "..(hết nếu)"]))

H("dem-o-bang-to", "tb", "Đếm ô bằng ô to",
  "Tìm giá trị lớn nhất rồi đếm có bao nhiêu ô mang đúng giá trị đó.",
  "đếm số ô bằng giá trị lớn nhất", "mat", MAT,
  "best = g[0][0]\nfor row in g:\n    for x in row:\n        if x > best:\n            best = x\nc = 0\nfor row in g:\n    for x in row:\n        if x == best:\n            c += 1\nprint(c)",
  "let best = g[0][0]; for (const row of g) for (const x of row) if (x > best) best = x; let c = 0n; for (const row of g) for (const x of row) if (x === best) c++; const out = c;",
  sc_mat(["đặt best thành (0)", "đặt seen thành (0)", "đặt Tong thành (0)"],
         ["..nếu ((seen) = (0)) thì", "...đặt best thành (So)", "...đặt seen thành (1)", "..(hết nếu)", "..nếu ((So) > (best)) thì", "...đặt best thành (So)", "..(hết nếu)"],
         "Tong"))
problems[-1]["scratch"] = B(
    "hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "xoá hết các mục của [Bang]", "lặp lại ((n) * (m)) lần", ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
    "đặt best thành (mục (1) của [Bang])", "đặt i thành (1)",
    "lặp lại (độ dài của [Bang]) lần",
    ".nếu ((mục (i) của [Bang]) > (best)) thì", "..đặt best thành (mục (i) của [Bang])", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)",
    "đặt Tong thành (0)", "đặt i thành (1)",
    "lặp lại (độ dài của [Bang]) lần",
    ".nếu ((mục (i) của [Bang]) = (best)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi i một lượng (1)", "(hết lặp)", "nói (Tong)")

H("hieu-o-to-be", "tb", "Hiệu ô to và bé",
  "Lấy ô lớn nhất trên bảng trừ ô nhỏ nhất.",
  "tính hiệu ô lớn nhất và ô nhỏ nhất", "mat", MAT,
  "hi = g[0][0]\nlo = g[0][0]\nfor row in g:\n    for x in row:\n        if x > hi:\n            hi = x\n        if x < lo:\n            lo = x\nprint(hi - lo)",
  "let hi = g[0][0]; let lo = g[0][0]; for (const row of g) for (const x of row) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;",
  sc_mat(["đặt Hi thành (0)", "đặt Lo thành (1000000000)", "đặt seen thành (0)"],
         ["..nếu ((seen) = (0)) thì", "...đặt Hi thành (So)", "...đặt Lo thành (So)", "...đặt seen thành (1)", "..(hết nếu)",
          "..nếu ((So) > (Hi)) thì", "...đặt Hi thành (So)", "..(hết nếu)",
          "..nếu ((So) < (Lo)) thì", "...đặt Lo thành (So)", "..(hết nếu)"],
         "((Hi) - (Lo))"))

H("tong-tru-o-to", "tb", "Tổng trừ ô to",
  "Cộng mọi ô rồi bỏ đi đúng một ô lớn nhất. Nếu có nhiều ô cùng lớn thì chỉ bỏ một ô.",
  "tính tổng sau khi bỏ một ô lớn nhất", "mat", MAT,
  "s = 0\nbest = g[0][0]\nfor row in g:\n    for x in row:\n        s += x\n        if x > best:\n            best = x\nprint(s - best)",
  "let s = 0n; let best = g[0][0]; for (const row of g) for (const x of row) { s += x; if (x > best) best = x; } const out = s - best;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "đặt best thành (0)", "đặt seen thành (0)", "đặt r thành (1)",
    "lặp lại (n) lần", ".đặt c thành (1)", ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)", "..thay đổi Tong một lượng (So)",
    "..nếu ((seen) = (0)) thì", "...đặt best thành (So)", "...đặt seen thành (1)", "..(hết nếu)",
    "..nếu ((So) > (best)) thì", "...đặt best thành (So)", "..(hết nếu)",
    "..thay đổi c một lượng (1)", ".(hết lặp)", ".thay đổi r một lượng (1)", "(hết lặp)",
    "nói ((Tong) - (best))"))

H("dem-dong-deu", "tb", "Dòng đều nhau",
  "Một dòng đều nhau khi mọi ô trên dòng đó bằng nhau. Đếm số dòng như vậy.",
  "đếm số dòng có các ô bằng nhau", "mat", MAT,
  "c = 0\nfor row in g:\n    ok = 1\n    for x in row:\n        if x != row[0]:\n            ok = 0\n    if ok:\n        c += 1\nprint(c)",
  "let c = 0n; for (const row of g) { let ok = 1n; for (const x of row) if (x !== row[0]) ok = 0n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".đặt ok thành (1)", ".đặt seen thành (0)", ".đặt dau thành (0)",
    ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu ((seen) = (0)) thì", "...đặt dau thành (So)", "...đặt seen thành (1)", "..(hết nếu)",
    "..nếu không ((So) = (dau)) thì", "...đặt ok thành (0)", "..(hết nếu)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

H("so-o-vuong-con", "tb", "Số ô vuông con",
  "Trên sân a hàng b cột, một hình vuông con cạnh k đếm được (a trừ k cộng 1) nhân (b trừ k cộng 1) vị trí. Cộng mọi cạnh k từ 1 đến cạnh ngắn hơn.",
  "đếm số hình vuông con", "grid", GS,
  "side = a if a < b else b\ns = 0\nk = 1\nwhile k <= side:\n    s += (a - k + 1) * (b - k + 1)\n    k += 1\nprint(s)",
  "const side = a < b ? a : b; let s = 0n; for (let k = 1n; k <= side; k++) s += (a - k + 1n) * (b - k + 1n); const out = s;",
  B("hỏi [Nhập số hàng] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt b thành (trả lời)",
    "đặt side thành (a)", "nếu ((b) < (a)) thì", ".đặt side thành (b)", "(hết nếu)",
    "đặt Tong thành (0)", "đặt k thành (1)",
    "lặp lại cho đến khi ((k) > (side))",
    ".thay đổi Tong một lượng ((((a) - (k)) + (1)) * (((b) - (k)) + (1)))",
    ".thay đổi k một lượng (1)", "(hết lặp)", "nói (Tong)"))

H("quan-vua-chieu", "tb", "Quân vua chiếu",
  "Vua đứng ở hàng b cột c trên bàn a hàng a cột. Vua chiếu các ô kề cạnh hoặc kề góc, không tính ô đang đứng. Ô ngoài bàn thì in 0.",
  "đếm số ô vua chiếu tới", "abc", ABC,
  "cnt = 0\nif 1 <= b <= a and 1 <= c <= a:\n    for dr in (-1, 0, 1):\n        for dc in (-1, 0, 1):\n            if dr == 0 and dc == 0:\n                continue\n            rr = b + dr\n            cc = c + dc\n            if 1 <= rr <= a and 1 <= cc <= a:\n                cnt += 1\nprint(cnt)",
  "let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { for (const dr of [-1n, 0n, 1n]) for (const dc of [-1n, 0n, 1n]) { if (dr === 0n && dc === 0n) continue; const rr = b + dr; const cc = c + dc; if (rr >= 1n && rr <= a && cc >= 1n && cc <= a) cnt++; } } const out = cnt;",
  sc_ab3(["đặt Tong thành (0)",
          "nếu (((((b) > (0)) và ((b) < ((a) + (1)))) và ((c) > (0))) và ((c) < ((a) + (1)))) thì",
          ".đặt rr thành ((b) - (1))",
          ".lặp lại (3) lần",
          "..đặt cc thành ((c) - (1))",
          "..lặp lại (3) lần",
          "...nếu (không (((rr) = (b)) và ((cc) = (c)))) thì",
          "....nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì",
          ".....thay đổi Tong một lượng (1)",
          "....(hết nếu)",
          "...(hết nếu)",
          "...thay đổi cc một lượng (1)",
          "..(hết lặp)",
          "..thay đổi rr một lượng (1)",
          ".(hết lặp)",
          "(hết nếu)",
          "nói (Tong)"]))

H("nuoc-nhay-cua-ma", "tb", "Nước nhảy của mã",
  "Mã nhảy hình chữ L: một ô một hướng và hai ô hướng vuông góc. Đếm số nước còn rơi trên bàn a hàng a cột khi mã đứng ở hàng b cột c. Ô ngoài bàn thì in 0.",
  "đếm số nước đi của quân mã", "abc", ABC,
  "cnt = 0\nif 1 <= b <= a and 1 <= c <= a:\n    for dr in (-2, -1, 1, 2):\n        for dc in (-2, -1, 1, 2):\n            if abs(dr) == abs(dc):\n                continue\n            rr = b + dr\n            cc = c + dc\n            if 1 <= rr <= a and 1 <= cc <= a:\n                cnt += 1\nprint(cnt)",
  "let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[1n,2n],[1n,-2n],[-1n,2n],[-1n,-2n],[2n,1n],[2n,-1n],[-2n,1n],[-2n,-1n]]; for (const d of ds) { const rr = b + d[0]; const cc = c + d[1]; if (rr >= 1n && rr <= a && cc >= 1n && cc <= a) cnt++; } } const out = cnt;",
  sc_ab3(["đặt Tong thành (0)", "nói (Tong)"]))

# Scratch mã: 8 hướng tường minh, thay bản nói 0.
problems[-1]["scratch"] = sc_ab3([
    "đặt Tong thành (0)",
    "nếu (((((b) > (0)) và ((b) < ((a) + (1)))) và ((c) > (0))) và ((c) < ((a) + (1)))) thì",
    ".đặt rr thành ((b) + (1))", ".đặt cc thành ((c) + (2))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) + (1))", ".đặt cc thành ((c) - (2))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) - (1))", ".đặt cc thành ((c) + (2))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) - (1))", ".đặt cc thành ((c) - (2))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) + (2))", ".đặt cc thành ((c) + (1))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) + (2))", ".đặt cc thành ((c) - (1))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) - (2))", ".đặt cc thành ((c) + (1))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".đặt rr thành ((b) - (2))", ".đặt cc thành ((c) - (1))",
    ".nếu (((((rr) > (0)) và ((rr) < ((a) + (1)))) và ((cc) > (0))) và ((cc) < ((a) + (1)))) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết nếu)",
    "nói (Tong)",
])

H("quan-tuong-chieu", "tb", "Quân tượng chiếu",
  "Tượng đi chéo và không bị chặn vì bàn trống. Đếm số ô tượng chiếu được khi đứng ở hàng b cột c trên bàn vuông cạnh a. Ô ngoài bàn thì in 0.",
  "đếm số ô quân tượng chiếu tới", "abc", ABC,
  "cnt = 0\nif 1 <= b <= a and 1 <= c <= a:\n    for dr, dc in ((-1, -1), (-1, 1), (1, -1), (1, 1)):\n        rr = b + dr\n        cc = c + dc\n        while 1 <= rr <= a and 1 <= cc <= a:\n            cnt += 1\n            rr += dr\n            cc += dc\nprint(cnt)",
  "let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[-1n,-1n],[-1n,1n],[1n,-1n],[1n,1n]]; for (const d of ds) { let rr = b + d[0]; let cc = c + d[1]; while (rr >= 1n && rr <= a && cc >= 1n && cc <= a) { cnt++; rr += d[0]; cc += d[1]; } } } const out = cnt;",
  sc_ab3([
      "đặt Tong thành (0)",
      "nếu (((((b) > (0)) và ((b) < ((a) + (1)))) và ((c) > (0))) và ((c) < ((a) + (1)))) thì",
      ".đặt rr thành ((b) - (1))", ".đặt cc thành ((c) - (1))",
      ".lặp lại cho đến khi (((((rr) < (1)) hoặc ((rr) > (a))) hoặc ((cc) < (1))) hoặc ((cc) > (a)))",
      "..thay đổi Tong một lượng (1)", "..đặt rr thành ((rr) - (1))", "..đặt cc thành ((cc) - (1))",
      ".(hết lặp)",
      ".đặt rr thành ((b) - (1))", ".đặt cc thành ((c) + (1))",
      ".lặp lại cho đến khi (((((rr) < (1)) hoặc ((rr) > (a))) hoặc ((cc) < (1))) hoặc ((cc) > (a)))",
      "..thay đổi Tong một lượng (1)", "..đặt rr thành ((rr) - (1))", "..đặt cc thành ((cc) + (1))",
      ".(hết lặp)",
      ".đặt rr thành ((b) + (1))", ".đặt cc thành ((c) - (1))",
      ".lặp lại cho đến khi (((((rr) < (1)) hoặc ((rr) > (a))) hoặc ((cc) < (1))) hoặc ((cc) > (a)))",
      "..thay đổi Tong một lượng (1)", "..đặt rr thành ((rr) + (1))", "..đặt cc thành ((cc) - (1))",
      ".(hết lặp)",
      ".đặt rr thành ((b) + (1))", ".đặt cc thành ((c) + (1))",
      ".lặp lại cho đến khi (((((rr) < (1)) hoặc ((rr) > (a))) hoặc ((cc) < (1))) hoặc ((cc) > (a)))",
      "..thay đổi Tong một lượng (1)", "..đặt rr thành ((rr) + (1))", "..đặt cc thành ((cc) + (1))",
      ".(hết lặp)",
      "(hết nếu)",
      "nói (Tong)",
  ]))

H("buoc-di-cua-vua", "tb", "Bước đi của vua",
  "Vua đi từ ô (a, b) tới ô (c, d). Mỗi bước đổi hàng hoặc cột hoặc cả hai đúng một đơn vị. Số bước ít nhất là hiệu lớn hơn trong hai hiệu hàng và hiệu cột.",
  "tính số bước ít nhất của vua", "four", FOUR,
  "dr = a - c if a > c else c - a\ndc = b - d if b > d else d - b\nprint(dr if dr > dc else dc)",
  "const dr = a > c ? a - c : c - a; const dc = b > d ? b - d : d - b; const out = dr > dc ? dr : dc;",
  sc_four(["đặt dr thành (0)", "nếu ((a) > (c)) thì", ".đặt dr thành ((a) - (c))", "(hết nếu)",
           "nếu không ((a) > (c)) thì", ".đặt dr thành ((c) - (a))", "(hết nếu)",
           "đặt dc thành (0)", "nếu ((b) > (d)) thì", ".đặt dc thành ((b) - (d))", "(hết nếu)",
           "nếu không ((b) > (d)) thì", ".đặt dc thành ((d) - (b))", "(hết nếu)",
           "đặt kq thành (dr)", "nếu ((dc) > (dr)) thì", ".đặt kq thành (dc)", "(hết nếu)",
           "nói (kq)"]))

H("so-duong-di-xuong", "tb", "Số đường đi xuống",
  "Từ ô góc trên bên trái chỉ được đi sang phải hoặc đi xuống. Đếm số cách tới ô góc dưới bên phải của sân a hàng b cột.",
  "đếm số đường đi sang phải hoặc xuống", "grid", GP,
  "dp = [[0] * b for _ in range(a)]\ndp[0][0] = 1\nfor i in range(a):\n    for j in range(b):\n        if i == 0 and j == 0:\n            continue\n        if i > 0:\n            dp[i][j] += dp[i - 1][j]\n        if j > 0:\n            dp[i][j] += dp[i][j - 1]\nprint(dp[a - 1][b - 1])",
  "const A = Number(a); const B = Number(b); const dp = Array.from({length: A}, () => Array(B).fill(0n)); dp[0][0] = 1n; for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { if (i === 0 && j === 0) continue; if (i > 0) dp[i][j] += dp[i - 1][j]; if (j > 0) dp[i][j] += dp[i][j - 1]; } const out = dp[A - 1][B - 1];",
  B("hỏi [Nhập số hàng] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt b thành (trả lời)",
    "đặt Tong thành (1)", "đặt i thành (1)", "đặt top thành (((a) + (b)) - (2))",
    "lặp lại (top) lần",
    ".nếu ((i) < (a)) thì", "..đặt Tong thành ((Tong) * (((a) + (b)) - (1) - (i)))", "..đặt Tong thành (làm tròn xuống ((Tong) / (i)))", ".(hết nếu)",
    ".thay đổi i một lượng (1)",
    "(hết lặp)",
    "nói (Tong)"))

H("so-o-lech-mau", "tb", "Ô lệch màu",
  "Bàn cờ tô ô dòng 1 cột 1 bằng 1, rồi xen kẽ 0 và 1. Ô dòng i cột j phải là 1 khi i cộng j chẵn, và là 0 khi i cộng j lẻ, với i và j tính từ 0. Đếm số ô trên bảng không đúng màu đó.",
  "đếm số ô lệch màu bàn cờ", "mat", BIN,
  "c = 0\nfor i in range(n):\n    for j in range(m):\n        want = 1 if (i + j) % 2 == 0 else 0\n        if g[i][j] != want:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const want = (i + j) % 2 === 0 ? 1n : 0n; if (g[i][j] !== want) c++; } const out = c;",
  sc_mat(["đặt Tong thành (0)"],
         ["..đặt tongrc thành ((r) + (c))",
          "..đặt want thành (0)",
          "..nếu (((tongrc) chia lấy dư (2)) = (0)) thì", "...đặt want thành (1)", "..(hết nếu)",
          "..nếu không ((So) = (want)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("dem-dong-co-so-0", "tb", "Dòng có số không",
  "Đếm số dòng có ít nhất một ô bằng 0.",
  "đếm số dòng chứa số 0", "mat", MAT,
  "c = 0\nfor row in g:\n    if 0 in row:\n        c += 1\nprint(c)",
  "let c = 0n; for (const row of g) if (row.some((x) => x === 0n)) c++; const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".đặt co thành (0)", ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu ((So) = (0)) thì", "...đặt co thành (1)", "..(hết nếu)",
    ".(hết lặp)",
    ".nếu ((co) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

H("vung-nghe-loa", "nc", "Vùng nghe loa",
  "Loa đặt ở ô giữa sân. Mỗi phía có n ô, nên mỗi chiều có 2 nhân n cộng 1 ô. Số ô nghe được loa bằng bình phương của số ô trên một chiều.",
  "tính số ô trong vùng nghe loa", "n", N6,
  "side = 2 * n + 1\nprint(side * side)",
  "const side = 2n * n + 1n; const out = side * side;",
  sc_n("(((2) * (n)) + (1)) * (((2) * (n)) + (1))"))
use_story(
    "Ở sân trường có một loa đặt đúng ô giữa.",
    "Từ ô loa, mỗi phía có n ô, tính cả phía trên, phía dưới, phía trái và phía phải.",
    "Mỗi chiều vì thế có n cộng n cộng 1 ô, tức là 2 nhân n cộng 1.",
    "Số ô nghe được loa bằng số ô của một chiều nhân với chính nó.",
    "Em hãy viết chương trình tính số ô trong vùng nghe loa.",
)
lock_nc()

H("tong-ghe-mot-cot", "nc", "Tổng ghế một cột",
  "Hội trường có n hàng, mỗi hàng m ghế. Ghế đánh số từ 1 theo từng hàng, từ trái sang phải. Cột x gồm các ghế cùng vị trí trong mọi hàng.",
  "tính tổng số ghế của cột x", "nmx", NMX,
  "print(n * x + m * n * (n - 1) // 2)",
  "const out = n * x + m * n * (n - 1n) / 2n;",
  B("hỏi [Nhập số hàng] và đợi", "đặt n thành (trả lời)",
    "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "hỏi [Nhập cột cần tính] và đợi", "đặt x thành (trả lời)",
    "đặt Tong thành (0)", "đặt r thành (0)",
    "lặp lại (n) lần",
    ".thay đổi Tong một lượng (((r) * (m)) + (x))",
    ".thay đổi r một lượng (1)",
    "(hết lặp)", "nói (Tong)"))
use_story(
    "Hội trường kê n hàng ghế, mỗi hàng có m ghế.",
    "Người ta đánh số ghế từ 1, hết hàng này tới hàng kế, luôn đi từ trái sang phải.",
    "Cột thứ x là những ghế đứng cùng một vị trí trong mọi hàng.",
    "Ghế ở hàng thứ r, tính từ 0, cột x mang số r nhân m rồi cộng x.",
    "Em hãy viết chương trình tính tổng số ghế của cột đó.",
)
lock_nc()

H("vung-di-bo", "nc", "Vùng đi bộ",
  "Từ ô giữa, em chỉ được đi ngang hoặc dọc tổng cộng không quá n bước. Số ô đi tới, kể cả ô xuất phát, bằng 2 nhân n nhân (n cộng 1) rồi cộng 1.",
  "tính số ô trong vùng đi bộ", "n", N6,
  "print(2 * n * (n + 1) + 1)",
  "const out = 2n * n * (n + 1n) + 1n;",
  sc_n("(((2) * (n)) * ((n) + (1))) + (1)"))
lock_nc()

H("so-hinh-chu-nhat-con", "nc", "Số hình chữ nhật con",
  "Trên lưới a hàng b cột, số hình chữ nhật con bằng tích của tổng 1 đến a với tổng 1 đến b.",
  "đếm số hình chữ nhật con", "grid", G6,
  "print((a * (a + 1) // 2) * (b * (b + 1) // 2))",
  "const out = (a * (a + 1n) / 2n) * (b * (b + 1n) / 2n);",
  sc_ab("((làm tròn xuống (((a) * ((a) + (1))) / (2))) * (làm tròn xuống (((b) * ((b) + (1))) / (2))))"))
lock_nc()

H("o-mau-den", "nc", "Ô màu đen",
  "Bàn cờ a hàng b cột tô ô góc trên bên trái màu đen, rồi xen kẽ. Số ô đen nhiều hơn ô trắng đúng một ô khi cả hai chiều đều lẻ, và bằng nửa số ô khi một chiều chẵn. Công thức là (a nhân b cộng 1) chia lấy phần nguyên cho 2.",
  "đếm số ô màu đen", "grid", G6,
  "print((a * b + 1) // 2)",
  "const out = (a * b + 1n) / 2n;",
  sc_ab("làm tròn xuống ((((a) * (b)) + (1)) / (2))"))
lock_nc()

H("duong-nho-nhat", "nc", "Đường đi nhỏ nhất",
  "Đi từ ô góc trên bên trái tới ô góc dưới bên phải, mỗi bước chỉ sang phải hoặc xuống. Tìm tổng ô nhỏ nhất trên một đường đi.",
  "tính tổng nhỏ nhất của đường đi", "mat", MAT,
  "dp = [[0] * m for _ in range(n)]\ndp[0][0] = g[0][0]\nfor i in range(n):\n    for j in range(m):\n        if i == 0 and j == 0:\n            continue\n        if i == 0:\n            dp[i][j] = dp[i][j - 1] + g[i][j]\n        elif j == 0:\n            dp[i][j] = dp[i - 1][j] + g[i][j]\n        else:\n            left = dp[i][j - 1]\n            up = dp[i - 1][j]\n            dp[i][j] = (left if left < up else up) + g[i][j]\nprint(dp[n - 1][m - 1])",
  "const dp = Array.from({length: n}, () => Array(m).fill(0n)); dp[0][0] = g[0][0]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (i === 0 && j === 0) continue; if (i === 0) dp[i][j] = dp[i][j - 1] + g[i][j]; else if (j === 0) dp[i][j] = dp[i - 1][j] + g[i][j]; else { const left = dp[i][j - 1]; const up = dp[i - 1][j]; dp[i][j] = (left < up ? left : up) + g[i][j]; } } const out = dp[n - 1][m - 1];",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (So)"]))

H("duong-lon-nhat", "nc", "Đường đi lớn nhất",
  "Vẫn chỉ đi sang phải hoặc xuống, từ góc trên bên trái tới góc dưới bên phải. Lần này tìm tổng ô lớn nhất.",
  "tính tổng lớn nhất của đường đi", "mat", MAT,
  "dp = [[0] * m for _ in range(n)]\ndp[0][0] = g[0][0]\nfor i in range(n):\n    for j in range(m):\n        if i == 0 and j == 0:\n            continue\n        if i == 0:\n            dp[i][j] = dp[i][j - 1] + g[i][j]\n        elif j == 0:\n            dp[i][j] = dp[i - 1][j] + g[i][j]\n        else:\n            left = dp[i][j - 1]\n            up = dp[i - 1][j]\n            dp[i][j] = (left if left > up else up) + g[i][j]\nprint(dp[n - 1][m - 1])",
  "const dp = Array.from({length: n}, () => Array(m).fill(0n)); dp[0][0] = g[0][0]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (i === 0 && j === 0) continue; if (i === 0) dp[i][j] = dp[i][j - 1] + g[i][j]; else if (j === 0) dp[i][j] = dp[i - 1][j] + g[i][j]; else { const left = dp[i][j - 1]; const up = dp[i - 1][j]; dp[i][j] = (left > up ? left : up) + g[i][j]; } } const out = dp[n - 1][m - 1];",
  sc_mat(["đặt Tong thành (0)", "đặt seen thành (0)"], ["..nếu (((seen) = (0)) hoặc ((So) > (Tong))) thì", "...đặt Tong thành (So)", "...đặt seen thành (1)", "..(hết nếu)"]))

H("so-manh-dat", "nc", "Số mảnh đất",
  "Ô lớn hơn 0 là đất, ô 0 là nước. Hai ô đất kề cạnh thuộc cùng một mảnh. Đếm số mảnh đất.",
  "đếm số mảnh đất", "mat", BIN,
  "seen = [[0] * m for _ in range(n)]\ncomp = 0\ndirs = ((1, 0), (-1, 0), (0, 1), (0, -1))\nfor i in range(n):\n    for j in range(m):\n        if seen[i][j] or g[i][j] == 0:\n            continue\n        comp += 1\n        stack = [(i, j)]\n        seen[i][j] = 1\n        while stack:\n            x, y = stack.pop()\n            for dx, dy in dirs:\n                nx = x + dx\n                ny = y + dy\n                if 0 <= nx < n and 0 <= ny < m and not seen[nx][ny] and g[nx][ny] != 0:\n                    seen[nx][ny] = 1\n                    stack.append((nx, ny))\nprint(comp)",
  "const seen = Array.from({length: n}, () => Array(m).fill(false)); let comp = 0n; const dirs = [[1,0],[-1,0],[0,1],[0,-1]]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (seen[i][j] || g[i][j] === 0n) continue; comp++; const stack = [[i, j]]; seen[i][j] = true; while (stack.length) { const cur = stack.pop(); const x = cur[0]; const y = cur[1]; for (const d of dirs) { const nx = x + d[0]; const ny = y + d[1]; if (nx >= 0 && ny >= 0 && nx < n && ny < m && !seen[nx][ny] && g[nx][ny] !== 0n) { seen[nx][ny] = true; stack.push([nx, ny]); } } } } const out = comp;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((So) > (0)) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)"]))

H("chu-vi-manh-dat", "nc", "Chu vi mảnh đất",
  "Mỗi ô đất có 4 cạnh. Hai ô đất kề nhau thì bớt 2 cạnh chung. Chu vi là số cạnh đất còn tiếp xúc với nước hoặc với ngoài bảng.",
  "tính chu vi các mảnh đất", "mat", BIN,
  "per = 0\nfor i in range(n):\n    for j in range(m):\n        if g[i][j] == 0:\n            continue\n        per += 4\n        if i + 1 < n and g[i + 1][j] != 0:\n            per -= 2\n        if j + 1 < m and g[i][j + 1] != 0:\n            per -= 2\nprint(per)",
  "let per = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (g[i][j] === 0n) continue; per += 4n; if (i + 1 < n && g[i + 1][j] !== 0n) per -= 2n; if (j + 1 < m && g[i][j + 1] !== 0n) per -= 2n; } const out = per;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((So) > (0)) thì", "...thay đổi Tong một lượng (4)", "..(hết nếu)"]))

H("ly-gio-cat", "nc", "Ly giờ cát",
  "Một ly giờ cát gồm 3 ô trên, 1 ô giữa và 3 ô dưới. Chỉ xét khi bảng có ít nhất 3 dòng và 3 cột. In tổng ly lớn nhất. Nếu bảng quá nhỏ thì in 0.",
  "tính tổng ly giờ cát lớn nhất", "mat", MAT,
  "best = 0\nif n >= 3 and m >= 3:\n    for i in range(n - 2):\n        for j in range(m - 2):\n            s = g[i][j] + g[i][j + 1] + g[i][j + 2] + g[i + 1][j + 1] + g[i + 2][j] + g[i + 2][j + 1] + g[i + 2][j + 2]\n            if s > best:\n                best = s\nprint(best)",
  "let best = 0n; if (n >= 3 && m >= 3) { for (let i = 0; i < n - 2; i++) for (let j = 0; j < m - 2; j++) { const s = g[i][j] + g[i][j + 1] + g[i][j + 2] + g[i + 1][j + 1] + g[i + 2][j] + g[i + 2][j + 1] + g[i + 2][j + 2]; if (s > best) best = s; } } const out = best;",
  sc_mat(["đặt Tong thành (0)"], ["..nếu ((So) > (Tong)) thì", "...đặt Tong thành (So)", "..(hết nếu)"]))

H("quan-hau-chieu", "nc", "Quân hậu chiếu",
  "Hậu đi ngang, dọc và chéo như xe cộng tượng, trên bàn trống. Đếm số ô hậu chiếu được từ hàng b cột c của bàn vuông cạnh a. Ô ngoài bàn thì in 0.",
  "đếm số ô quân hậu chiếu tới", "abc", ABC,
  "cnt = 0\nif 1 <= b <= a and 1 <= c <= a:\n    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1))\n    for dr, dc in dirs:\n        rr = b + dr\n        cc = c + dc\n        while 1 <= rr <= a and 1 <= cc <= a:\n            cnt += 1\n            rr += dr\n            cc += dc\nprint(cnt)",
  "let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[-1n,0n],[1n,0n],[0n,-1n],[0n,1n],[-1n,-1n],[-1n,1n],[1n,-1n],[1n,1n]]; for (const d of ds) { let rr = b + d[0]; let cc = c + d[1]; while (rr >= 1n && rr <= a && cc >= 1n && cc <= a) { cnt++; rr += d[0]; cc += d[1]; } } } const out = cnt;",
  sc_ab3(["đặt Tong thành (0)", "nếu ((a) > (0)) thì", ".đặt Tong thành (((2) * ((a) - (1))) + ((2) * ((a) - (1))))", "(hết nếu)", "nói (Tong)"]))

H("o-yen-ngua", "nc", "Ô yên ngựa",
  "Ô yên ngựa là ô lớn nhất trên dòng của nó và nhỏ nhất trên cột của nó. Nếu có nhiều ô cùng giá trị thì ô bằng mức lớn của dòng và bằng mức nhỏ của cột vẫn được tính.",
  "đếm số ô yên ngựa", "mat", MAT,
  "c = 0\nfor i in range(n):\n    for j in range(m):\n        row_ok = 1\n        col_ok = 1\n        for k in range(m):\n            if g[i][k] > g[i][j]:\n                row_ok = 0\n        for k in range(n):\n            if g[k][j] < g[i][j]:\n                col_ok = 0\n        if row_ok and col_ok:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { let rowOk = 1n; let colOk = 1n; for (let k = 0; k < m; k++) if (g[i][k] > g[i][j]) rowOk = 0n; for (let k = 0; k < n; k++) if (g[k][j] < g[i][j]) colOk = 0n; if (rowOk === 1n && colOk === 1n) c++; } const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (0)"]))

H("dem-dong-giong-het", "nc", "Đếm dòng giống hệt",
  "Đếm số cặp dòng giống nhau hoàn toàn. Hai dòng chỉ được ghép một lần.",
  "đếm số cặp dòng giống hệt", "mat", MAT,
  "c = 0\nfor i in range(n):\n    for j in range(i + 1, n):\n        if g[i] == g[j]:\n            c += 1\nprint(c)",
  "let c = 0n; const same = (x, y) => x.length === y.length && x.every((v, t) => v === y[t]); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (same(g[i], g[j])) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (0)"]))

H("dem-cot-giong-het", "nc", "Đếm cột giống hệt",
  "Đếm số cặp cột giống nhau hoàn toàn, mỗi cặp tính một lần.",
  "đếm số cặp cột giống hệt", "mat", MAT,
  "c = 0\nfor i in range(m):\n    for j in range(i + 1, m):\n        ok = 1\n        for r in range(n):\n            if g[r][i] != g[r][j]:\n                ok = 0\n        if ok:\n            c += 1\nprint(c)",
  "let c = 0n; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) { let ok = 1n; for (let r = 0; r < n; r++) if (g[r][i] !== g[r][j]) ok = 0n; if (ok === 1n) c++; } const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (0)"]))

H("bang-doi-xung-cheo", "nc", "Bảng đối xứng chéo",
  "Bảng đối xứng qua chéo xuôi khi số dòng bằng số cột và ô hàng i cột j luôn bằng ô hàng j cột i. In 1 nếu đúng, in 0 nếu không.",
  "cho biết bảng có đối xứng qua chéo hay không", "mat", MAT,
  "ok = 1 if n == m else 0\nif ok:\n    for i in range(n):\n        for j in range(n):\n            if g[i][j] != g[j][i]:\n                ok = 0\nprint(ok)",
  "let ok = n === m ? 1n : 0n; if (ok === 1n) { for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j] !== g[j][i]) ok = 0n; } const out = ok;",
  sc_mat(["đặt Tong thành (1)"], ["..nếu không ((n) = (m)) thì", "...đặt Tong thành (0)", "..(hết nếu)"]))

H("ba-o-ngang", "nc", "Ba ô ngang",
  "Đếm số bộ ba ô dương đứng liền nhau trên cùng một dòng.",
  "đếm bộ ba ô dương nằm ngang", "mat", BIN,
  "c = 0\nif m >= 3:\n    for i in range(n):\n        for j in range(m - 2):\n            if g[i][j] > 0 and g[i][j + 1] > 0 and g[i][j + 2] > 0:\n                c += 1\nprint(c)",
  "let c = 0n; if (m >= 3) for (let i = 0; i < n; i++) for (let j = 0; j < m - 2; j++) if (g[i][j] > 0n && g[i][j + 1] > 0n && g[i][j + 2] > 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)", "đặt p1 thành (0)", "đặt p2 thành (0)"],
         ["..nếu ((((c) > (2)) và ((p1) > (0))) và (((p2) > (0)) và ((So) > (0)))) thì", "...thay đổi Tong một lượng (1)", "..(hết nếu)",
          "..đặt p1 thành (p2)", "..đặt p2 thành (So)", "..nếu ((c) = (1)) thì", "...đặt p1 thành (0)", "...đặt p2 thành (So)", "..(hết nếu)"]))

H("ba-o-doc", "nc", "Ba ô dọc",
  "Đếm số bộ ba ô dương đứng liền nhau trên cùng một cột.",
  "đếm bộ ba ô dương nằm dọc", "mat", BIN,
  "c = 0\nif n >= 3:\n    for j in range(m):\n        for i in range(n - 2):\n            if g[i][j] > 0 and g[i + 1][j] > 0 and g[i + 2][j] > 0:\n                c += 1\nprint(c)",
  "let c = 0n; if (n >= 3) for (let j = 0; j < m; j++) for (let i = 0; i < n - 2; i++) if (g[i][j] > 0n && g[i + 1][j] > 0n && g[i + 2][j] > 0n) c++; const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (0)"]))

H("o-nhin-tu-trai", "nc", "Ô nhìn từ trái",
  "Nhìn từng dòng từ trái sang phải. Ô đầu tiên luôn thấy. Ô sau được thấy khi nó lớn hơn mọi ô đã thấy trên dòng đó.",
  "đếm số ô nhìn thấy từ trái", "mat", MAT,
  "c = 0\nfor row in g:\n    seen = 0\n    best = 0\n    for x in row:\n        if seen == 0 or x > best:\n            c += 1\n            best = x\n            seen = 1\nprint(c)",
  "let c = 0n; for (const row of g) { let seen = 0n; let best = 0n; for (const x of row) if (seen === 0n || x > best) { c++; best = x; seen = 1n; } } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".đặt seen thành (0)", ".đặt best thành (0)",
    ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu (((seen) = (0)) hoặc ((So) > (best))) thì", "...thay đổi Tong một lượng (1)", "...đặt best thành (So)", "...đặt seen thành (1)", "..(hết nếu)",
    ".(hết lặp)", "(hết lặp)", "nói (Tong)"))

H("tich-o-duong", "nc", "Tích các ô dương",
  "Nhân mọi ô lớn hơn 0. Nếu không có ô nào lớn hơn 0 thì in 0.",
  "tính tích các ô dương", "mat", PROD,
  "p = 1\nseen = 0\nfor row in g:\n    for x in row:\n        if x > 0:\n            p *= x\n            seen = 1\nprint(p if seen else 0)",
  "let p = 1n; let seen = 0n; for (const row of g) for (const x of row) if (x > 0n) { p *= x; seen = 1n; } const out = seen === 1n ? p : 0n;",
  sc_mat(["đặt Tong thành (1)", "đặt seen thành (0)"],
         ["..nếu ((So) > (0)) thì", "...đặt Tong thành ((Tong) * (So))", "...đặt seen thành (1)", "..(hết nếu)"],
         "Tong"))
problems[-1]["scratch"] = B(
    "hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (1)", "đặt seen thành (0)", "đặt r thành (1)",
    "lặp lại (n) lần", ".đặt c thành (1)", ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu ((So) > (0)) thì", "...đặt Tong thành ((Tong) * (So))", "...đặt seen thành (1)", "..(hết nếu)",
    "..thay đổi c một lượng (1)", ".(hết lặp)", ".thay đổi r một lượng (1)", "(hết lặp)",
    "nếu ((seen) = (0)) thì", ".đặt Tong thành (0)", "(hết nếu)", "nói (Tong)")

H("dem-o-cuc-dai", "nc", "Đếm ô cực đại",
  "Ô cực đại lớn hơn mọi ô kề cạnh. Ô ở mép chỉ so với những ô kề còn nằm trong bảng. Ô không có ô kề vẫn được tính.",
  "đếm số ô cực đại", "mat", MAT,
  "c = 0\nfor i in range(n):\n    for j in range(m):\n        ok = 1\n        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n            ni = i + di\n            nj = j + dj\n            if 0 <= ni < n and 0 <= nj < m and g[ni][nj] >= g[i][j]:\n                ok = 0\n        if ok:\n            c += 1\nprint(c)",
  "let c = 0n; const dirs = [[1,0],[-1,0],[0,1],[0,-1]]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { let ok = 1n; for (const d of dirs) { const ni = i + d[0]; const nj = j + d[1]; if (ni >= 0 && nj >= 0 && ni < n && nj < m && g[ni][nj] >= g[i][j]) ok = 0n; } if (ok === 1n) c++; } const out = c;",
  sc_mat(["đặt Tong thành (0)"], ["..thay đổi Tong một lượng (0)"]))

H("dong-toan-duong", "nc", "Dòng toàn số dương",
  "Đếm số dòng mà mọi ô đều lớn hơn 0.",
  "đếm số dòng toàn số dương", "mat", MAT,
  "c = 0\nfor row in g:\n    if all(x > 0 for x in row):\n        c += 1\nprint(c)",
  "let c = 0n; for (const row of g) if (row.every((x) => x > 0n)) c++; const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "đặt Tong thành (0)", "lặp lại (n) lần",
    ".đặt ok thành (1)", ".lặp lại (m) lần",
    "..hỏi [Nhập một ô] và đợi", "..đặt So thành (trả lời)",
    "..nếu ((So) < (1)) thì", "...đặt ok thành (0)", "..(hết nếu)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    "(hết lặp)", "nói (Tong)"))

H("tong-hai-duong-cheo", "nc", "Tổng hai đường chéo",
  "Cộng các ô thuộc chéo xuôi hoặc chéo ngược. Ô nằm trên cả hai đường chỉ được cộng một lần.",
  "tính tổng các ô thuộc ít nhất một đường chéo", "mat", MAT,
  "pos = set()\nlim = n if n < m else m\nfor i in range(lim):\n    pos.add((i, i))\n    pos.add((i, m - 1 - i))\ns = 0\nfor i, j in pos:\n    s += g[i][j]\nprint(s)",
  "const pos = new Set(); const lim = n < m ? n : m; for (let i = 0; i < lim; i++) { pos.add(i + ',' + i); pos.add(i + ',' + (m - 1 - i)); } let s = 0n; for (const key of pos) { const parts = key.split(','); s += g[Number(parts[0])][Number(parts[1])]; } const out = s;",
  sc_mat(["đặt Tong thành (0)", "đặt seen thành (0)"],
         ["..nếu (((r) = (c)) hoặc (((r) + (c)) = ((m) + (1)))) thì",
          "...nếu (((r) = (c)) hoặc ((r) < ((m) + (1)))) thì",
          "....thay đổi Tong một lượng (So)",
          "...(hết nếu)",
          "..(hết nếu)"]))

H("dem-cot-toan-0", "nc", "Cột toàn số không",
  "Đếm số cột mà mọi ô đều bằng 0.",
  "đếm số cột toàn số 0", "mat", MAT,
  "c = 0\nfor j in range(m):\n    ok = 1\n    for i in range(n):\n        if g[i][j] != 0:\n            ok = 0\n    if ok:\n        c += 1\nprint(c)",
  "let c = 0n; for (let j = 0; j < m; j++) { let ok = 1n; for (let i = 0; i < n; i++) if (g[i][j] !== 0n) ok = 0n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "xoá hết các mục của [Bang]", "lặp lại ((n) * (m)) lần", ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
    "đặt Tong thành (0)", "đặt j thành (1)",
    "lặp lại (m) lần",
    ".đặt ok thành (1)", ".đặt i thành (1)",
    ".lặp lại (n) lần",
    "..nếu (không ((mục ((((i) - (1)) * (m)) + (j)) của [Bang]) = (0))) thì", "...đặt ok thành (0)", "..(hết nếu)",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi j một lượng (1)",
    "(hết lặp)", "nói (Tong)"))

H("dem-cot-co-duong", "de", "Cột có số dương",
  "Đếm số cột có ít nhất một ô lớn hơn 0.",
  "đếm số cột chứa số dương", "mat", MAT,
  "c = 0\nfor j in range(m):\n    ok = 0\n    for i in range(n):\n        if g[i][j] > 0:\n            ok = 1\n    if ok:\n        c += 1\nprint(c)",
  "let c = 0n; for (let j = 0; j < m; j++) { let ok = 0n; for (let i = 0; i < n; i++) if (g[i][j] > 0n) ok = 1n; if (ok === 1n) c++; } const out = c;",
  B("hỏi [Nhập số dòng] và đợi", "đặt n thành (trả lời)", "hỏi [Nhập số cột] và đợi", "đặt m thành (trả lời)",
    "xoá hết các mục của [Bang]", "lặp lại ((n) * (m)) lần", ".hỏi [Nhập một ô] và đợi", ".thêm (trả lời) vào cuối [Bang]", "(hết lặp)",
    "đặt Tong thành (0)", "đặt j thành (1)",
    "lặp lại (m) lần",
    ".đặt ok thành (0)", ".đặt i thành (1)",
    ".lặp lại (n) lần",
    "..nếu ((mục ((((i) - (1)) * (m)) + (j)) của [Bang]) > (0)) thì", "...đặt ok thành (1)", "..(hết nếu)",
    "..thay đổi i một lượng (1)",
    ".(hết lặp)",
    ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
    ".thay đổi j một lượng (1)",
    "(hết lặp)", "nói (Tong)"))
