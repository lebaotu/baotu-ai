# 64 bài tính toán đời sống.
N = ("n", 1, 1_000_000)
N0 = ("n", 0, 1_000_000)
AB = ("ab", 0, 1_000_000)
AB1 = ("ab", 1, 1_000_000)
ABC = ("abc", 0, 1_000_000)
ABC1 = ("abc", 1, 1_000_000)
HM = ("hm",)
HMK = ("hmk",)
DAT = ("dates",)
FOUR = ("four", 0, 59)

def D(pid, diff, title, rule, ask, mode, shape, py, js, *sc):
    add(pid, "doisong", diff, title, rule, ask, mode, shape, py, js, B(*sc))

def hm(*rest):
    return ("hỏi [Nhập giờ] và đợi", "đặt h thành (trả lời)", "hỏi [Nhập phút] và đợi", "đặt m thành (trả lời)", *rest)

def ab(*rest):
    return ("hỏi [Nhập số thứ nhất] và đợi", "đặt a thành (trả lời)", "hỏi [Nhập số thứ hai] và đợi", "đặt b thành (trả lời)", *rest)

def abc(*rest):
    return (*ab(), "hỏi [Nhập số thứ ba] và đợi", "đặt c thành (trả lời)", *rest)

def nn(*rest):
    return ("hỏi [Nhập n] và đợi", "đặt n thành (trả lời)", *rest)

def md_fill():
    days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    lines = ["xóa hết các mục của [Md]"]
    for d in days:
        lines.append(f"thêm ({d}) vào cuối [Md]")
    return lines

def doy_of(day, month, out):
    return [
        f"đặt {out} thành ({day})",
        "đặt i thành (1)",
        f"lặp lại (({month}) - (1)) lần",
        f".thay đổi {out} một lượng (mục (i) của [Md])",
        ".thay đổi i một lượng (1)",
        "(hết lặp)",
    ]

D("phut-trong-ngay", "de", "Phút trong ngày",
  "Đồng hồ ở cổng trường chỉ giờ h và phút m. Tính số phút đã trôi từ lúc 0 giờ.",
  "tính số phút từ lúc 0 giờ", "hm", HM, "print(h * 60 + m)", "const out = h * 60n + m;",
  *hm("nói (((h) * (60)) + (m))"))

D("giay-trong-ngay", "de", "Giây trong ngày",
  "Cô Mai tính số giây từ lúc 0 giờ đến giờ h phút m. Mỗi phút có 60 giây.",
  "tính số giây từ lúc 0 giờ", "hm", HM, "print(h * 3600 + m * 60)", "const out = h * 3600n + m * 60n;",
  *hm("nói ((((h) * (3600)) + ((m) * (60))))"))

D("muon-gio-chao-co", "de", "Muộn giờ chào cờ",
  "Chào cờ bắt đầu lúc 7 giờ. Bạn đến lúc h giờ m phút. Tính số phút đến muộn. Nếu đến đúng hoặc sớm thì in 0.",
  "tính số phút đến muộn", "hm", HM,
  "now = h * 60 + m\nprint(0 if now <= 420 else now - 420)",
  "const now = h * 60n + m; const out = now <= 420n ? 0n : now - 420n;",
  *hm("đặt now thành (((h) * (60)) + (m))", "đặt kq thành (0)", "nếu ((now) > (420)) thì", ".đặt kq thành ((now) - (420))", "(hết nếu)", "nói (kq)"))

D("phut-toi-gio-sau", "de", "Phút tới giờ sau",
  "Kim phút đang ở m. Tính số phút nữa thì sang đúng giờ tiếp theo. Nếu đang đúng giờ thì kết quả là 0.",
  "tính số phút tới đúng giờ sau", "hm", HM,
  "print(0 if m == 0 else 60 - m)",
  "const out = m === 0n ? 0n : 60n - m;",
  *hm("đặt kq thành (0)", "nếu không ((m) = (0)) thì", ".đặt kq thành ((60) - (m))", "(hết nếu)", "nói (kq)"))

