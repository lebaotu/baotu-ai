# Lời đề: mỗi bài một đoạn riêng, không ghép bốn câu khung.
import re

BANNED = (
    "đang giải bài",
    "gặp bài ",
    "mở vở",
    "cần làm xong",
    "và đọc đề",
)

LEAK = re.compile(
    r"số ván lẻ nhân|bình phương của tổng|chia cho ước chung lớn nhất|"
    r"2 mũ n|nhân với chính nó, nên|phần nguyên của n",
    re.I,
)
_FORM = re.compile(
    r"\((?:a|b|c|n|m|x|h|k)\s*(?:trừ|cộng|nhân)|"
    r"nhân c rồi cộng|rồi cộng b|số ghế là|"
    r"bằng tích|bằng thương|công thức|"
    r"hai lần tổng|bằng hai lần|bằng bốn lần|"
    r"2 mũ|bằng k nhân|chia cho ước|"
    r"bình phương của tổng|phần nguyên của n",
    re.I,
)

ACTORS = [
    "Bạn Na", "Bạn Khoa", "Bạn Hà", "Bạn My", "Bạn Tú", "Bạn Bi", "Bạn Lan", "Bạn Hùng",
    "Bạn Chi", "Bạn Dũng", "Bạn Oanh", "Bạn Phúc", "Bạn Quân", "Bạn Trang", "Bạn Sơn",
    "Bạn Yến", "Bạn Khang", "Bạn Liên", "Bạn Vy", "Bạn An", "Bạn Nam", "Bạn Mai",
    "Bạn Khôi", "Bạn Hà My",
]

PLACES = [
    "sân chào cờ", "thư viện tầng một", "phòng tin học", "bếp ăn bán trú",
    "vườn rau sau lớp", "hội chợ xuân", "bãi biển Mỹ Khê", "chân cầu Rồng",
    "chợ Hàn", "sân khấu đêm hội", "lớp học buổi chiều", "hành lang tầng hai",
    "nhà xe học sinh", "phòng y tế", "sân bóng", "hội trường",
    "cổng trường", "xưởng thủ công", "vườn hoa của trường", "siêu thị gần nhà",
    "bến xe Đà Nẵng", "bảo tàng thành phố", "nhà ông ngoại", "nhà bà nội",
    "bếp nhà", "sân thượng", "lớp ba", "lớp bốn",
    "lớp năm", "câu lạc bộ toán", "góc đọc sách", "sân hội khỏe",
    "lều trại dã ngoại", "vườn cà chua", "ao cá nhà ngoại", "quán nước đầu hẻm",
    "nhà văn hóa tổ dân phố", "phòng truyền thống", "kho đồ dùng", "bàn cờ ở thư viện",
    "sân chơi giờ ra chơi", "bờ sông Hàn", "công viên biển Đông", "lớp tiếng Anh",
    "tổ trực nhật", "lễ khai giảng", "ngày hội đọc sách", "hiên mưa của trường",
    "sân khấu ngày hội", "phòng họp tổ", "vườn cây của ông", "bến đò phía đông",
]

PROPS = [
    "quyển sổ ô ly", "hộp phấn trắng", "tờ giấy kẻ", "chiếc thước gỗ",
    "túi bi sắt", "hộp que tính", "tấm bảng con", "cuộn dây đo",
    "xấp thẻ số", "chiếc đồng hồ cát", "lịch tờ", "hộp kẹo",
    "rổ cam", "khay bánh", "túi đèn giấy", "dải cờ vải",
    "bảng ô vuông", "hộp sỏi", "cuốn sổ trực", "chiếc giỏ nhựa",
]

PADS = [
    "Cả tổ đọc lại từng ý, ai chưa hiểu thì hỏi trước khi tính.",
    "Chỉ dùng số tự nhiên, không lấy số âm và không bỏ bước giữa chừng.",
    "Kết quả được ghi rõ một lần, để khỏi phải tính lại khi so sổ.",
    "Bạn nào tính xong thì đưa sổ cho bạn bên cạnh kiểm một lượt.",
    "Cô nhắc làm đúng thứ tự đã nghe, không nhảy cóc.",
    "Số nào đã dùng rồi thì gạch nhẹ, kẻo cộng trùng.",
]


def _words(lines):
    return len(" ".join(lines).split())


def _sents(text):
    bits = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for bit in bits:
        bit = bit.strip()
        if not bit:
            continue
        if bit[-1] not in ".!?":
            bit += "."
        out.append(bit)
    return out


def _soften(sent, diff):
    if diff == "nc":
        return sent
    sent = re.sub(r",\s*tính bằng a nhân b rồi chia cho ước chung lớn nhất", "", sent)
    sent = re.sub(
        r"Tổng các lập phương từ 1 đến n bằng bình phương của tổng từ 1 đến n\.?",
        "Cộng lần lượt lập phương của từng số từ 1 đến n.",
        sent,
    )
    sent = sent.replace("bằng số ván lẻ nhân với chính nó", "là tổng vừa cộng")
    sent = sent.replace("Số ván lẻ bằng phần nguyên của n cộng 1 rồi chia 2.", "")
    sent = sent.replace("Tổng điểm bằng số ván lẻ nhân với chính nó, nên không bao giờ âm.", "Mọi điểm đều không âm.")
    return sent.strip()


def _clean_rule(p):
    parts = []
    for sent in _sents(p["rule"]):
        sent = _soften(sent, p["diff"])
        if not sent:
            continue
        if p["diff"] in ("de", "tb") and (LEAK.search(sent) or _FORM.search(sent)):
            continue
        parts.append(sent)
    if not parts:
        parts = ["Làm đúng quy tắc đã nghe, từng bước, chỉ với số tự nhiên."]
    return parts


def _prop_of(p, index):
    bank = {
        "sohoc": ["quyển vở ô ly", "bảng con", "hộp phấn"],
        "doisong": ["tờ lịch", "chiếc đồng hồ", "sổ trực"],
        "dayso": ["dãy thẻ số", "hàng que tính", "tờ giấy kẻ"],
        "xau": ["dải chữ", "mảnh giấy", "bảng chữ"],
        "demtohop": ["bảng đếm", "hộp que tính", "sổ thống kê"],
        "mophong": ["sơ đồ chơi", "vòng phấn", "bảng lượt"],
        "thamlam": ["giỏ đồ", "khay đồ", "túi chọn"],
        "hinhluoi": ["tờ giấy ô", "bàn cờ vẽ", "sơ đồ ghế"],
    }
    opts = bank.get(p["cat"], ["quyển sổ"])
    return opts[index % len(opts)]


def _build(p, index):
    actor = ACTORS[index % len(ACTORS)]
    place = _place(p, index)
    prop = _prop_of(p, index)
    bits = _clean_rule(p)
    ask = p["ask"].strip().rstrip(".")
    rule_where = bool(re.search(r"\b(ở|tại)\s+\S", p["rule"][:110].lower()))
    if rule_where:
        settings = [
            f"{actor} ngồi cạnh {prop} và làm cùng cả tổ.",
            f"{actor} đọc lại từng câu, tay đặt trên {prop}.",
            f"Cả tổ im để {actor} tính, {prop} nằm giữa bàn.",
        ]
        setting = settings[index % 3]
    else:
        settings = [
            f"{actor} mang {prop} ra {place} để {ask}.",
            f"Ở {place}, {actor} mở {prop} rồi bắt đầu {ask}.",
            f"{actor} và bạn cùng bàn ngồi ở {place}, vì cần {ask}.",
            f"Chiều hôm đó tại {place}, cô nhờ {actor} {ask}.",
        ]
        setting = settings[index % 4]
    closes = [
        f"Đáp số được ghi vào {prop}, bạn bên cạnh kiểm lại một lượt.",
        f"{actor} chỉ nộp khi đã làm đủ bước và không dùng số âm.",
        f"Cả nhóm ghi kết quả vào sổ, nên bài làm phải đúng.",
        f"Tính xong, {actor} đọc chậm cho cả tổ nghe rồi mới ngồi xuống.",
    ]
    lines = [setting, *bits, closes[index % 4]]
    return lines