D("buoi-chieu", "de", "Buổi chiều",
  "Buổi chiều được tính từ 12 giờ trở đi. In 1 nếu giờ h thuộc buổi chiều, in 0 nếu còn buổi sáng.",
  "cho biết đã sang buổi chiều hay chưa", "hm", HM,
  "print(1 if h >= 12 else 0)",
  "const out = h >= 12n ? 1n : 0n;",
  *hm("đặt kq thành (0)", "nếu ((h) > (11)) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

D("tong-chu-so-dong-ho", "de", "Tổng chữ số đồng hồ",
  "Tách các chữ số của giờ và của phút rồi cộng lại. Giờ 7 viết là 0 và 7.",
  "tính tổng các chữ số trên mặt đồng hồ", "hm", HM,
  "print(h // 10 + h % 10 + m // 10 + m % 10)",
  "const out = h / 10n + h % 10n + m / 10n + m % 10n;",
  *hm("nói (((((làm tròn xuống ((h) / (10))) + ((h) chia lấy dư (10))) + (làm tròn xuống ((m) / (10)))) + ((m) chia lấy dư (10))))"))

D("phut-ke-tiep", "tb", "Phút kế tiếp",
  "Bấm đồng hồ thêm một phút. Nếu phút đang là 59 thì sang giờ sau và phút về 0. Qua 23 giờ thì về 0 giờ.",
  "cho biết giờ và phút sau một phút", "hm", HM,
  "print((h + 1) % 24, 0) if m + 1 == 60 else print(h, m + 1)",
  "const out = m + 1n === 60n ? String((h + 1n) % 24n) + ' 0' : String(h) + ' ' + String(m + 1n);",
  *hm("nếu ((m) = (59)) thì", ".nói (nối (nối (((h) + (1)) chia lấy dư (24)) và [ ]) và (0))", "(hết nếu)", "nếu không ((m) = (59)) thì", ".nói (nối (nối (h) và [ ]) và ((m) + (1)))", "(hết nếu)"))

D("phut-lien-truoc", "tb", "Phút liền trước",
  "Lùi đồng hồ một phút. Nếu phút đang là 0 thì lùi một giờ và phút thành 59. Nếu đang 0 giờ 0 phút thì về 23 giờ 59 phút.",
  "cho biết giờ và phút trước đó một phút", "hm", HM,
  "print(h, m - 1) if m > 0 else (print(h - 1, 59) if h > 0 else print(23, 59))",
  "const out = m > 0n ? String(h) + ' ' + String(m - 1n) : h > 0n ? String(h - 1n) + ' 59' : '23 59';",
  *hm("nếu ((m) > (0)) thì", ".nói (nối (nối (h) và [ ]) và ((m) - (1)))", "(hết nếu)", "nếu (((m) = (0)) và ((h) > (0))) thì", ".nói (nối (nối ((h) - (1)) và [ ]) và (59))", "(hết nếu)", "nếu (((m) = (0)) và ((h) = (0))) thì", ".nói (nối (nối (23) và [ ]) và (59))", "(hết nếu)"))

D("cong-phut-trong-ngay", "tb", "Cộng phút trong ngày",
  "Lấy giờ h phút m rồi cộng thêm k phút. Nếu qua nửa đêm thì chỉ giữ giờ trong cùng một ngày, từ 0 đến 23.",
  "cho biết giờ và phút sau khi cộng", "hmk", HMK,
  "total = (h * 60 + m + k) % (24 * 60)\nprint(total // 60, total % 60)",
  "const total = (h * 60n + m + k) % (24n * 60n); const out = String(total / 60n) + ' ' + String(total % 60n);",
  "hỏi [Nhập giờ] và đợi", "đặt h thành (trả lời)", "hỏi [Nhập phút] và đợi", "đặt m thành (trả lời)", "hỏi [Nhập số phút] và đợi", "đặt k thành (trả lời)",
  "đặt tong thành ((((h) * (60)) + (m)) + (k))", "đặt tong thành ((tong) chia lấy dư (1440))",
  "nói (nối (nối (làm tròn xuống ((tong) / (60))) và [ ]) và ((tong) chia lấy dư (60)))")

D("gio-phut-tu-phut", "de", "Đổi phút ra giờ",
  "Có n phút cần đổi thành giờ và phút lẻ. Một giờ có 60 phút.",
  "đổi n phút thành giờ và phút", "n", N0,
  "print(n // 60, n % 60)",
  "const out = String(n / 60n) + ' ' + String(n % 60n);",
  *nn("nói (nối (nối (làm tròn xuống ((n) / (60))) và [ ]) và ((n) chia lấy dư (60)))"))

D("dem-o-lai", "de", "Đêm ở lại",
  "Bạn ở lại từ ngày d1 tháng m1 đến ngày d2 tháng m2 trong năm không nhuận. Số đêm bằng số ngày lịch trừ đi.",
  "tính số đêm ở lại", "dates", DAT,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\ndef doy(d, m):\n    s = d\n    for i in range(1, m):\n        s += md[i]\n    return s\nprint(doy(d2, m2) - doy(d1, m1))",
  "const out = BigInt(doy(d2, m2) - doy(d1, m1));",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  *md_fill(),
  *doy_of("d1", "m1", "A"),
  *doy_of("d2", "m2", "B"),
  "nói ((B) - (A))")

D("ngay-ca-hai-dau", "de", "Ngày tính cả hai đầu",
  "Đếm số ngày lịch từ mốc đầu đến mốc sau, tính cả hai ngày. Hai mốc cùng ngày thì kết quả là 1.",
  "đếm số ngày tính cả hai đầu", "dates", DAT,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\ndef yday(d, m):\n    s = d\n    for i in range(1, m):\n        s += md[i]\n    return s\nprint(yday(d2, m2) - yday(d1, m1) + 1)",
  "const out = BigInt(doy(d2, m2) - doy(d1, m1) + 1);",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  *md_fill(),
  *doy_of("d1", "m1", "A"),
  *doy_of("d2", "m2", "B"),
  "nói (((B) - (A)) + (1))")

D("ngay-thu-trong-nam", "de", "Ngày thứ trong năm",
  "Mốc đầu chỉ để biết chuyến đi không quay ngược lịch. Kết quả là ngày thứ bao nhiêu trong năm của mốc sau.",
  "tính ngày thứ trong năm của mốc sau", "dates", DAT,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\ns = d2\nfor i in range(1, m2):\n    s += md[i]\nprint(s)",
  "const out = BigInt(doy(d2, m2));",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  *md_fill(),
  *doy_of("d2", "m2", "B"),
  "nói (B)")

D("ngay-con-trong-nam", "de", "Ngày còn trong năm",
  "Năm không nhuận có 365 ngày. Tính số ngày còn lại sau mốc sau, không tính chính ngày đó.",
  "tính số ngày còn lại sau mốc sau", "dates", DAT,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\ns = d2\nfor i in range(1, m2):\n    s += md[i]\nprint(365 - s)",
  "const out = BigInt(365 - doy(d2, m2));",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  *md_fill(),
  *doy_of("d2", "m2", "B"),
  "nói ((365) - (B))")

D("cung-mot-thang", "de", "Cùng một tháng",
  "Hai mốc lịch được ghi đủ ngày và tháng. In 1 nếu hai mốc cùng tháng, in 0 nếu khác tháng.",
  "cho biết hai mốc có cùng tháng hay không", "dates", DAT,
  "print(1 if m1 == m2 else 0)",
  "const out = m1 === m2 ? 1 : 0;",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  "đặt kq thành (0)", "nếu ((m1) = (m2)) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)")

D("so-thang-di-qua", "de", "Số tháng đi qua",
  "Chuyến đi từ tháng m1 đến tháng m2. Hiệu hai tháng cho biết đã bước qua bao nhiêu lần sang tháng mới.",
  "tính hiệu tháng của hai mốc", "dates", DAT,
  "print(m2 - m1)",
  "const out = BigInt(m2 - m1);",
  "hỏi [Ngày đầu] và đợi", "đặt d1 thành (trả lời)", "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)",
  "hỏi [Ngày sau] và đợi", "đặt d2 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  "nói ((m2) - (m1))")

D("thang-ba-muoi-mot", "tb", "Tháng ba mươi mốt ngày",
  "Trên quãng từ tháng của mốc đầu đến tháng của mốc sau, đếm các tháng có 31 ngày. Các tháng đó là 1, 3, 5, 7, 8, 10 và 12.",
  "đếm số tháng 31 ngày trên quãng đó", "dates", DAT,
  "big = {1, 3, 5, 7, 8, 10, 12}\nc = 0\nfor m in range(m1, m2 + 1):\n    if m in big:\n        c += 1\nprint(c)",
  "const big = new Set([1, 3, 5, 7, 8, 10, 12]); let c = 0; for (let m = m1; m <= m2; m++) if (big.has(m)) c++; const out = BigInt(c);",
  "hỏi [Tháng đầu] và đợi", "đặt m1 thành (trả lời)", "hỏi [Tháng sau] và đợi", "đặt m2 thành (trả lời)",
  "đặt Tong thành (0)", "đặt m thành (m1)", "lặp lại cho đến khi ((m) > (m2))",
  ".đặt ok thành (0)", ".nếu ((m) = (1)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (3)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (5)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (7)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (8)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (10)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((m) = (12)) thì", "..đặt ok thành (1)", ".(hết nếu)",
  ".nếu ((ok) = (1)) thì", "..thay đổi Tong một lượng (1)", ".(hết nếu)",
  ".thay đổi m một lượng (1)", "(hết lặp)", "nói (Tong)")

D("thu-cua-ngay", "tb", "Thứ của một ngày",
  "Cho ngày a, tháng b và thứ của ngày 1 tháng 1 là c. Thứ được đánh số từ 0 đến 6, rồi lặp lại. Nếu ngày tháng không hợp lệ thì in 0.",
  "tính thứ của ngày đó", "abc", ABC,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\nif b < 1 or b > 12 or a < 1 or a > md[b]:\n    print(0)\nelse:\n    s = a\n    for i in range(1, b):\n        s += md[i]\n    print((c + s - 1) % 7)",
  "const md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; const day = Number(a); const month = Number(b); const w = Number(c); let out = 0n; if (month >= 1 && month <= 12 && day >= 1 && day <= md[month]) { let s = day; for (let i = 1; i < month; i++) s += md[i]; out = BigInt((w + s - 1) % 7); }",
  *abc(
      *md_fill(),
      "đặt kq thành (0)",
      "đặt hop thành (0)",
      "nếu ((((b) > (0)) và ((b) < (13))) và ((a) > (0))) thì",
      ".đặt mdlen thành (mục (b) của [Md])",
      ".nếu ((a) < ((mdlen) + (1))) thì",
      "..đặt hop thành (1)",
      ".(hết nếu)",
      "(hết nếu)",
      "nếu ((hop) = (1)) thì",
      ".đặt s thành (a)",
      ".đặt i thành (1)",
      ".lặp lại ((b) - (1)) lần",
      "..thay đổi s một lượng (mục (i) của [Md])",
      "..thay đổi i một lượng (1)",
      ".(hết lặp)",
      ".đặt kq thành ((((c) + (s)) - (1)) chia lấy dư (7))",
      "(hết nếu)",
      "nói (kq)",
  ))

D("so-tiet-giua-hai-gio", "tb", "Số tiết giữa hai giờ",
  "Mỗi tiết dài 45 phút. Mốc giờ chỉ hợp lệ khi giờ không quá 23 và phút không quá 59. Nếu mốc sau đứng trước mốc đầu, hoặc giờ không hợp lệ, thì in 0.",
  "tính số tiết trọn vẹn nằm giữa hai mốc", "four", FOUR,
  "def ok(h, m):\n    return h <= 23 and m <= 59\nif not (ok(a, b) and ok(c, d)):\n    print(0)\nelse:\n    t1 = a * 60 + b\n    t2 = c * 60 + d\n    print(0 if t2 < t1 else (t2 - t1) // 45)",
  "const ok = (h, m) => h <= 23n && m <= 59n; let out = 0n; if (ok(a, b) && ok(c, d)) { const t1 = a * 60n + b; const t2 = c * 60n + d; if (t2 >= t1) out = (t2 - t1) / 45n; }",
  "hỏi [Giờ đầu] và đợi", "đặt a thành (trả lời)", "hỏi [Phút đầu] và đợi", "đặt b thành (trả lời)",
  "hỏi [Giờ sau] và đợi", "đặt c thành (trả lời)", "hỏi [Phút sau] và đợi", "đặt d thành (trả lời)",
  "đặt t1 thành (((a) * (60)) + (b))", "đặt t2 thành (((c) * (60)) + (d))",
  "đặt kq thành (0)", "nếu ((t2) > ((t1) - (1))) thì", ".đặt kq thành (làm tròn xuống (((t2) - (t1)) / (45)))", "(hết nếu)", "nói (kq)")

D("tien-thua", "de", "Tiền thừa",
  "Mẹ đưa a đồng, món hàng giá b đồng. Tính tiền thừa. Nếu tiền đưa không đủ thì in 0.",
  "tính số tiền thừa", "ab", AB,
  "print(0 if a < b else a - b)",
  "const out = a < b ? 0n : a - b;",
  *ab("đặt kq thành (0)", "nếu ((a) > ((b) - (1))) thì", ".đặt kq thành ((a) - (b))", "(hết nếu)", "nói (kq)"))

D("tong-ba-mon", "de", "Tổng ba món",
  "Hóa đơn có ba món giá a, b và c. Cần cộng cả ba món.",
  "tính tổng ba món", "abc", ABC, "print(a + b + c)", "const out = a + b + c;",
  *abc("nói (((a) + (b)) + (c))"))

D("giam-gia-co-tran", "tb", "Giảm giá có trần",
  "Món hàng giá a đồng được giảm b phần trăm, nhưng số tiền giảm không vượt quá c đồng và cũng không vượt quá giá món hàng.",
  "tính số tiền phải trả", "abc", ABC,
  "giam = a * b // 100\nif giam > c:\n    giam = c\nif giam > a:\n    giam = a\nprint(a - giam)",
  "let giam = a * b / 100n; if (giam > c) giam = c; if (giam > a) giam = a; const out = a - giam;",
  *abc("đặt giam thành (làm tròn xuống (((a) * (b)) / (100)))", "nếu ((giam) > (c)) thì", ".đặt giam thành (c)", "(hết nếu)", "nếu ((giam) > (a)) thì", ".đặt giam thành (a)", "(hết nếu)", "nói ((a) - (giam))"))

D("tien-thue", "tb", "Tiền thuế",
  "Giá hàng là a đồng. Thuế là b phần trăm của giá, lấy phần nguyên. Số tiền phải trả bằng giá cộng thuế.",
  "tính số tiền sau thuế", "ab", AB, "print(a + a * b // 100)", "const out = a + a * b / 100n;",
  *ab("nói ((a) + (làm tròn xuống (((a) * (b)) / (100))))"))

D("lam-tron-nghin", "de", "Làm tròn nghìn",
  "Giá n đồng được làm tròn đến hàng nghìn gần nhất. Nếu phần lẻ từ 500 trở lên thì làm tròn lên.",
  "tính giá sau khi làm tròn đến hàng nghìn", "n", N0,
  "print((n + 500) // 1000 * 1000)",
  "const out = (n + 500n) / 1000n * 1000n;",
  *nn("nói (((làm tròn xuống (((n) + (500)) / (1000))) * (1000)))"))

D("doi-km-ra-met", "de", "Đổi ki lô mét ra mét",
  "Quãng đường gồm a ki lô mét và thêm b mét. Đổi tất cả ra mét.",
  "tính tổng số mét", "ab", AB, "print(a * 1000 + b)", "const out = a * 1000n + b;",
  *ab("nói ((((a) * (1000)) + (b)))"))

D("dien-tich-san", "de", "Diện tích sân",
  "Sân hình chữ nhật có chiều dài a mét và chiều rộng b mét. Diện tích bằng dài nhân rộng.",
  "tính diện tích sân", "ab", AB, "print(a * b)", "const out = a * b;",
  *ab("nói ((a) * (b))"))

D("chu-vi-san", "de", "Chu vi sân",
  "Sân chữ nhật dài a mét và rộng b mét. Chu vi bằng hai lần tổng dài và rộng.",
  "tính chu vi sân", "ab", AB, "print(2 * (a + b))", "const out = 2n * (a + b);",
  *ab("nói (((2) * ((a) + (b))))"))

D("the-tich-hop", "de", "Thể tích hộp",
  "Hộp quà có ba cạnh a, b và c xăng ti mét. Thể tích bằng tích ba cạnh.",
  "tính thể tích hộp", "abc", ABC, "print(a * b * c)", "const out = a * b * c;",
  *abc("nói ((((a) * (b)) * (c)))"))

D("dien-tich-manh-vuon", "de", "Diện tích mảnh vườn",
  "Mảnh vườn hình tam giác có đáy a và chiều cao b. Diện tích lấy phần nguyên của đáy nhân cao rồi chia 2.",
  "tính phần nguyên diện tích mảnh vườn", "ab", AB, "print(a * b // 2)", "const out = a * b / 2n;",
  *ab("nói (làm tròn xuống (((a) * (b)) / (2)))"))

D("chu-vi-tam-giac", "tb", "Chu vi tam giác",
  "Ba que có độ dài a, b và c. Nếu ghép được thành tam giác thì in chu vi. Nếu không ghép được thì in 0.",
  "tính chu vi nếu ghép được tam giác", "abc", ABC,
  "print(a + b + c if a + b > c and a + c > b and b + c > a else 0)",
  "const out = (a + b > c && a + c > b && b + c > a) ? a + b + c : 0n;",
  *abc("đặt kq thành (0)", "nếu ((((a) + (b)) > (c)) và (((a) + (c)) > (b)) và (((b) + (c)) > (a))) thì", ".đặt kq thành (((a) + (b)) + (c))", "(hết nếu)", "nói (kq)"))

D("trung-binh-hai-ban", "de", "Trung bình hai bạn",
  "Hai bạn được a điểm và b điểm. Trung bình lấy phần nguyên của tổng chia 2.",
  "tính phần nguyên trung bình hai điểm", "ab", AB, "print((a + b) // 2)", "const out = (a + b) / 2n;",
  *ab("nói (làm tròn xuống (((a) + (b)) / (2)))"))

D("trung-binh-ba-ban", "de", "Trung bình ba bạn",
  "Ba bạn được a, b và c điểm. Trung bình lấy phần nguyên của tổng chia 3.",
  "tính phần nguyên trung bình ba điểm", "abc", ABC, "print((a + b + c) // 3)", "const out = (a + b + c) / 3n;",
  *abc("nói (làm tròn xuống ((((a) + (b)) + (c)) / (3)))"))

D("mon-cao-nhat", "de", "Môn cao nhất",
  "Ba môn được a, b và c điểm. Chọn điểm cao nhất.",
  "cho biết điểm cao nhất", "abc", ABC,
  "m = a\nif b > m:\n    m = b\nif c > m:\n    m = c\nprint(m)",
  "let m = a; if (b > m) m = b; if (c > m) m = c; const out = m;",
  *abc("đặt m thành (a)", "nếu ((b) > (m)) thì", ".đặt m thành (b)", "(hết nếu)", "nếu ((c) > (m)) thì", ".đặt m thành (c)", "(hết nếu)", "nói (m)"))

D("mon-thap-nhat", "de", "Môn thấp nhất",
  "Ba môn được a, b và c điểm. Chọn điểm thấp nhất.",
  "cho biết điểm thấp nhất", "abc", ABC,
  "m = a\nif b < m:\n    m = b\nif c < m:\n    m = c\nprint(m)",
  "let m = a; if (b < m) m = b; if (c < m) m = c; const out = m;",
  *abc("đặt m thành (a)", "nếu ((b) < (m)) thì", ".đặt m thành (b)", "(hết nếu)", "nếu ((c) < (m)) thì", ".đặt m thành (c)", "(hết nếu)", "nói (m)"))

D("lech-ba-mon", "de", "Lệch ba môn",
  "Lấy điểm cao nhất trừ điểm thấp nhất trong ba môn a, b và c.",
  "tính độ lệch giữa môn cao nhất và môn thấp nhất", "abc", ABC,
  "hi = lo = a\nfor x in (b, c):\n    if x > hi:\n        hi = x\n    if x < lo:\n        lo = x\nprint(hi - lo)",
  "let hi = a; let lo = a; for (const x of [b, c]) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;",
  *abc("đặt hi thành (a)", "đặt lo thành (a)", "nếu ((b) > (hi)) thì", ".đặt hi thành (b)", "(hết nếu)", "nếu ((b) < (lo)) thì", ".đặt lo thành (b)", "(hết nếu)", "nếu ((c) > (hi)) thì", ".đặt hi thành (c)", "(hết nếu)", "nếu ((c) < (lo)) thì", ".đặt lo thành (c)", "(hết nếu)", "nói ((hi) - (lo))"))

D("diem-o-giua", "tb", "Điểm ở giữa",
  "Có ba điểm a, b và c. Sau khi xếp từ nhỏ đến lớn, lấy điểm đứng giữa.",
  "cho biết điểm đứng giữa", "abc", ABC,
  "x, y, z = a, b, c\nif x > y:\n    x, y = y, x\nif y > z:\n    y, z = z, y\nif x > y:\n    x, y = y, x\nprint(y)",
  "let x = a; let y = b; let z = c; if (x > y) { const t = x; x = y; y = t; } if (y > z) { const t = y; y = z; z = t; } if (x > y) { const t = x; x = y; y = t; } const out = y;",
  *abc("đặt x thành (a)", "đặt y thành (b)", "đặt z thành (c)",
      "nếu ((x) > (y)) thì", ".đặt t thành (x)", ".đặt x thành (y)", ".đặt y thành (t)", "(hết nếu)",
      "nếu ((y) > (z)) thì", ".đặt t thành (y)", ".đặt y thành (z)", ".đặt z thành (t)", "(hết nếu)",
      "nếu ((x) > (y)) thì", ".đặt t thành (x)", ".đặt x thành (y)", ".đặt y thành (t)", "(hết nếu)",
      "nói (y)"))

D("so-mon-dat", "tb", "Số môn đạt",
  "Đạt môn khi điểm từ 5 trở lên. Đếm trong ba điểm a, b và c có bao nhiêu môn đạt.",
  "đếm số môn đạt", "abc", ABC,
  "print((a >= 5) + (b >= 5) + (c >= 5))",
  "const out = (a >= 5n ? 1n : 0n) + (b >= 5n ? 1n : 0n) + (c >= 5n ? 1n : 0n);",
  *abc("đặt Tong thành (0)", "nếu ((a) > (4)) thì", ".thay đổi Tong một lượng (1)", "(hết nếu)", "nếu ((b) > (4)) thì", ".thay đổi Tong một lượng (1)", "(hết nếu)", "nếu ((c) > (4)) thì", ".thay đổi Tong một lượng (1)", "(hết nếu)", "nói (Tong)"))

D("ngay-cua-thang", "de", "Ngày của tháng",
  "Trong năm không nhuận, tháng 1, 3, 5, 7, 8, 10 và 12 có 31 ngày. Tháng 4, 6, 9 và 11 có 30 ngày. Tháng 2 có 28 ngày. Nếu n không phải tháng hợp lệ thì in 0.",
  "cho biết số ngày của tháng n", "n", N,
  "md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\nprint(md[n] if 1 <= n <= 12 else 0)",
  "const md = [0n, 31n, 28n, 31n, 30n, 31n, 30n, 31n, 31n, 30n, 31n, 30n, 31n]; const out = n >= 1n && n <= 12n ? md[Number(n)] : 0n;",
  *nn("đặt kq thành (0)", "nếu ((n) = (2)) thì", ".đặt kq thành (28)", "(hết nếu)", "nếu (((n) = (4)) hoặc ((n) = (6)) hoặc ((n) = (9)) hoặc ((n) = (11))) thì", ".đặt kq thành (30)", "(hết nếu)", "nếu (((n) = (1)) hoặc ((n) = (3)) hoặc ((n) = (5)) hoặc ((n) = (7)) hoặc ((n) = (8)) hoặc ((n) = (10)) hoặc ((n) = (12))) thì", ".đặt kq thành (31)", "(hết nếu)", "nói (kq)"))

D("quy-cua-thang", "de", "Quý của tháng",
  "Tháng 1 đến 3 là quý 1, tháng 4 đến 6 là quý 2, tháng 7 đến 9 là quý 3, tháng 10 đến 12 là quý 4. Nếu n không phải tháng thì in 0.",
  "cho biết quý của tháng n", "n", N,
  "print((n - 1) // 3 + 1 if 1 <= n <= 12 else 0)",
  "const out = n >= 1n && n <= 12n ? (n - 1n) / 3n + 1n : 0n;",
  *nn("đặt kq thành (0)", "nếu (((n) > (0)) và ((n) < (13))) thì", ".đặt kq thành ((làm tròn xuống (((n) - (1)) / (3))) + (1))", "(hết nếu)", "nói (kq)"))

D("dien-hinh-vuong", "de", "Diện tích hình vuông",
  "Hình vuông có cạnh n xăng ti mét. Diện tích bằng cạnh nhân cạnh.",
  "tính diện tích hình vuông", "n", N, "print(n * n)", "const out = n * n;",
  *nn("nói ((n) * (n))"))

D("the-tich-khoi", "de", "Thể tích khối",
  "Khối lập phương có cạnh n. Thể tích bằng cạnh nhân ba lần.",
  "tính thể tích khối lập phương", "n", N, "print(n * n * n)", "const out = n * n * n;",
  *nn("nói ((((n) * (n)) * (n)))"))

D("chu-vi-hinh-vuong", "de", "Chu vi hình vuông",
  "Hình vuông cạnh n có bốn cạnh bằng nhau. Chu vi bằng bốn lần cạnh.",
  "tính chu vi hình vuông", "n", N, "print(4 * n)", "const out = 4n * n;",
  *nn("nói (((4) * (n)))"))

D("vien-gach-san", "tb", "Viền gạch sân",
  "Sân có a hàng và b cột ô. Ô viền là ô nằm trên mép. Nếu một chiều bằng 0 thì không có ô nào. Nếu một chiều bằng 1 thì mọi ô đều là viền.",
  "đếm số ô viền", "ab", AB,
  "if a == 0 or b == 0:\n    print(0)\nelif a == 1 or b == 1:\n    print(a * b)\nelse:\n    print((a + b - 2) * 2)",
  "let out = 0n; if (a === 0n || b === 0n) out = 0n; else if (a === 1n || b === 1n) out = a * b; else out = (a + b - 2n) * 2n;",
  *ab("đặt kq thành (0)", "nếu (((a) = (0)) hoặc ((b) = (0))) thì", ".đặt kq thành (0)", "(hết nếu)", "nếu ((((a) = (1)) hoặc ((b) = (1))) và ((a) > (0)) và ((b) > (0))) thì", ".đặt kq thành ((a) * (b))", "(hết nếu)", "nếu (((a) > (1)) và ((b) > (1))) thì", ".đặt kq thành ((((a) + (b)) - (2)) * (2))", "(hết nếu)", "nói (kq)"))

D("o-giua-san", "tb", "Ô giữa sân",
  "Sân a hàng b cột. Bỏ hàng đầu, hàng cuối, cột đầu và cột cuối. Số ô còn lại là ô giữa. Nếu không còn thì in 0.",
  "đếm số ô giữa", "ab", AB,
  "aa = 0 if a < 2 else a - 2\nbb = 0 if b < 2 else b - 2\nprint(aa * bb)",
  "const aa = a < 2n ? 0n : a - 2n; const bb = b < 2n ? 0n : b - 2n; const out = aa * bb;",
  *ab("đặt aa thành (0)", "đặt bb thành (0)", "nếu ((a) > (1)) thì", ".đặt aa thành ((a) - (2))", "(hết nếu)", "nếu ((b) > (1)) thì", ".đặt bb thành ((b) - (2))", "(hết nếu)", "nói ((aa) * (bb))"))

D("ngay-doc-xong", "tb", "Ngày đọc xong",
  "Mỗi ngày đọc được a trang. Cuốn sách có b trang. Tính số ngày tối thiểu để đọc xong. Nếu a bằng 0 thì in 0.",
  "tính số ngày cần để đọc xong sách", "ab", AB,
  "print(0 if a == 0 else (b + a - 1) // a)",
  "const out = a === 0n ? 0n : (b + a - 1n) / a;",
  *ab("đặt kq thành (0)", "nếu không ((a) = (0)) thì", ".đặt kq thành (làm tròn xuống ((((b) + (a)) - (1)) / (a)))", "(hết nếu)", "nói (kq)"))

D("thung-son", "tb", "Thùng sơn",
  "Bức tường diện tích bằng a nhân b. Mỗi thùng sơn phủ được c mét vuông. Tính số thùng tối thiểu. Nếu c bằng 0 thì in 0.",
  "tính số thùng sơn cần mua", "abc", ABC,
  "print(0 if c == 0 else (a * b + c - 1) // c)",
  "const out = c === 0n ? 0n : (a * b + c - 1n) / c;",
  *abc("đặt kq thành (0)", "nếu không ((c) = (0)) thì", ".đặt kq thành (làm tròn xuống (((((a) * (b)) + (c)) - (1)) / (c)))", "(hết nếu)", "nói (kq)"))

D("so-vien-gach-lat", "nc", "Số viên gạch lát",
  "Sân dài a, rộng b, mỗi viên gạch vuông cạnh c. Cả chiều dài và chiều rộng đều phải phủ kín, viên cuối được tính tròn lên. Nếu c bằng 0 thì in 0.",
  "tính số viên gạch cần lát", "abc", ABC,
  "print(0 if c == 0 else ((a + c - 1) // c) * ((b + c - 1) // c))",
  "const out = c === 0n ? 0n : ((a + c - 1n) / c) * ((b + c - 1n) / c);",
  *abc("đặt kq thành (0)", "nếu không ((c) = (0)) thì", ".đặt p thành (làm tròn xuống ((((a) + (c)) - (1)) / (c)))", ".đặt q thành (làm tròn xuống ((((b) + (c)) - (1)) / (c)))", ".đặt kq thành ((p) * (q))", "(hết nếu)", "nói (kq)"))

D("lich-truc-nhat", "tb", "Lịch trực nhật",
  "Có a bạn, đánh số từ 1 đến a. Ngày thứ b do bạn ((b trừ 1) chia lấy dư a) rồi cộng 1 đảm nhiệm. Nếu a hoặc b bằng 0 thì in 0.",
  "cho biết số của bạn trực ngày thứ b", "ab", AB,
  "print(0 if a == 0 or b == 0 else (b - 1) % a + 1)",
  "const out = a === 0n || b === 0n ? 0n : (b - 1n) % a + 1n;",
  *ab("đặt kq thành (0)", "nếu (((a) > (0)) và ((b) > (0))) thì", ".đặt kq thành ((((b) - (1)) chia lấy dư (a)) + (1))", "(hết nếu)", "nói (kq)"))

D("mua-hai-loai", "nc", "Mua hai loại",
  "Có a đồng. Kẹo giá b đồng, bánh giá c đồng. Mỗi món mua bao nhiêu cũng được. Tìm tổng số món nhiều nhất. Nếu một giá bằng 0 thì in 0.",
  "tính số món nhiều nhất mua được", "abc", ABC1,
  "if b == 0 or c == 0:\n    print(0)\nelse:\n    best = 0\n    x = 0\n    while x * b <= a:\n        y = (a - x * b) // c\n        if x + y > best:\n            best = x + y\n        x += 1\n    print(best)",
  "let out = 0n; if (b !== 0n && c !== 0n) { let x = 0n; while (x * b <= a) { const y = (a - x * b) / c; if (x + y > out) out = x + y; x++; } }",
  *abc("đặt best thành (0)", "nếu (((b) > (0)) và ((c) > (0))) thì", ".đặt x thành (0)", ".lặp lại cho đến khi (((x) * (b)) > (a))", "..đặt y thành (làm tròn xuống ((((a) - ((x) * (b)))) / (c)))", "..nếu (((x) + (y)) > (best)) thì", "...đặt best thành ((x) + (y))", "..(hết nếu)", "..thay đổi x một lượng (1)", ".(hết lặp)", "(hết nếu)", "nói (best)"))

D("du-tien-mua", "de", "Đủ tiền mua",
  "Bạn có a đồng, món đồ giá b đồng. In 1 nếu đủ tiền, in 0 nếu thiếu.",
  "cho biết có đủ tiền mua hay không", "ab", AB,
  "print(1 if a >= b else 0)",
  "const out = a >= b ? 1n : 0n;",
  *ab("đặt kq thành (0)", "nếu ((a) > ((b) - (1))) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

D("du-cho-ngoi", "tb", "Đủ chỗ ngồi",
  "Có a hàng, mỗi hàng b ghế. Đoàn có c bạn. In 1 nếu ghế đủ, in 0 nếu thiếu.",
  "cho biết ghế có đủ cho đoàn hay không", "abc", ABC,
  "print(1 if a * b >= c else 0)",
  "const out = a * b >= c ? 1n : 0n;",
  *abc("đặt kq thành (0)", "nếu (((a) * (b)) > ((c) - (1))) thì", ".đặt kq thành (1)", "(hết nếu)", "nói (kq)"))

D("thieu-cho-ngoi", "tb", "Thiếu chỗ ngồi",
  "Có a hàng, mỗi hàng b ghế, đoàn có c bạn. Tính số bạn chưa có ghế. Nếu ghế dư thì in 0.",
  "tính số bạn chưa có ghế", "abc", ABC,
  "need = a * b\nprint(0 if c <= need else c - need)",
  "const need = a * b; const out = c <= need ? 0n : c - need;",
  *abc("đặt need thành ((a) * (b))", "đặt kq thành (0)", "nếu ((c) > (need)) thì", ".đặt kq thành ((c) - (need))", "(hết nếu)", "nói (kq)"))

D("diem-cong-toi-da", "de", "Điểm cộng tối đa",
  "Điểm gốc là a, điểm thưởng là b. Tổng không được quá 10. Nếu vượt thì chỉ lấy 10.",
  "tính điểm sau khi cộng thưởng", "ab", AB,
  "s = a + b\nprint(10 if s > 10 else s)",
  "const s = a + b; const out = s > 10n ? 10n : s;",
  *ab("đặt s thành ((a) + (b))", "nếu ((s) > (10)) thì", ".đặt s thành (10)", "(hết nếu)", "nói (s)"))

D("phan-tram-dat", "tb", "Phần trăm đạt",
  "Lớp có b bạn, trong đó a bạn đạt. Phần trăm lấy phần nguyên của a nhân 100 rồi chia b. Nếu b bằng 0 thì in 0.",
  "tính phần trăm bạn đạt", "ab", AB,
  "print(0 if b == 0 else a * 100 // b)",
  "const out = b === 0n ? 0n : a * 100n / b;",
  *ab("đặt kq thành (0)", "nếu không ((b) = (0)) thì", ".đặt kq thành (làm tròn xuống ((((a) * (100)) ) / (b)))", "(hết nếu)", "nói (kq)"))

D("chenh-hai-ban", "de", "Chênh hai bạn",
  "Hai bạn cao a xăng ti mét và b xăng ti mét. Độ chênh là số lớn hơn trừ số nhỏ hơn.",
  "tính độ chênh chiều cao", "ab", AB,
  "print(a - b if a > b else b - a)",
  "const out = a > b ? a - b : b - a;",
  *ab("nếu ((a) > (b)) thì", ".nói ((a) - (b))", "(hết nếu)", "nếu không ((a) > (b)) thì", ".nói ((b) - (a))", "(hết nếu)"))

D("ai-cao-hon", "de", "Ai cao hơn",
  "So sánh chiều cao a và b. In 1 nếu a cao hơn, in 2 nếu b cao hơn, in 0 nếu bằng nhau.",
  "cho biết bạn nào cao hơn", "ab", AB,
  "print(1 if a > b else 2 if b > a else 0)",
  "const out = a > b ? 1n : b > a ? 2n : 0n;",
  *ab("đặt kq thành (0)", "nếu ((a) > (b)) thì", ".đặt kq thành (1)", "(hết nếu)", "nếu ((b) > (a)) thì", ".đặt kq thành (2)", "(hết nếu)", "nói (kq)"))

D("tien-ve-xe", "de", "Tiền vé xe",
  "Người lớn mua vé 20000 đồng, trẻ em mua vé 10000 đồng. Có a người lớn và b trẻ em.",
  "tính tổng tiền vé", "ab", AB, "print(a * 20000 + b * 10000)", "const out = a * 20000n + b * 10000n;",
  *ab("nói ((((a) * (20000)) + ((b) * (10000))))"))

D("gia-cuoc-taxi", "de", "Giá cước taxi",
  "Taxi mở cửa 8000 đồng và mỗi ki lô mét thêm 12000 đồng. Quãng đường là n ki lô mét.",
  "tính tiền taxi", "n", N0, "print(8000 + n * 12000)", "const out = 8000n + n * 12000n;",
  *nn("nói (((8000) + ((n) * (12000))))"))

D("giam-khi-mua-nhieu", "tb", "Giảm khi mua nhiều",
  "Mỗi quyển giá b đồng. Mua a quyển. Nếu mua từ 10 quyển thì chỉ trả một nửa, lấy phần nguyên.",
  "tính số tiền phải trả", "ab", AB,
  "print(a * b // 2 if a >= 10 else a * b)",
  "const out = a >= 10n ? a * b / 2n : a * b;",
  *ab("nếu ((a) > (9)) thì", ".nói (làm tròn xuống (((a) * (b)) / (2)))", "(hết nếu)", "nếu không ((a) > (9)) thì", ".nói ((a) * (b))", "(hết nếu)"))

D("tien-phat-sach", "de", "Tiền phạt sách",
  "Trả sách muộn n ngày, mỗi ngày phạt 1000 đồng. Tiền phạt không vượt quá 20000 đồng.",
  "tính tiền phạt", "n", N0,
  "t = n * 1000\nprint(20000 if t > 20000 else t)",
  "const t = n * 1000n; const out = t > 20000n ? 20000n : t;",
  *nn("đặt t thành ((n) * (1000))", "nếu ((t) > (20000)) thì", ".đặt t thành (20000)", "(hết nếu)", "nói (t)"))

D("nen-thong-nhau", "nc", "Nến thông nhau",
  "Có a cây nến. Cứ b mẫu nến thì đổi được một cây nến mới. Nến mới khi cháy xong cũng thành mẫu. Tính tổng số nến đã cháy. Nếu b nhỏ hơn 2 thì không đổi được và kết quả là a.",
  "tính tổng số nến cháy được", "ab", AB,
  "if b <= 1:\n    print(a)\nelse:\n    ans = a\n    stub = a\n    while stub >= b:\n        new = stub // b\n        ans += new\n        stub = stub % b + new\n    print(ans)",
  "let out = a; if (b > 1n) { let stub = a; while (stub >= b) { const made = stub / b; out += made; stub = stub % b + made; } }",
  *ab("đặt ans thành (a)", "đặt stub thành (a)", "nếu ((b) > (1)) thì", ".lặp lại cho đến khi ((stub) < (b))", "..đặt made thành (làm tròn xuống ((stub) / (b)))", "..thay đổi ans một lượng (made)", "..đặt stub thành (((stub) chia lấy dư (b)) + (made))", ".(hết lặp)", "(hết nếu)", "nói (ans)"))

D("ech-len-gieng", "nc", "Ếch lên giếng",
  "Giếng sâu c tấc. Ban ngày ếch lên a tấc, ban đêm tuột b tấc. Khi chạm miệng giếng trong ban ngày thì dừng, không tuột nữa. Nếu không lên được thì in 0.",
  "tính số ngày ếch lên tới miệng giếng", "abc", ABC,
  "if a >= c and not (a == 0 and c > 0):\n    print(1 if c > 0 or a > 0 else 0)\nelif a <= b:\n    print(0)\nelse:\n    net = a - b\n    print((c - a + net - 1) // net + 1)",
  "let out = 0n; if (a >= c) out = (c === 0n && a === 0n) ? 0n : 1n; else if (a > b) { const net = a - b; out = (c - a + net - 1n) / net + 1n; }",
  *abc("đặt kq thành (0)", "nếu ((a) > ((c) - (1))) thì", ".đặt kq thành (1)", "(hết nếu)", "nếu (((a) > (b)) và ((a) < (c))) thì", ".đặt net thành ((a) - (b))", ".đặt kq thành ((làm tròn xuống (((((c) - (a)) + (net)) - (1)) / (net))) + (1))", "(hết nếu)", "nói (kq)"))

D("so-coc-hang-rao", "tb", "Số cọc hàng rào",
  "Hàng rào dài a mét, cứ b mét lại có một cọc, tính cả cọc ở hai đầu. Nếu b bằng 0 thì in 0.",
  "tính số cọc", "ab", AB,
  "print(0 if b == 0 else a // b + 1)",
  "const out = b === 0n ? 0n : a / b + 1n;",
  *ab("đặt kq thành (0)", "nếu không ((b) = (0)) thì", ".đặt kq thành ((làm tròn xuống ((a) / (b))) + (1))", "(hết nếu)", "nói (kq)"))

D("so-nhat-cat", "tb", "Số nhát cắt",
  "Sợi dây dài a xăng ti mét, mỗi đoạn cần dài b xăng ti mét. Chỉ đếm số nhát cắt để được các đoạn trọn, không tính đoạn vụn. Nếu không cắt được đoạn nào thì in 0.",
  "tính số nhát cắt", "ab", AB,
  "p = 0 if b == 0 else a // b\nprint(0 if p == 0 else p - 1)",
  "const p = b === 0n ? 0n : a / b; const out = p === 0n ? 0n : p - 1n;",
  *ab("đặt p thành (0)", "nếu không ((b) = (0)) thì", ".đặt p thành (làm tròn xuống ((a) / (b)))", "(hết nếu)", "đặt kq thành (0)", "nếu ((p) > (0)) thì", ".đặt kq thành ((p) - (1))", "(hết nếu)", "nói (kq)"))