def _place(p, index):
    rule = p["rule"].lower()
    for name in PLACES:
        if name.lower() in rule:
            return name
    keys = (
        "hội trường", "thư viện", "phòng tin học", "bếp", "mỹ khê", "cầu rồng",
        "chợ hàn", "sân thể dục", "sân bóng", "vườn", "lớp năm", "lớp bốn", "lớp ba",
        "cổng trường", "nhà xe", "phòng y tế",
    )
    for key in keys:
        if key in rule:
            return key
    home = {
        "sohoc": ["lớp học buổi chiều", "câu lạc bộ toán", "phòng tin học", "góc đọc sách", "bảng lớp"],
        "doisong": ["cổng trường", "bếp nhà", "sân chào cờ", "phòng y tế", "sân thượng"],
        "dayso": ["lớp bốn", "lớp năm", "bàn học", "phòng tin học", "thư viện tầng một"],
        "xau": ["lớp tiếng Anh", "ngày hội đọc sách", "thư viện tầng một", "bảng lớp", "góc đọc sách"],
        "demtohop": ["sân hội khỏe", "câu lạc bộ toán", "lớp ba", "kho đồ dùng", "sân chơi giờ ra chơi"],
        "mophong": ["sân bóng", "sân khấu đêm hội", "sân chơi giờ ra chơi", "lều trại dã ngoại", "hội trường"],
        "thamlam": ["hội chợ xuân", "bếp ăn bán trú", "siêu thị gần nhà", "chợ Hàn", "quán nước đầu hẻm"],
        "hinhluoi": ["hội trường", "sân khấu ngày hội", "lớp học buổi chiều", "sân cờ", "phòng truyền thống"],
    }
    opts = home.get(p["cat"], PLACES)
    return opts[index % len(opts)]


def _hash(text):
    h = 2166136261
    for ch in text:
        h ^= ord(ch)
        h = (h * 16777619) & 0xFFFFFFFF
    return h or 1


def _scenic(text):
    t = text.lower()
    keys = (
        "ở ", "tại ", "sân", "lớp ", "nhà ", "chợ", "vườn", "hội", "bếp",
        "cổng", "biển", "cầu ", "thư viện", "phòng ", "trường", "bàn ",
    )
    return any(k in t for k in keys)


def _one(text):
    text = " ".join(text.split()).strip()
    if not text:
        return ""
    if text[-1] not in ".!?":
        text += "."
    return text


def _where(actor, place, style):
    opts = [
        f"{actor} làm việc này tại {place}, cùng với cả tổ.",
        f"Chỗ làm của {actor} là {place}, không chuyển sang nơi khác.",
        f"{actor} trải vở ra ở {place} rồi mới tính.",
        f"Cô để {actor} ngồi ở {place} cho yên tĩnh.",
        f"Tổ của {actor} họp ở {place} để chốt cách làm.",
        f"{place[:1].upper() + place[1:]} là nơi {actor} nhận việc hôm đó.",
        f"Bạn cùng bàn ngồi cạnh {actor} ở {place} và theo dõi.",
        f"{actor} mang theo bút, chọn {place} vì yên hơn hành lang.",
    ]
    return opts[style % len(opts)]


def _lead(bit, actor, place, style):
    return _one(bit)


def _close(actor, place, scenic, style):
    if scenic:
        opts = [
            f"{actor} chỉ ghi một số kết quả, không viết thêm lời giải trên dòng đó.",
            "Cả nhóm soát lại từng bước, chỉ dùng số tự nhiên và không lấy số âm.",
            "Đáp số là một số tự nhiên, ghi một lần cho khỏi nhầm sang dòng khác.",
            f"{actor} đọc chậm kết quả cho cả tổ nghe, rồi ghi vào sổ.",
            "Ai đã dùng một số thì gạch nhẹ, để khỏi tính trùng.",
            "Kết quả nộp lên chỉ gồm số cần tìm, không kèm đơn vị.",
        ]
    else:
        opts = [
            f"{actor} ghi kết quả vào vở ngay tại {place}.",
            f"Ở {place}, cả tổ chỉ nhận số tự nhiên, không lấy số âm.",
            f"Làm xong, {actor} để đáp số trên bàn ở {place}.",
            f"{actor} vẫn ngồi ở {place} cho đến khi có đúng một kết quả.",
            f"Sổ của tổ nằm ở {place}, {actor} ghi đáp số vào đó.",
            f"Không ai chuyển {actor} sang chỗ khác, bài được chốt tại {place}.",
        ]
    return opts[style % len(opts)]


_PRE = {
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
_PLAY = {}


def _candidates(p):
    mode = p["mode"]
    sh = p["shape"]
    if mode == "n":
        lo, hi = int(sh[1]), int(sh[2])
        xs = []
        for v in (min(hi, max(lo, 6)), min(hi, max(lo, 9)), min(hi, max(lo, 12)), lo):
            if v not in xs:
                xs.append(v)
        return [str(v) for v in xs]
    if mode == "ab":
        lo, hi = int(sh[1]), min(int(sh[2]), 20)
        a = min(max(lo, 6), hi)
        b = min(max(lo, 4), hi)
        return [f"{a} {b}", f"{b} {a}"]
    if mode == "abc":
        lo, hi = int(sh[1]), min(int(sh[2]), 12)
        a = min(max(lo, 3), hi)
        return [f"{a} {a} {min(hi, a + 1)}"]
    if mode == "four":
        return ["2 3 4 5"]
    if mode == "arr":
        return ["5\n1 4 2 8 3", "4\n2 2 5 1"]
    if mode == "arrk":
        return ["5 2\n3 1 4 1 5", "4 1\n2 7 2 7"]
    if mode == "arrlr":
        return ["4\n3 1 4 2\n2 4"]
    if mode == "str":
        abc = sh[3] or "abc"
        return [abc[:1] * 3 + (abc[1:2] or abc[:1]) * 2, (abc[:3] or "abc")]
    if mode == "chstr":
        return ["hom nay di hoc", "be an com"]
    if mode == "grid":
        lo, hi = int(sh[1]), min(int(sh[2]), 8)
        a = min(max(lo, 3), hi)
        b = min(max(lo, 4), hi)
        return [f"{a} {b}"]
    if mode == "mat":
        return ["3 3\n1 2 3\n0 4 5\n6 0 7"]
    if mode == "hm":
        return ["7 15", "16 20", "23 59"]
    if mode == "hmk":
        return ["7 15 10", "23 50 20"]
    if mode == "dates":
        return ["1 1 28 2", "5 3 20 3"]
    if mode == "lr":
        return ["3 8", "1 6"]
    if mode == "big":
        d = min(int(sh[1]), 4)
        return ["1234"[:d] if d >= 4 else str(10 ** (d - 1) + 7)]
    if mode == "acn":
        return ["2 3 4", "7 7 3"]
    if mode == "nmx":
        return ["3 4 2", "2 3 1"]
    if mode == "letter":
        return ["a\nan ba an"]
    if mode == "kstr":
        return ["2\nabcabc"]
    if mode == "iv":
        return ["2\n1 4\n3 6"]
    if mode == "cook":
        return ["3\n2 1 3\n2\n4 2"]
    return ["1"]


def _play(p):
    if p["id"] in _PLAY:
        return _PLAY[p["id"]]
    import subprocess
    import sys
    pre = _PRE.get(p["mode"])
    found = None
    if pre:
        code = pre + p["py"]
        for data in _candidates(p):
            try:
                proc = subprocess.run(
                    [sys.executable, "-c", code],
                    input=data if data.endswith("\n") else data + "\n",
                    text=True,
                    capture_output=True,
                    timeout=2,
                )
            except Exception:
                continue
            if proc.returncode != 0:
                continue
            out = proc.stdout.strip()
            if not out or out[:1] == "-":
                continue
            shown = " / ".join(part.strip() for part in data.splitlines())
            rank = 0 if out in ("0", "1", "0 0") or shown in ("1", "2", "3") else 2
            if found is None or rank > found[0]:
                found = (rank, shown, out)
            if rank == 2:
                break
    _PLAY[p["id"]] = None if not found else (found[1], found[2])
    return _PLAY[p["id"]]


def _illustrate(p, style):
    got = _play(p)
    if not got:
        return "Tổ nhẩm một bộ số nhỏ theo đúng quy tắc vừa nghe, trước khi đưa bộ số lớn cho máy."
    shown, out = got
    opts = [
        f"Tổ thử trước với dữ liệu {shown} và đi đúng từng bước thì được {out}.",
        f"Với bộ số nhỏ {shown}, làm lần lượt như quy tắc ở trên thì ra {out}.",
        f"Trước bài dài, {shown} được lấy ra nhẩm thử và cho kết quả {out}.",
        f"Một lượt tập là {shown}; áp đúng quy tắc thì kết quả tập ấy là {out}.",
        f"Các bạn lấy {shown} làm ví dụ miệng, tính tay từng bước và cùng ra {out}.",
        f"Bộ số {shown} đủ để thấy quy tắc: kết quả của bộ này là {out}.",
    ]
    return opts[style % len(opts)]


def _pack(lines):
    out = []
    for ln in lines:
        ln = _one(ln)
        if ln:
            out.append(ln)
    while len(out) > 6:
        a = out[-2].rstrip(".!?")
        b = out[-1]
        b = b[0].lower() + b[1:]
        out[-2] = a + ", và " + b
        out.pop()
    fillers = [
        "Mọi số trong bài đều là số tự nhiên, không có số âm.",
        "Cả tổ làm đúng thứ tự đã nghe, không nhảy bước.",
        "Số nào đã dùng thì gạch nhẹ để khỏi cộng trùng.",
    ]
    fi = 0
    while len(out) < 4 and fi < len(fillers):
        out.append(fillers[fi])
        fi += 1
    guard = 0
    while _words(out) > 118 and guard < 6:
        guard += 1
        i = max(range(len(out)), key=lambda j: len(out[j].split()))
        bits = out[i].split()
        if len(bits) <= 14:
            break
        out[i] = " ".join(bits[:14]).rstrip(",.;") + "."
    if _words(out) < 60 and out:
        tails = [
            ", và không bỏ sót bước nào ở giữa.",
            ", mỗi bước xong thì mới sang bước sau.",
            ", để cả tổ nhìn cùng một kết quả.",
            ", không ghi thêm đơn vị phía sau.",
        ]
        out[-1] = out[-1].rstrip(".!?") + tails[len(out[-1]) % len(tails)]
    if _words(out) < 60 and len(out) < 6:
        out.append("Kết quả cuối cùng là một số tự nhiên, ghi rõ một dòng.")
    return out[:6]


def story_lines(p, index):
    if p["id"] in HAND:
        return _pack(list(HAND[p["id"]]))
    bits = _clean_rule(p)
    h = _hash(p["id"])
    actor = ACTORS[h % len(ACTORS)]
    place = _place(p, h)
    scenic = _scenic(bits[0]) if bits else False
    lines = []
    if scenic:
        lines.extend(bits)
    else:
        lines.append(_one(bits[0]))
        lines.append(_where(actor, place, h))
        lines.extend(bits[1:])
    lines.append(_illustrate(p, h // 7))
    lines.append(_close(actor, place, scenic, h // 3))
    return _pack(lines)


HAND = {
    "den-long-trung-thu": [
        "Nhân dịp đêm hội trăng rằm, lớp năm treo đèn quanh sân trường cho buổi liên hoan.",
        "Tối đầu tiên có a chiếc đèn, a là một số từ 2 đến 9.",
        "Mỗi đêm sau đó, số đèn được nhân lên c lần, và c cũng là một số từ 2 đến 9.",
        "Lớp không chép cả số đèn, vì chỉ chữ số cuối cùng mới quyết định nhóm màu được thắp sau đúng n đêm.",
        "Các bạn muốn biết chữ số hàng đơn vị ấy để ghi vào sổ treo đèn, rồi so với đèn thật ngoài sân.",
    ],
    "so-bao-danh": [
        "Sân hội khỏe của trường đông bạn, cô phát số báo danh theo một quy tắc riêng.",
        "Chỉ những số tận cùng bằng 1, 3, 7 hoặc 9 mới được phát, các số khác bỏ qua.",
        "Dãy bắt đầu bằng 1, rồi 3, 7, 9, sang chục sau là 11, 13, 17, 19, và cứ thế tiếp tục.",
        "Mỗi chục có đúng bốn số được phát, không hơn và không kém.",
        "Bạn đứng thứ n trong hàng cần biết đúng số báo danh của mình để đeo bảng trước giờ chạy.",
    ],
    "bi-van-le": [
        "Bạn Bi mang bị bi ra sân thể dục và chơi cùng các bạn lớp bốn.",
        "Ván thứ nhất được 1 điểm, ván thứ ba được 3 điểm, ván thứ năm được 5 điểm.",
        "Chỉ những ván có số thứ tự lẻ mới được cộng điểm, ván chẵn bỏ qua, không cộng và cũng không trừ.",
        "Các bạn cộng lần lượt cho đến ván lẻ cuối cùng không vượt quá n, rồi dừng.",
        "Điểm nào cũng là số tự nhiên. Cả nhóm cần tổng điểm đó để ghi lên bảng thi đua.",
    ],
    "vung-nghe-loa": [
        "Giữa sân trường có một loa, các bạn đứng thành những ô vuông quanh loa để nghe phổ biến.",
        "Từ ô đặt loa, mỗi phía trên, dưới, trái và phải có đúng n ô.",
        "Vì tính cả ô loa ở giữa, mỗi chiều dài hơn hai phía đó đúng một ô.",
        "Vùng nghe được là hình vuông gồm hết các ô trên hai chiều ấy.",
        "Lớp muốn biết vùng đó có bao nhiêu ô, để trải chiếu cho đủ chỗ ngồi.",
    ],
    "chia-cam": [
        "Bà để một rổ n quả cam trên phản và bảo các cháu tự chia.",
        "Nhóm bạn đông từ 2 đến 9 người, mỗi người phải nhận số cam bằng nhau, không ai được bẻ quả.",
        "Trong các cách chia được, các bạn chọn nhóm đông người nhất.",
        "Nếu không có nhóm nào từ 2 đến 9 người chia đều được thì coi như chưa chia, kết quả là 0.",
        "Số người của nhóm được chọn sẽ ghi vào mảnh giấy dán trên rổ.",
    ],
    "tong-ghe-mot-cot": [
        "Hội trường kê n hàng ghế, mỗi hàng có m ghế, dành cho buổi gặp mặt đầu năm.",
        "Người ta đánh số ghế từ 1, đi hết một hàng từ trái sang phải rồi xuống hàng kế tiếp.",
        "Cột thứ x gồm những ghế đứng cùng một vị trí trong mọi hàng, ghế này thẳng hàng với ghế kia.",
        "Không cộng ghế ở cột khác, và không đánh số theo chiều dọc.",
        "Các bạn trực cần tổng số ghi trên những ghế thuộc đúng cột đó để kiểm với sơ đồ.",
    ],
    "doan-co-hai-mau": [
        "Lớp xếp một dãy cờ trước sân khấu, mỗi lá chỉ là một trong ba màu ghi bằng chữ a, b hoặc c.",
        "Một đoạn là vài lá đứng liền nhau, không nhảy cóc và không lấy lá ở xa chen vào.",
        "Đoạn cần đếm là đoạn có đúng hai màu khác nhau, không phải một màu và cũng không phải cả ba.",
        "Khi một đoạn đã lẫn đủ hơn hai màu thì không nối thêm lá phía sau của đoạn ấy nữa.",
        "Bạn giữ cờ muốn biết có bao nhiêu đoạn như thế để báo cáo cho cô trước giờ văn nghệ.",
    ],
    "ban-cuoi-vong-tron": [
        "Các bạn lớp năm đứng thành một vòng trên sân, đánh số từ 1 theo chiều kim đồng hồ.",
        "Có a bạn trong vòng. Người đếm bắt đầu từ bạn số 1.",
        "Đếm đủ b bạn còn đứng trong vòng thì bạn vừa được đếm phải rời ra.",
        "Bạn kế tiếp được tính lại từ một, và cuộc đếm tiếp tục cho đến khi chỉ còn đúng một bạn.",
        "Số của bạn còn lại là kết quả cần tìm, để biết ai nhận phần thưởng cuối buổi.",
    ],
    "lech-hai-nua": [
        "Bạn Na viết một số tự nhiên dài vào vở khi ngồi ở thư viện.",
        "Cắt dãy chữ số thành nửa trái và nửa phải, hai nửa dài bằng nhau.",
        "Nếu số chữ số là lẻ thì chữ số đúng giữa không cộng vào nửa nào.",
        "Cộng chữ số từng nửa, rồi lấy tổng lớn hơn trừ tổng nhỏ hơn, nên độ lệch không âm.",
        "Độ lệch ấy được ghi bên cạnh số, để cả nhóm so xem hai nửa lệch nhau bao nhiêu.",
    ],
    "chu-so-day-lien": [
        "Bạn Khoa viết liền các số 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 và tiếp tục, không chèn dấu cách.",
        "Dãy chữ số vì thế dính vào nhau, vị trí được tính từ 1, từ trái sang phải.",
        "Các số một chữ số chiếm một dải đầu, sau đó đến số hai chữ số, rồi số dài hơn.",
        "Cần đúng chữ số đứng ở vị trí thứ n, không phải cả số chứa chữ số đó.",
        "Bạn Khoa sẽ khoanh chữ số ấy trên bảng để các bạn kiểm lại từng vị trí.",
    ],
}


def yeu_cau(p, index):
    ask = p["ask"].strip().rstrip(".")
    forms = [
        f"Hãy lập trình để {ask}.",
        f"Em viết một chương trình {ask}.",
        f"Viết chương trình {ask}, rồi in kết quả ra màn hình.",
        f"Các bạn cần một chương trình {ask}.",
        f"Máy tính của lớp phải {ask}.",
        f"Giúp các bạn {ask}.",
        f"Hãy tính giúp bằng chương trình: {ask}.",
        f"Lập trình để {ask} và chỉ in đáp số.",
    ]
    return forms[index % len(forms)]


def _fmt(n):
    return f"{n:,}".replace(",", ".")


def input_spec(p):
    mode = p["mode"]
    sh = p["shape"]
    if mode == "n":
        return f"Một dòng ghi số tự nhiên n ({_fmt(sh[1])} ≤ n ≤ {_fmt(sh[2])}). n là số chính của bài."
    if mode == "ab":
        return f"Một dòng ghi hai số tự nhiên a và b, cách nhau một dấu cách. Mỗi số từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "abc":
        return f"Một dòng ghi ba số tự nhiên a, b và c, cách nhau một dấu cách. Mỗi số từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "four":
        return f"Một dòng ghi bốn số tự nhiên, cách nhau một dấu cách. Mỗi số từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "arr":
        return (
            f"Dòng 1 ghi số phần tử n ({_fmt(sh[1])} ≤ n ≤ {_fmt(sh[2])}). "
            f"Dòng 2 ghi n số tự nhiên, mỗi số từ {_fmt(sh[3])} đến {_fmt(sh[4])}, cách nhau một dấu cách."
        )
    if mode == "arrk":
        return (
            f"Dòng 1 ghi n và k, cách nhau một dấu cách ({_fmt(sh[1])} ≤ n ≤ {_fmt(sh[2])}, {_fmt(sh[5])} ≤ k ≤ {_fmt(sh[6])}). "
            f"Dòng 2 ghi n số tự nhiên, mỗi số từ {_fmt(sh[3])} đến {_fmt(sh[4])}."
        )
    if mode == "arrlr":
        return (
            f"Dòng 1 ghi n (1 ≤ n ≤ {_fmt(sh[1])}). Dòng 2 ghi n số tự nhiên, mỗi số từ 0 đến {_fmt(sh[2])}. "
            "Dòng 3 ghi hai chỉ số L và R tính từ 1, với L không lớn hơn R và R không lớn hơn n."
        )
    if mode == "str":
        return f"Một dòng ghi xâu dài từ {_fmt(sh[1])} đến {_fmt(sh[2])}, chỉ gồm các chữ cái được nêu trong đề."
    if mode == "chstr":
        return f"Một dòng ghi một câu chữ thường, có thể có dấu cách, dài từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "grid":
        return f"Một dòng ghi hai số tự nhiên là số hàng và số cột, mỗi số từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "mat":
        return (
            f"Dòng 1 ghi số dòng n và số cột m, mỗi số từ {_fmt(sh[1])} đến {_fmt(sh[2])}. "
            f"n dòng tiếp theo, mỗi dòng m số tự nhiên từ {_fmt(sh[3])} đến {_fmt(sh[4])}."
        )
    if mode == "hm":
        return "Một dòng ghi giờ h và phút m, cách nhau một dấu cách. h từ 0 đến 23, m từ 0 đến 59."
    if mode == "hmk":
        return "Một dòng ghi giờ h, phút m và số phút k cần cộng, cách nhau một dấu cách. h từ 0 đến 23, m từ 0 đến 59, k từ 0 đến 300."
    if mode == "dates":
        return "Một dòng ghi ngày và tháng của mốc đầu, rồi ngày và tháng của mốc sau, trong năm không nhuận. Mốc sau không đứng trước mốc đầu."
    if mode == "lr":
        return f"Một dòng ghi hai số L và R, với 1 ≤ L ≤ R ≤ {_fmt(sh[1])}."
    if mode == "big":
        return f"Một dòng ghi một số tự nhiên có từ 1 đến {sh[1]} chữ số, không có chữ số 0 ở đầu."
    if mode == "acn":
        return f"Một dòng ghi ba số a, c và n. a và c từ 2 đến 9, n từ 1 đến {_fmt(sh[1])}. a là số ban đầu, c là thừa số mỗi lần, n là số lần."
    if mode == "nmx":
        return f"Một dòng ghi n, m và x. n và m từ {_fmt(sh[1])} đến {_fmt(sh[2])}, x từ 1 đến m. n là số hàng, m là số cột, x là cột cần tính."
    if mode == "letter":
        return f"Dòng 1 ghi một chữ cái thường cần đếm. Dòng 2 ghi một câu chữ thường, có thể có dấu cách, dài từ {_fmt(sh[1])} đến {_fmt(sh[2])}."
    if mode == "kstr":
        return f"Dòng 1 ghi số tự nhiên k. Dòng 2 ghi một xâu chữ thường dài từ {_fmt(sh[3])} đến {_fmt(sh[4])}, và k không vượt quá độ dài xâu."
    if mode == "iv":
        return (
            f"Dòng 1 ghi số đoạn n ({_fmt(sh[1])} ≤ n ≤ {_fmt(sh[2])}). "
            f"n dòng sau, mỗi dòng hai số là đầu và cuối một đoạn, đầu nhỏ hơn cuối và cuối không quá {_fmt(sh[3])}."
        )
    if mode == "cook":
        return f"Dòng 1 ghi n. Dòng 2 ghi n số. Dòng 3 ghi m. Dòng 4 ghi m số. Mỗi dãy có từ 1 đến {_fmt(sh[1])} số, mỗi số từ 1 đến {_fmt(sh[2])}."
    return "Dữ liệu vào đúng như các số được nêu trong đề."


CLOCK_OUT = {
    "phut-ke-tiep": "Một dòng ghi hai số tự nhiên cách nhau một dấu cách: giờ và phút sau khi thêm một phút. Không viết dính hai số thành một.",
    "phut-lien-truoc": "Một dòng ghi hai số tự nhiên cách nhau một dấu cách: giờ và phút trước đó một phút.",
    "cong-phut-trong-ngay": "Một dòng ghi hai số tự nhiên cách nhau một dấu cách: giờ và phút sau khi cộng thêm.",
    "gio-phut-tu-phut": "Một dòng ghi hai số tự nhiên cách nhau một dấu cách: số giờ và số phút còn lẻ. Ví dụ 5 giờ 17 phút thì in 5 17.",
}


def _multi_print(py):
    i = 0
    while True:
        j = py.find("print(", i)
        if j < 0:
            return False
        k = j + len("print(")
        depth = 1
        buf = []
        while k < len(py) and depth:
            ch = py[k]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            if depth == 1 and ch == ",":
                return True
            k += 1
        i = k
    return False


def output_spec(p):
    if p["id"] in CLOCK_OUT:
        return CLOCK_OUT[p["id"]]
    if _multi_print(p["py"]):
        return "Một dòng ghi các số của kết quả, cách nhau bởi một dấu cách."
    if p["mode"] == "acn":
        return "Một dòng ghi một chữ số, là chữ số hàng đơn vị cần tìm."
    return "Một dòng ghi một số tự nhiên, là kết quả của bài."


def walk_kind(p):
    pid = p["id"]
    py = p["py"].replace(" ", "")
    special = {
        "tong-1-n": "sum1",
        "bi-van-le": "odds",
        "tong-chan-den-n": "evens",
        "tong-binh-phuong": "sq",
        "tong-lap-phuong": "cube",
        "giai-thua": "fact",
        "uoc-chung-lon": "gcd",
        "boi-chung-nho": "lcm",
        "den-long-trung-thu": "den",
        "lech-hai-nua": "lech",
        "vung-nghe-loa": "loa",
        "tong-ghe-mot-cot": "ghe",
        "so-bao-danh": "sbd",
        "chia-cam": "cam",
        "chu-so-day-lien": "lien",
        "doan-co-hai-mau": "haimau",
        "ban-cuoi-vong-tron": "vong",
        "phut-ke-tiep": "clocknext",
        "phut-lien-truoc": "clockprev",
        "cong-phut-trong-ngay": "clockadd",
        "gio-phut-tu-phut": "clocksplit",
    }
    if pid in special:
        return special[pid]
    if p["mode"] == "hm":
        return "clock1"
    if p["mode"] == "dates":
        return "dates"
    if "sum(a)" in py or "sum(a[" in py:
        return "arrsum"
    if "max(a)" in py:
        return "arrmax"
    if "min(a)" in py:
        return "arrmin"
    if ("str(n)" in py or "str(s)" in py) and p["mode"] == "n":
        return "digits"
    if p["mode"] == "arr":
        return "arr"
    if p["mode"] == "arrk":
        return "arrk"
    if p["mode"] in ("str", "chstr", "kstr", "letter"):
        return "strx"
    if p["mode"] == "mat":
        return "mat"
    if p["mode"] == "ab":
        return "ab"
    if p["mode"] == "abc":
        return "abc"
    if p["mode"] == "n":
        return "nn"
    return "gen"


def audit_lines(p, lines):
    text = " ".join(lines)
    errs = []
    n = _words(lines)
    if n < 60 or n > 120:
        errs.append(f"chữ {n}")
    if len(lines) < 4 or len(lines) > 6:
        errs.append(f"câu {len(lines)}")
    low = text.lower()
    for ban in BANNED:
        if ban in low:
            errs.append(ban)
    title = p["title"].strip().lower()
    if title and (f"bài {title}" in low or f"đề {title}" in low):
        errs.append("lặp tên bài")
    if p["diff"] in ("de", "tb") and LEAK.search(text):
        errs.append("lộ công thức")
    return errs
