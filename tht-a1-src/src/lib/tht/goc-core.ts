// @ts-nocheck

function modPow(base: bigint, exp: bigint, mod: bigint): bigint {
  let r = 1n;
  base %= mod;
  while (exp > 0n) {
    if (exp & 1n) r = (r * base) % mod;
    base = (base * base) % mod;
    exp >>= 1n;
  }
  return r;
}
function doy(day: number, month: number): number {
  const md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  let s = day;
  for (let m = 1; m < month; m++) s += md[m];
  return s;
}
function traceGoc(id: string, input: string): string {
  return "";
}

function joinDots(xs: string[], last: string): string {
  if (xs.length === 0) return "";
  if (xs.length === 1) return xs[0];
  if (xs.length === 2) return xs[0] + " và " + xs[1];
  return xs.slice(0, -1).join(", ") + " và " + xs[xs.length - 1];
}

function walkGoc(kind: string, input: string, output: string): string {
  const raw = input.trim();
  const lines = raw.split(/\n/).map((s) => s.trim()).filter(Boolean);
  const out = output.trim();
  const n0 = () => BigInt((lines[0] || "0").split(/\s+/)[0] || "0");
  try {
    if (kind === "sum1") {
      const n = Number(n0());
      if (n <= 12) {
        const xs: string[] = [];
        for (let i = 1; i <= n; i++) xs.push(String(i));
        return `Cộng lần lượt từ 1 đến ${n}: ${xs.join(" + ")}.`;
      }
      return `Cộng các số từ 1 đến ${n}. Số hạng đầu là 1, số hạng cuối là ${n}, có ${n} số hạng.`;
    }
    if (kind === "odds") {
      const n = Number(n0());
      const xs: string[] = [];
      for (let i = 1; i <= n; i += 2) xs.push(String(i));
      if (xs.length <= 12) return `Các ván lẻ không vượt quá ${n} là ${joinDots(xs, "")}. Cộng ${xs.join(" + ")}.`;
      return `Chỉ cộng các số lẻ từ 1 đến ${xs[xs.length - 1]}. Có ${xs.length} số lẻ như thế.`;
    }
    if (kind === "evens") {
      const n = Number(n0());
      const xs: string[] = [];
      for (let i = 2; i <= n; i += 2) xs.push(String(i));
      if (!xs.length) return `Không có số chẵn nào không vượt quá ${n}.`;
      if (xs.length <= 12) return `Các số chẵn không vượt quá ${n} là ${joinDots(xs, "")}. Cộng ${xs.join(" + ")}.`;
      return `Cộng các số chẵn từ 2 đến ${xs[xs.length - 1]}. Có ${xs.length} số chẵn.`;
    }
    if (kind === "sq") {
      const n = Number(n0());
      if (n <= 8) {
        const xs: string[] = [];
        for (let i = 1; i <= n; i++) xs.push(`${i}×${i}`);
        return `Bình phương từng số rồi cộng: ${xs.join(" + ")}.`;
      }
      return `Cộng bình phương của từng số từ 1 đến ${n}, bắt đầu từ 1×1 và kết thúc ở ${n}×${n}.`;
    }
    if (kind === "cube") {
      const n = Number(n0());
      if (n <= 6) {
        const xs: string[] = [];
        for (let i = 1; i <= n; i++) xs.push(`${i}×${i}×${i}`);
        return `Lập phương từng số rồi cộng: ${xs.join(" + ")}.`;
      }
      return `Cộng lập phương của từng số từ 1 đến ${n}. Số đầu là 1×1×1, số cuối là ${n}×${n}×${n}.`;
    }
    if (kind === "fact") {
      const n = Number(n0());
      const xs: string[] = [];
      for (let i = 1; i <= n; i++) xs.push(String(i));
      return `Nhân lần lượt ${xs.join(" × ")}.`;
    }
    if (kind === "gcd") {
      const ps = raw.split(/\s+/).map((x) => BigInt(x));
      let a = ps[0] ?? 0n;
      let b = ps[1] ?? 0n;
      const bits: string[] = [];
      let guard = 0;
      while (b !== 0n && guard < 12) {
        bits.push(`${a} chia ${b} dư ${a % b}`);
        const t = a % b;
        a = b;
        b = t;
        guard++;
      }
      return bits.length ? `Lần lượt lấy số dư: ${bits.join("; ")}. Ước chung lớn nhất là số khác 0 cuối cùng.` : `Một trong hai số là 0, ước chung chính là số còn lại.`;
    }
    if (kind === "lcm") {
      const ps = raw.split(/\s+/).map((x) => BigInt(x));
      return `Hai số là ${ps[0] ?? 0n} và ${ps[1] ?? 0n}. Tìm ước chung lớn nhất trước, rồi suy ra bội chung nhỏ nhất. Nếu một số là 0 thì bội chung là 0.`;
    }
    if (kind === "den") {
      const ps = raw.split(/\s+/).map((x) => BigInt(x));
      const a = ps[0] ?? 0n;
      const c = ps[1] ?? 0n;
      const n = ps[2] ?? 0n;
      if (n > 8n) return `Giữ chữ số hàng đơn vị, bắt đầu từ ${a} rồi nhân với ${c} đúng ${n} lần.`;
      let x = a % 10n;
      const bits: string[] = [];
      for (let i = 0n; i < n; i++) {
        const prod = x * (c % 10n);
        const nxt = prod % 10n;
        bits.push(`${x}×${c % 10n}=${prod}, chữ số tạm là ${nxt}`);
        x = nxt;
      }
      return `Bắt đầu từ ${a}, không bắt đầu từ 1. ` + bits.join("; ") + ".";
    }
    if (kind === "lech") {
      const s = raw;
      const h = Math.floor(s.length / 2);
      let trai = 0;
      let phai = 0;
      for (let i = 0; i < h; i++) trai += Number(s[i]);
      for (let i = s.length - h; i < s.length; i++) phai += Number(s[i]);
      const lon = Math.max(trai, phai);
      const nho = Math.min(trai, phai);
      return `Tổng nửa trái là ${trai}, tổng nửa phải là ${phai}. Lấy ${lon} trừ ${nho}.`;
    }
    if (kind === "loa") {
      const n = n0();
      const side = 2n * n + 1n;
      return `Mỗi phía có ${n} ô, cộng ô giữa nên mỗi chiều có ${side} ô. Vùng nghe là hình vuông cạnh ${side}.`;
    }
    if (kind === "ghe") {
      const ps = raw.split(/\s+/).map((x) => BigInt(x));
      const n = ps[0] ?? 0n;
      const m = ps[1] ?? 0n;
      const x = ps[2] ?? 0n;
      const bits: string[] = [];
      if (n <= 6n) {
        for (let r = 0n; r < n; r++) bits.push(String(r * m + x));
        return `Ghế trên cột ${x} của bảng ${n} hàng ${m} cột là ${bits.join(", ")}. Cộng các số đó.`;
      }
      return `Bảng có ${n} hàng, mỗi hàng ${m} ghế. Lấy ghế cột ${x} của từng hàng rồi cộng.`;
    }
    if (kind === "sbd") {
      const n = Number(n0());
      const show: number[] = [];
      let x = 0;
      while (show.length < n && x < n * 10 + 20) {
        x++;
        const d = x % 10;
        if (d === 1 || d === 3 || d === 7 || d === 9) show.push(x);
      }
      if (n <= 8) return `Dãy số được phát bắt đầu ${show.join(", ")}. Số đứng thứ ${n} là ${out}.`;
      return `Trong dãy chỉ nhận số tận cùng 1, 3, 7 hoặc 9, số đứng thứ ${n} là ${out}.`;
    }
    if (kind === "cam") {
      const n = Number(n0());
      const ok: string[] = [];
      for (let d = 2; d <= 9; d++) if (n % d === 0) ok.push(String(d));
      if (!ok.length) return `${n} quả không chia đều cho nhóm nào từ 2 đến 9 người.`;
      return `${n} chia hết cho ${joinDots(ok, "")}. Nhóm đông nhất trong các số đó được chọn.`;
    }
    if (kind === "lien") {
      return `Viết liền 123456789101112… rồi đếm từ trái, vị trí thứ ${raw} là chữ số ${out}.`;
    }
    if (kind === "haimau") {
      return `Xâu màu là ${raw}. Xét từng đoạn liền nhau và chỉ đếm đoạn có đúng hai chữ khác nhau.`;
    }
    if (kind === "vong") {
      const ps = raw.split(/\s+/).map(Number);
      return `Có ${ps[0]} bạn đứng vòng, mỗi lượt đếm ${ps[1]} bạn còn lại rồi bạn đó rời vòng, cho đến khi còn một bạn.`;
    }
    if (kind === "clocknext" || kind === "clockprev" || kind === "clockadd" || kind === "clocksplit" || kind === "clock1") {
      const ps = raw.split(/\s+/);
      if (kind === "clocksplit") return `Đổi ${ps[0]} phút: cứ 60 phút thành một giờ, phần dư là phút.`;
      if (kind === "clockadd") return `Mốc ${ps[0]} giờ ${ps[1]} phút, cộng thêm ${ps[2]} phút, rồi đổi lại giờ và phút trong cùng một ngày.`;
      if (kind === "clocknext") return `Từ ${ps[0]} giờ ${ps[1]} phút, đi thêm đúng một phút. Nếu phút thành 60 thì sang giờ sau.`;
      if (kind === "clockprev") return `Từ ${ps[0]} giờ ${ps[1]} phút, lùi đúng một phút. Nếu phút đang là 0 thì lùi sang giờ trước.`;
      return `Đồng hồ chỉ ${ps[0]} giờ ${ps[1]} phút. Tính đúng quy tắc của đề với hai số này.`;
    }
    if (kind === "dates") {
      const ps = raw.split(/\s+/);
      return `Mốc đầu là ngày ${ps[0]} tháng ${ps[1]}, mốc sau là ngày ${ps[2]} tháng ${ps[3]}. Đổi cả hai ra số thứ tự trong năm không nhuận rồi so.`;
    }
    if (kind === "arrsum" || kind === "arrmax" || kind === "arrmin" || kind === "arr" || kind === "arrk") {
      const head = lines[0] || "";
      const row = lines[1] || "";
      const xs = row.split(/\s+/).filter(Boolean);
      const verb = kind === "arrsum" ? `Cộng ${xs.join(" + ")}` : kind === "arrmax" ? "Chọn số lớn nhất trong dãy" : kind === "arrmin" ? "Chọn số nhỏ nhất trong dãy" : "Duyệt dãy từ trái sang phải theo quy tắc của đề";
      if (xs.length && xs.length <= 10 && kind !== "arr" && kind !== "arrk") return `Dãy là ${xs.join(", ")}. ${verb}.`;
      if (xs.length) return `Dòng đầu là ${head}. Dãy có ${xs.length} số, bắt đầu bằng ${xs[0]} và kết thúc bằng ${xs[xs.length - 1]}. ${kind === "arr" || kind === "arrk" ? "Làm lần lượt từng số theo quy tắc của đề." : verb + "."}`;
      return `Dữ liệu dãy là ${head}. Làm lần lượt theo quy tắc của đề.`;
    }
    if (kind === "digits" || kind === "nn") {
      const n = lines[0] || raw;
      return `Số đưa vào là ${n}. Tách hoặc tính từng bước với đúng số này, không đổi sang số khác.`;
    }
    if (kind === "ab" || kind === "abc") {
      const ps = raw.split(/\s+/);
      return `Các số trên dòng là ${ps.join(", ")}. Làm lần lượt từng phép theo quy tắc của đề.`;
    }
    if (kind === "strx") {
      const shown = lines[lines.length - 1] || raw;
      return `Xâu cần xét là "${shown}". Đi từ trái sang phải, áp dụng đúng điều kiện của đề.`;
    }
    if (kind === "mat") {
      return `Bảng bắt đầu bằng dòng ${lines[0] || ""}. Duyệt từng ô theo thứ tự dòng rồi cột.`;
    }
  } catch {
    return "Tính từng bước theo đúng số đã cho trong ví dụ.";
  }
  const shown = raw.replace(/\n/g, " ");
  return `Lấy đúng các số ${shown}. Tính từng bước theo quy tắc của đề, không bỏ số nào.`;
}


const WALK: Record<string, string> = {
  "tong-1-n": "sum1",
  "tong-chan-den-n": "evens",
  "bi-van-le": "odds",
  "tong-binh-phuong": "sq",
  "tong-lap-phuong": "cube",
  "giai-thua": "fact",
  "uoc-chung-lon": "gcd",
  "boi-chung-nho": "lcm",
  "la-so-nguyen-to": "nn",
  "dem-nguyen-to-den-n": "nn",
  "nguyen-to-thu-n": "nn",
  "tong-nguyen-to-den-n": "nn",
  "uoc-nt-lon-nhat": "nn",
  "uoc-nt-nho-nhat": "nn",
  "dem-thua-so-lap": "nn",
  "dem-thua-so-khac-nhau": "nn",
  "la-so-chinh-phuong": "nn",
  "la-luy-thua-cua-hai": "nn",
  "so-lan-chia-het-cho-hai": "nn",
  "can-bac-hai-nguyen": "nn",
  "tong-cac-chu-so": "nn",
  "dem-so-chu-so": "digits",
  "chu-so-lon-nhat": "digits",
  "chu-so-nho-nhat": "digits",
  "tich-chu-so-khac-0": "digits",
  "so-dao-chieu": "digits",
  "so-doc-xuoi-nguoc": "digits",
  "dem-chu-so-chan": "digits",
  "chu-so-ben-trai": "digits",
  "chu-so-hang-don-vi": "nn",
  "lech-hai-nua": "lech",
  "den-long-trung-thu": "den",
  "so-bao-danh": "sbd",
  "chia-cam": "cam",
  "chu-so-day-lien": "lien",
  "tong-boi-3-hoac-5": "nn",
  "buoc-collatz": "nn",
  "tong-uoc": "nn",
  "tong-uoc-thuc-su": "nn",
  "so-hoan-hao": "nn",
  "phi-euler": "nn",
  "so-khong-cuoi": "nn",
  "xor-tu-1-den-n": "nn",
  "so-bit-mot": "nn",
  "do-dai-nhi-phan": "nn",
  "tong-chu-so-binh": "nn",
  "tong-chu-so-lap": "nn",
  "so-lan-nhan-chu-so": "nn",
  "so-hanh-phuc": "nn",
  "so-chia-het-tong-chu": "digits",
  "so-tu-hinh": "digits",
  "la-lap-phuong": "nn",
  "fibonacci-thu-n": "nn",
  "tong-fibonacci": "nn",
  "to-hop": "ab",
  "so-catalan": "nn",
  "so-xep-lech": "nn",
  "chu-so-trang-sach": "nn",
  "ga-va-cho": "ab",
  "thuong-nguyen": "ab",
  "so-du": "ab",
  "luy-thua-nho": "ab",
  "chu-so-cuoi-luy-thua": "ab",
  "phut-trong-ngay": "clock1",
  "giay-trong-ngay": "clock1",
  "muon-gio-chao-co": "clock1",
  "phut-toi-gio-sau": "clock1",
  "buoi-chieu": "clock1",
  "tong-chu-so-dong-ho": "clock1",
  "phut-ke-tiep": "clocknext",
  "phut-lien-truoc": "clockprev",
  "cong-phut-trong-ngay": "clockadd",
  "gio-phut-tu-phut": "clocksplit",
  "dem-o-lai": "dates",
  "ngay-ca-hai-dau": "dates",
  "ngay-thu-trong-nam": "dates",
  "ngay-con-trong-nam": "dates",
  "cung-mot-thang": "dates",
  "so-thang-di-qua": "dates",
  "thang-ba-muoi-mot": "dates",
  "thu-cua-ngay": "abc",
  "so-tiet-giua-hai-gio": "gen",
  "tien-thua": "ab",
  "tong-ba-mon": "abc",
  "giam-gia-co-tran": "abc",
  "tien-thue": "ab",
  "lam-tron-nghin": "nn",
  "doi-km-ra-met": "ab",
  "dien-tich-san": "ab",
  "chu-vi-san": "ab",
  "the-tich-hop": "abc",
  "dien-tich-manh-vuon": "ab",
  "chu-vi-tam-giac": "abc",
  "trung-binh-hai-ban": "ab",
  "trung-binh-ba-ban": "abc",
  "mon-cao-nhat": "abc",
  "mon-thap-nhat": "abc",
  "lech-ba-mon": "abc",
  "diem-o-giua": "abc",
  "so-mon-dat": "abc",
  "ngay-cua-thang": "nn",
  "quy-cua-thang": "nn",
  "dien-hinh-vuong": "nn",
  "the-tich-khoi": "nn",
  "chu-vi-hinh-vuong": "nn",
  "vien-gach-san": "ab",
  "o-giua-san": "ab",
  "ngay-doc-xong": "ab",
  "thung-son": "abc",
  "so-vien-gach-lat": "abc",
  "lich-truc-nhat": "ab",
  "mua-hai-loai": "abc",
  "du-tien-mua": "ab",
  "du-cho-ngoi": "abc",
  "thieu-cho-ngoi": "abc",
  "diem-cong-toi-da": "ab",
  "phan-tram-dat": "ab",
  "chenh-hai-ban": "ab",
  "ai-cao-hon": "ab",
  "tien-ve-xe": "ab",
  "gia-cuoc-taxi": "nn",
  "giam-khi-mua-nhieu": "ab",
  "tien-phat-sach": "nn",
  "nen-thong-nhau": "ab",
  "ech-len-gieng": "abc",
  "so-coc-hang-rao": "ab",
  "so-nhat-cat": "ab",
  "tong-day-so": "arrsum",
  "so-lon-nhat-day": "arrmax",
  "so-nho-nhat-day": "arrmin",
  "dem-so-chan-day": "arr",
  "tong-so-chan-day": "arr",
  "hieu-lon-nho": "arrmax",
  "day-tang-chat": "arr",
  "dem-cap-tang-ke": "arrsum",
  "dem-cap-giam-ke": "arrsum",
  "dem-cap-bang-ke": "arrsum",
  "doan-bang-dai-nhat": "arr",
  "dem-doan-bang": "arr",
  "tong-lech-ke": "arr",
  "loi-ban-ve": "arr",
  "ky-luc-cao": "arr",
  "co-so-trung": "arr",
  "dem-so-khac-nhau": "arr",
  "gia-tri-xuat-hien-nhieu": "arr",
  "so-lan-nhieu-nhat": "arr",
  "tong-binh-moi-so": "arr",
  "tich-khac-khong": "arr",
  "vi-tri-dau-tien": "arrk",
  "vi-tri-cuoi-cung": "arrk",
  "phan-tu-thu-k": "arrk",
  "dem-lon-hon-k": "arrk",
  "dem-bang-k": "arrk",
  "dem-chia-het-k": "arrk",
  "so-lon-thu-hai": "arr",
  "so-nho-thu-hai": "arr",
  "tong-hai-so-lon": "arr",
  "tich-hai-so-lon": "arr",
  "tong-vi-tri-le": "arr",
  "trung-binh-nguyen-day": "arrsum",
  "dem-bang-so-lon": "arrmax",
  "tong-bo-so-lon": "arrsum",
  "khoang-cach-hai-dau": "arrmax",
  "day-doi-xung": "arr",
  "tong-doan-trai-phai": "arrsum",
  "lon-nhat-doan": "gen",
  "diem-can-bang": "arrsum",
  "so-cap-nghich": "arr",
  "day-con-dai-nhat": "arr",
  "cap-co-tong-k": "arrk",
  "doan-con-tong-k": "arrk",
  "doan-dai-khong-vuot": "arrk",
  "cua-so-tong-lon": "arrsum",
  "cua-so-tong-nho": "arrsum",
  "vi-tri-tien-to-dat-k": "arrk",
  "uoc-chung-ca-day": "arr",
  "uoc-ke-lon-nhat": "arr",
  "dem-nguyen-to-day": "arr",
  "so-thieu-nho-nhat": "arr",
  "khong-lay-hai-o-lien": "arr",
  "dem-dinh-nho": "arr",
  "dem-day-nho": "arr",
  "tong-dinh": "arr",
  "la-doi-nui": "arr",
  "tong-ke-lon-nhat": "arr",
  "tong-ke-nho-nhat": "arr",
  "trong-so-vi-tri": "arr",
  "dem-cap-bang-xa": "arr",
  "so-dau-khac-so-cuoi": "arr",
  "tong-bo-hai-dau": "arrsum",
  "dem-so-0": "arr",
  "dem-so-duong": "arr",
  "tong-sau-k-so": "arrsum",
  "lon-nhat-sau-vi-tri": "arrk",
  "do-dai-xau": "strx",
  "dem-nguyen-am": "strx",
  "dem-phu-am": "strx",
  "dem-dau-cach": "strx",
  "dem-so-tu": "strx",
  "tu-dai-nhat": "strx",
  "tu-ngan-nhat": "strx",
  "xau-doi-xung": "strx",
  "dem-chu-khac-nhau-xau": "strx",
  "tan-suat-lon-nhat": "strx",
  "bat-dau-nguyen-am": "strx",
  "dem-cum-ab": "strx",
  "dem-giong-ke-xau": "strx",
  "doan-tang-chu": "strx",
  "doan-giong-chu": "strx",
  "dem-doan-chu": "strx",
  "xau-khong-giam": "strx",
  "xau-khong-tang": "strx",
  "sua-ve-chu-dau": "strx",
  "khoang-cach-chu": "strx",
  "vi-tri-chu-dau": "strx",
  "vi-tri-chu-cuoi": "strx",
  "dem-chu-cho-truoc": "strx",
  "doan-co-hai-mau": "haimau",
  "dem-doan-doi-xung-xau": "strx",
  "mot-loai-chu": "strx",
  "do-dai-nen-chu": "strx",
  "khong-trung-ke": "strx",
  "dem-ba-chu-giong": "strx",
  "cua-so-ba-khac": "strx",
  "cua-so-k-khac": "strx",
  "chu-con-thieu": "strx",
  "tu-mo-nguyen-am": "strx",
  "do-dai-tu-thu-k": "strx",
  "tong-vi-tri-nguyen-am": "strx",
  "lech-nguyen-am": "strx",
  "dem-chuyen-am": "strx",
  "ghep-thanh-doi-xung": "strx",
  "chu-xuat-hien-mot-lan": "strx",
  "chu-chan-lan": "strx",
  "cap-chu-giong": "strx",
  "lech-tan-suat": "strx",
  "chu-dau-bang-cuoi": "strx",
  "tu-chan-chu": "strx",
  "tu-doi-xung": "strx",
  "vi-tri-am-dau": "strx",
  "dem-cum-nguyen-am": "strx",
  "ma-chu-dau": "strx",
  "vi-tri-chu-lap": "strx",
  "ma-chu-lon": "strx",
  "ma-chu-nho": "strx",
  "tong-ma-chu": "strx",
  "dem-chu-sau-m": "strx",
  "dem-buoc-dung-mot": "strx",
  "buoc-chu-lon": "strx",
  "tong-buoc-chu": "strx",
  "bo-ba-tang-chu": "strx",
  "bo-ba-gap-lai": "strx",
  "chi-so-chu-nho": "strx",
  "cap-guong-chu": "strx",
  "tien-to-doi-xung": "strx",
  "phu-am-giua-hai-am": "strx",
  "dem-chu-a-dau-tu": "strx",
  "so-chu-khac-chu-dau": "strx",
  "dem-lap-phuong": "nn",
  "dem-so-tam-giac": "nn",
  "dem-so-nam-giac": "nn",
  "dem-boi-3-hoac-5": "nn",
  "tong-tu-l-den-r": "gen",
  "dem-chinh-phuong-doan": "gen",
  "so-cach-gom-tien": "nn",
  "so-doi-xung-k-chu": "nn",
  "dem-so-uoc": "nn",
  "dem-uoc-le": "nn",
  "bac-mu-lon": "nn",
  "dem-cap-tong-chan": "nn",
  "dem-cap-tong-le": "nn",
  "dem-bo-ba-chia-ba": "nn",
  "nghiem-ba-so": "nn",
  "mu-trong-giai-thua": "ab",
  "dem-khong-lap-chu": "nn",
  "dem-toan-chu-chan": "nn",
  "dem-chu-tang": "nn",
  "dem-hanh-phuc-den": "nn",
  "dem-fibonacci-khong-vuot": "nn",
  "dem-chinh-phuong-chan": "nn",
  "dem-uoc-chinh-phuong": "nn",
  "dem-hoan-hao-den": "nn",
  "dem-so-thieu": "nn",
  "dem-so-du-thua": "nn",
  "tong-phi-den-n": "nn",
  "dem-cap-nguyen-to-cung": "nn",
  "dem-doi-xung-den-n": "nn",
  "dem-bat-dau-bang-1": "nn",
  "dem-ket-thuc-bang-1": "nn",
  "dem-chu-so-1": "nn",
  "dem-chia-ba-du-mot": "nn",
  "tong-chia-ba-du-mot": "nn",
  "cach-buoc-mot-hai-ba": "nn",
  "so-phan-tich": "nn",
  "dem-dung-ba-uoc": "nn",
  "dem-cap-pitago": "nn",
  "dem-tong-hai-binh": "nn",
  "dem-tu-hinh-den": "nn",
  "dem-xen-ke-chan-le": "nn",
  "dem-chu-so-bang-nhau": "nn",
  "dem-tang-dung-mot": "nn",
  "tong-lap-phuong-nho": "nn",
  "cap-nguyen-to-sinh-doi": "nn",
  "dem-tong-chu-chan": "nn",
  "dem-so-co-chu-0": "nn",
  "so-chu-nhat": "ab",
  "so-k-chu-chia-ba": "nn",
  "so-k-chu-chia-chin": "nn",
  "dem-bit-chan": "nn",
  "dem-lon-hon-so-dao": "nn",
  "dem-chia-het-chu-cuoi": "nn",
  "dem-harshad-den": "nn",
  "tong-so-luong-uoc": "nn",
  "dem-so-fib-chan": "nn",
  "tong-fib-chan": "nn",
  "dem-buoc-cong-chu": "nn",
  "dem-cach-lat-dong": "nn",
  "dem-mu-hai-den": "nn",
  "ban-cuoi-vong-tron": "vong",
  "thap-ha-noi": "nn",
  "tro-lay-mot-hai": "nn",
  "thoi-gian-cho": "arr",
  "giu-vi-tri-chan": "nn",
  "robot-trai-phai": "strx",
  "robot-bon-phia": "strx",
  "thang-may": "arr",
  "xe-buyt-xuong": "arr",
  "so-lan-xao-faro": "nn",
  "bot-chinh-phuong": "nn",
  "xor-ca-day": "arr",
  "den-luot-thu-k": "arrsum",
  "so-lan-doi-chon": "arr",
  "so-luot-noi-bot": "arr",
  "mot-luot-noi-bot": "arr",
  "kien-gan-dau": "ab",
  "hai-kien-roi": "abc",
  "rot-nuoc-hai-binh": "abc",
  "ma-den-goc": "nn",
  "virus-nhan-doi": "ab",
  "xe-it-buoc": "gen",
  "tuong-it-buoc": "gen",
  "hau-it-buoc": "gen",
  "ma-mot-nuoc": "gen",
  "xuc-xac-nhieu-con": "ab",
  "hai-xuc-xac": "nn",
  "oan-tu-ti-cap": "strx",
  "suc-chua-phong": "strx",
  "ai-ve-truoc": "abc",
  "chu-so-cuoi-bieu-thuc": "abc",
  "cham-boi-muoi": "arr",
  "dinh-collatz": "nn",
  "bot-uoc-rieng": "nn",
  "la-bai-cuoi": "nn",
  "so-vong-loai-chan": "nn",
  "nhay-dung-o": "arr",
  "nuoc-mua-trong-o": "arr",
  "do-sau-ngoac": "strx",
  "them-ngoac-can": "strx",
  "giam-dan-mot-nua": "nn",
  "dao-cum-k": "arrk",
  "may-mua-duoc": "arrk",
  "pin-lam-viec": "arrk",
  "den-xanh-do": "abc",
  "bong-nay-nua": "nn",
  "lech-khoi-goc": "strx",
  "ghep-cap-ke": "arr",
  "chia-bai-vong": "arrk",
  "so-hang-tam-giac": "nn",
  "ve-goc-phong": "strx",
  "buoc-da-qua-k": "arrk",
  "boc-den-du-k": "arrk",
  "xoay-trai-lay-dau": "arrk",
  "xoay-phai-lay-dau": "arrk",
  "hai-nguoi-chay": "abc",
  "dem-lan-lay-ra": "strx",
  "dat-n-bang-cong-nhan": "ab",
  "doi-huong-di": "strx",
  "diem-nhan-doi": "strx",
  "giam-theo-235": "nn",
  "nguoi-dau-sau-k": "ab",
  "doi-tien-viet": "nn",
  "doi-xu-mot-nam": "nn",
  "doi-xu-bon-ba-mot": "nn",
  "sua-so-sau": "digits",
  "tich-be-ba": "nn",
  "chon-viec-ket-thuc-som": "gen",
  "chon-luc-bat-dau-som": "gen",
  "cap-doan-giao": "gen",
  "san-tau-it-nhat": "gen",
  "mot-viec-mot-ngay": "gen",
  "do-dai-doan-gop": "gen",
  "so-cum-doan": "gen",
  "chia-banh-cho-ban": "gen",
  "chuot-tim-lo": "gen",
  "viec-loi-nhat": "gen",
  "hai-thanh-pho": "gen",
  "tram-xang-mot-vong": "gen",
  "thuyen-cho-it-nhat": "arrk",
  "ke-sach-theo-thu-tu": "arrk",
  "xep-thung-giam-dan": "arrk",
  "thung-cho-rong-nhat": "arrk",
  "ghep-que-go": "arr",
  "cho-viec-ngan-nhat": "arr",
  "viec-xong-truoc-han": "arrk",
  "hai-nhom-lech-nhau": "arr",
  "chia-luot-lon-nho": "arr",
  "tong-k-so-lon": "arrk",
  "tong-xen-ke": "arr",
  "mua-hai-tang-mot": "arr",
  "giam-gia-k-mon": "arrk",
  "cap-tong-khong-vuot": "arrk",
  "cap-tong-sat-k": "arrk",
  "cap-hieu-khong-vuot": "arrk",
  "cua-so-phu-diem": "arrk",
  "nhom-diem-gan-nhau": "arrk",
  "bo-den-du-tong": "arrsum",
  "do-trai-k-so-nho": "arrk",
  "tong-lech-tung-cap": "arr",
  "cap-hai-dau-lon": "arr",
  "nuot-da-nho": "arrk",
  "tong-lech-trung-vi": "arr",
  "diem-hop-giua": "arr",
  "bu-len-so-lon": "arrmax",
  "bu-den-boi": "arrk",
  "lai-mua-ban": "arr",
  "chia-keo-theo-diem": "arr",
  "tang-de-khac-nhau": "arr",
  "chu-vi-tam-giac-lon": "arr",
  "lay-o-hai-dau": "arrk",
  "bot-de-con-mot-nua": "arr",
  "ghep-so-lon-nhat": "arr",
  "ghep-so-be-nhat": "arr",
  "xoa-chu-so-cho-lon": "strx",
  "nhay-it-buoc-nhat": "arr",
  "k-chuyen-som-nhat": "arrmin",
  "chia-doan-k-phan": "arrsum",
  "tui-the-bai": "arrk",
  "may-chiu-tai-it": "arrk",
  "nhay-tram-xa-nhat": "arrk",
  "lech-phut-nho-nhat": "arr",
  "xep-chu-cach-nhau": "strx",
  "doi-cho-de-xep": "arr",
  "cap-cung-tinh-chan": "arr",
  "dem-o-duong": "mat",
  "dem-o-so-khong": "mat",
  "tong-moi-o": "mat",
  "o-to-nhat": "mat",
  "o-be-nhat": "mat",
  "dem-o-chan-tren-bang": "mat",
  "tong-dong-dau": "mat",
  "tong-cot-mot": "mat",
  "dem-cap-bang-ngang": "mat",
  "dem-cap-bang-doc": "mat",
  "khoang-manhattan": "gen",
  "so-lop-vien": "gen",
  "o-giua-khi-le": "gen",
  "quan-xe-chieu": "abc",
  "vi-tri-ghe-hang": "abc",
  "tong-vien-bang": "mat",
  "tong-cheo-xuoi": "mat",
  "tong-cheo-nguoc": "mat",
  "lech-hai-cheo": "mat",
  "tong-phia-tren": "mat",
  "tong-phia-duoi": "mat",
  "dem-dong-tang": "mat",
  "dem-cot-tang": "mat",
  "dem-dong-doi-xung": "mat",
  "tong-bon-goc-bang": "mat",
  "dem-duong-tren-vien": "mat",
  "vi-tri-o-to": "mat",
  "dem-o-bang-to": "mat",
  "hieu-o-to-be": "mat",
  "tong-tru-o-to": "mat",
  "dem-dong-deu": "mat",
  "so-o-vuong-con": "gen",
  "quan-vua-chieu": "abc",
  "nuoc-nhay-cua-ma": "abc",
  "quan-tuong-chieu": "abc",
  "buoc-di-cua-vua": "gen",
  "so-duong-di-xuong": "gen",
  "so-o-lech-mau": "mat",
  "dem-dong-co-so-0": "mat",
  "vung-nghe-loa": "loa",
  "tong-ghe-mot-cot": "ghe",
  "vung-di-bo": "nn",
  "so-hinh-chu-nhat-con": "gen",
  "o-mau-den": "gen",
  "duong-nho-nhat": "mat",
  "duong-lon-nhat": "mat",
  "so-manh-dat": "mat",
  "chu-vi-manh-dat": "mat",
  "ly-gio-cat": "mat",
  "quan-hau-chieu": "abc",
  "o-yen-ngua": "mat",
  "dem-dong-giong-het": "mat",
  "dem-cot-giong-het": "mat",
  "bang-doi-xung-cheo": "mat",
  "ba-o-ngang": "mat",
  "ba-o-doc": "mat",
  "o-nhin-tu-trai": "mat",
  "tich-o-duong": "mat",
  "dem-o-cuc-dai": "mat",
  "dong-toan-duong": "mat",
  "tong-hai-duong-cheo": "mat",
  "dem-cot-toan-0": "mat",
  "dem-cot-co-duong": "mat",
  "tong-chu-dau-cuoi": "digits",
  "tong-vuot-truoc": "arr",
  "vi-tri-bat-giam": "arr",
  "dem-xuat-hien-mot": "arr",
  "dem-doi-huong": "arr",
  "so-cum-lien": "strx",
  "doan-khac-dai": "strx",
  "tu-chu-kep": "strx",
  "tong-chu-chan-n": "nn",
  "dem-chu-khac-n": "digits",
  "uoc-le-lon": "nn",
  "chenh-chu-ke": "nn",
  "so-lon-khong-lap": "nn",
  "chu-so-nhieu": "digits",
  "tong-chu-vi-le": "digits",
  "den-nhay-luot": "ab",
  "so-ngay-doc-them": "ab",
  "so-cap-cung-gia": "arr",
  "lon-nhat-cheo": "mat",
};

const RULE: Record<string, string> = {
  "tong-1-n": "Ở hội trường, hàng ghế được ghi số từ 1 đến n. Cần cộng số ghế của mọi hàng trong dãy đó.",
  "tong-chan-den-n": "Hộp bút được đánh số từ 1 đến n. Chỉ cộng các số chẵn. Nếu n lẻ thì số chẵn lớn nhất là n trừ 1. Nếu không có số chẵn thì kết quả là 0.",
  "bi-van-le": "Bạn Bi chơi bắn bi. Ván 1 được 1 điểm, ván 3 được 3 điểm, ván 5 được 5 điểm. Chỉ cộng các ván lẻ không vượt quá n. Mọi điểm đều không âm.",
  "tong-binh-phuong": "Bình phương của một số là số đó nhân với chính nó. Cần cộng 1² + 2² + … + n².",
  "tong-lap-phuong": "Lập phương của một số là số đó nhân ba lần.",
  "giai-thua": "Có n bạn xếp thành một hàng dọc. Với n bằng 1 thì có đúng 1 cách.",
  "uoc-chung-lon": "Có a viên kẹo và b cái túi. Ước chung là số chia hết cả hai số. Cần tìm ước chung lớn nhất. Nếu một số là 0 thì kết quả là số còn lại.",
  "boi-chung-nho": "Tiết học của tổ một lặp lại sau a ngày, tổ hai sau b ngày. Bội chung nhỏ nhất là ngày sớm nhất cả hai cùng có tiết. Nếu a hoặc b bằng 0 thì kết quả là 0.",
  "la-so-nguyen-to": "Số nguyên tố lớn hơn 1 và chỉ chia hết cho 1 cùng chính nó. In 1 nếu n là số nguyên tố, in 0 nếu không.",
  "dem-nguyen-to-den-n": "Đếm các số nguyên tố từ 2 đến n. Số 1 không được tính là số nguyên tố.",
  "nguyen-to-thu-n": "Số nguyên tố đầu tiên là 2, rồi đến 3, 5, 7. Cần tìm số đứng ở vị trí n trong dãy đó.",
  "tong-nguyen-to-den-n": "Cộng mọi số nguyên tố không vượt quá n. Nếu không có số nào thì kết quả là 0.",
  "uoc-nt-lon-nhat": "Tìm ước nguyên tố lớn nhất của n. Với n bằng 1 thì in 1 vì 1 không có ước nguyên tố.",
  "uoc-nt-nho-nhat": "Tìm số nguyên tố nhỏ nhất chia hết n. Nếu n bằng 1 thì in 1.",
  "dem-thua-so-lap": "Phân tích n thành tích các số nguyên tố và đếm đủ số lần. Số 12 bằng 2 nhân 2 nhân 3 nên đếm được 3. Số 1 đếm được 0.",
  "dem-thua-so-khac-nhau": "Trong phân tích nguyên tố của n, mỗi số nguyên tố chỉ đếm một lần. Số 12 có hai thừa số khác nhau là 2 và 3. Số 1 đếm được 0.",
  "la-so-chinh-phuong": "Số chính phương là bình phương của một số tự nhiên. In 1 nếu n là số chính phương, in 0 nếu không.",
  "la-luy-thua-cua-hai": "Các số 1, 2, 4, 8, 16 là lũy thừa của 2. In 1 nếu n thuộc dãy này, in 0 nếu không.",
  "so-lan-chia-het-cho-hai": "Đếm n chia cho 2 được bao nhiêu lần mà vẫn ra số nguyên. Số lẻ thì kết quả là 0.",
  "can-bac-hai-nguyen": "Tìm số tự nhiên lớn nhất có bình phương không vượt quá n.",
  "tong-cac-chu-so": "Tách từng chữ số của n rồi cộng lại. Ví dụ số 205 có tổng chữ số bằng 7.",
  "dem-so-chu-so": "Đếm n viết ở dạng thập phân có bao nhiêu chữ số.",
  "chu-so-lon-nhat": "Trong các chữ số của n, chọn chữ số có giá trị lớn nhất.",
  "chu-so-nho-nhat": "Trong các chữ số của n, chọn chữ số có giá trị nhỏ nhất.",
  "tich-chu-so-khac-0": "Nhân các chữ số khác 0 của n. Chữ số 0 được bỏ qua nên không làm tích bằng 0.",
  "so-dao-chieu": "Viết các chữ số của n từ phải sang trái. Chữ số 0 đứng đầu của số đảo không được in, nên 100 đảo thành 1.",
  "so-doc-xuoi-nguoc": "Số đọc xuôi ngược khi viết từ trái sang phải giống viết từ phải sang trái. In 1 nếu đúng, in 0 nếu không.",
  "dem-chu-so-chan": "Chữ số chẵn là 0, 2, 4, 6 và 8. Đếm trong n có bao nhiêu chữ số chẵn.",
  "chu-so-ben-trai": "Chữ số bên trái là chữ số đầu tiên khi viết n.",
  "chu-so-hang-don-vi": "Chữ số hàng đơn vị là chữ số cuối cùng của n.",
  "lech-hai-nua": "Cắt dãy chữ số thành nửa trái và nửa phải, mỗi nửa dài bằng phần nguyên của số chữ số chia 2. Nếu số chữ số lẻ thì chữ số giữa không tính. Độ lệch là tổng lớn hơn trừ tổng nhỏ hơn.",
  "den-long-trung-thu": "Ban đầu có a chiếc đèn, a từ 2 đến 9. Sau mỗi đêm số đèn nhân với c, c cũng từ 2 đến 9. Chỉ cần chữ số hàng đơn vị sau đúng n đêm.",
  "so-bao-danh": "Hội khỏe chỉ phát số báo danh tận cùng bằng 1, 3, 7 hoặc 9. Dãy đó là 1, 3, 7, 9, 11, 13, 17, 19 và tiếp tục. Mỗi chục có đúng bốn số.",
  "chia-cam": "Có n quả cam. Nhóm bạn có từ 2 đến 9 người, mỗi người nhận số cam bằng nhau và không bẻ quả nào. Chọn nhóm đông nhất chia được. Nếu không nhóm nào chia được thì in 0.",
  "chu-so-day-lien": "Viết liền các số 123456789101112 mà không có dấu cách. Cần chữ số đứng ở vị trí n, tính từ 1.",
  "tong-boi-3-hoac-5": "Cộng mọi số từ 1 đến n chia hết cho 3 hoặc cho 5. Số chia hết cho cả 15 chỉ được cộng một lần.",
  "buoc-collatz": "Nếu số đang chẵn thì chia 2. Nếu số đang lẻ và lớn hơn 1 thì lấy 3 nhân số đó rồi cộng 1. Đếm số bước cho đến khi được 1. Nếu n đã là 1 thì kết quả là 0.",
  "tong-uoc": "Cộng mọi ước dương của n, kể cả 1 và chính n.",
  "tong-uoc-thuc-su": "Ước thực sự của n là ước dương nhỏ hơn n. Cộng các ước đó. Số 1 không có ước thực sự nên kết quả là 0.",
  "so-hoan-hao": "Số hoàn hảo bằng tổng các ước thực sự của nó. In 1 nếu n hoàn hảo, in 0 nếu không. Số 1 không phải số hoàn hảo.",
  "phi-euler": "Đếm các số từ 1 đến n mà ước chung lớn nhất với n bằng 1. Với n bằng 1 thì kết quả là 1.",
  "so-khong-cuoi": "Đếm chữ số 0 ở cuối của n giai thừa. Chỉ đếm số 0 liền nhau ở hàng cuối, không đếm số 0 ở giữa.",
  "xor-tu-1-den-n": "Xor là phép cộng nhị phân không nhớ. Cần xor của mọi số từ 1 đến n. Kết quả luôn là số tự nhiên.",
  "so-bit-mot": "Viết n ở hệ nhị phân rồi đếm có bao nhiêu chữ số 1.",
  "do-dai-nhi-phan": "Đếm n viết ở hệ nhị phân có bao nhiêu chữ số. Số 1 viết là 1 nên có độ dài 1.",
  "tong-chu-so-binh": "Lấy n nhân với chính nó, rồi cộng các chữ số của tích đó.",
  "tong-chu-so-lap": "Cộng chữ số của n. Nếu tổng vẫn còn hai chữ số trở lên thì cộng tiếp. Lặp đến khi còn một chữ số.",
  "so-lan-nhan-chu-so": "Nhân các chữ số của n. Nếu tích vẫn còn hai chữ số thì nhân tiếp. Đếm số lần nhân cho đến khi còn một chữ số. Số đã có một chữ số thì đếm 0.",
  "so-hanh-phuc": "Thay n bằng tổng bình phương các chữ số. Lặp lại nhiều lần. In 1 nếu đến được 1, in 0 nếu rơi vào vòng lặp khác.",
  "so-chia-het-tong-chu": "Cộng các chữ số của n. In 1 nếu n chia hết cho tổng đó, in 0 nếu không.",
  "so-tu-hinh": "N là số tự hình nếu n nhân n kết thúc bằng chính n. In 1 nếu đúng, in 0 nếu không.",
  "la-lap-phuong": "Số lập phương là tích của một số tự nhiên nhân ba lần. In 1 nếu n là lập phương, in 0 nếu không.",
  "fibonacci-thu-n": "Dãy Fibonacci bắt đầu F1 bằng 1, F2 bằng 1. Mỗi số sau bằng tổng hai số liền trước. Cần số thứ n.",
  "tong-fibonacci": "Cộng n số Fibonacci đầu tiên. F1 và F2 đều bằng 1.",
  "to-hop": "Cần số cách chọn b phần tử từ a phần tử, không kể thứ tự. Nếu b lớn hơn a thì không có cách nào và in 0. Chọn 0 phần tử thì có 1 cách.",
  "so-catalan": "Số Catalan thứ nhất và thứ hai đều bằng 1, thứ ba bằng 2, thứ tư bằng 5. Với n lớn hơn 1, lấy tổ hợp chập n trừ 1 của 2n trừ 2 rồi chia cho n.",
  "so-xep-lech": "Xếp n phong bì sao cho không phong nào nằm đúng vị trí của nó. Đếm số cách. Với n bằng 1 thì không có cách nào và in 0.",
  "chu-so-trang-sach": "Quyển sách đánh số trang từ 1 đến n. Đếm tổng số chữ số đã dùng để viết các số trang đó.",
  "ga-va-cho": "Có a con gồm gà và chó. Đếm được b chân. Gà có 2 chân, chó có 4 chân. In số con gà nếu tìm được, còn không hợp lệ thì in 0.",
  "thuong-nguyen": "Chia a cho b và chỉ lấy phần nguyên. Nếu b bằng 0 thì in 0 vì không chia được.",
  "so-du": "Chia a cho b và lấy số dư. Nếu b bằng 0 thì in 0.",
  "luy-thua-nho": "Tính a mũ b, với a và b không quá 12. Quy ước mọi số mũ 0 đều bằng 1, kể cả 0 mũ 0.",
  "chu-so-cuoi-luy-thua": "Tính chữ số hàng đơn vị của a mũ b. Mọi số mũ 0 có chữ số cuối là 1.",
  "phut-trong-ngay": "Đồng hồ ở cổng trường chỉ giờ h và phút m. Tính số phút đã trôi từ lúc 0 giờ.",
  "giay-trong-ngay": "Cô Mai tính số giây từ lúc 0 giờ đến giờ h phút m. Mỗi phút có 60 giây.",
  "muon-gio-chao-co": "Chào cờ bắt đầu lúc 7 giờ. Bạn đến lúc h giờ m phút. Tính số phút đến muộn. Nếu đến đúng hoặc sớm thì in 0.",
  "phut-toi-gio-sau": "Kim phút đang ở m. Tính số phút nữa thì sang đúng giờ tiếp theo. Nếu đang đúng giờ thì kết quả là 0.",
  "buoi-chieu": "Buổi chiều được tính từ 12 giờ trở đi. In 1 nếu giờ h thuộc buổi chiều, in 0 nếu còn buổi sáng.",
  "tong-chu-so-dong-ho": "Tách các chữ số của giờ và của phút rồi cộng lại. Giờ 7 viết là 0 và 7.",
  "phut-ke-tiep": "Bấm đồng hồ thêm một phút. Nếu phút đang là 59 thì sang giờ sau và phút về 0. Qua 23 giờ thì về 0 giờ.",
  "phut-lien-truoc": "Lùi đồng hồ một phút. Nếu phút đang là 0 thì lùi một giờ và phút thành 59. Nếu đang 0 giờ 0 phút thì về 23 giờ 59 phút.",
  "cong-phut-trong-ngay": "Lấy giờ h phút m rồi cộng thêm k phút. Nếu qua nửa đêm thì chỉ giữ giờ trong cùng một ngày, từ 0 đến 23.",
  "gio-phut-tu-phut": "Có n phút cần đổi thành giờ và phút lẻ. Một giờ có 60 phút.",
  "dem-o-lai": "Bạn ở lại từ ngày d1 tháng m1 đến ngày d2 tháng m2 trong năm không nhuận. Số đêm bằng số ngày lịch trừ đi.",
  "ngay-ca-hai-dau": "Đếm số ngày lịch từ mốc đầu đến mốc sau, tính cả hai ngày. Hai mốc cùng ngày thì kết quả là 1.",
  "ngay-thu-trong-nam": "Mốc đầu chỉ để biết chuyến đi không quay ngược lịch. Kết quả là ngày thứ bao nhiêu trong năm của mốc sau.",
  "ngay-con-trong-nam": "Năm không nhuận có 365 ngày. Tính số ngày còn lại sau mốc sau, không tính chính ngày đó.",
  "cung-mot-thang": "Hai mốc lịch được ghi đủ ngày và tháng. In 1 nếu hai mốc cùng tháng, in 0 nếu khác tháng.",
  "so-thang-di-qua": "Chuyến đi từ tháng m1 đến tháng m2. Hiệu hai tháng cho biết đã bước qua bao nhiêu lần sang tháng mới.",
  "thang-ba-muoi-mot": "Trên quãng từ tháng của mốc đầu đến tháng của mốc sau, đếm các tháng có 31 ngày. Các tháng đó là 1, 3, 5, 7, 8, 10 và 12.",
  "thu-cua-ngay": "Cho ngày a, tháng b và thứ của ngày 1 tháng 1 là c. Thứ được đánh số từ 0 đến 6, rồi lặp lại. Nếu ngày tháng không hợp lệ thì in 0.",
  "so-tiet-giua-hai-gio": "Mỗi tiết dài 45 phút. Mốc giờ chỉ hợp lệ khi giờ không quá 23 và phút không quá 59. Nếu mốc sau đứng trước mốc đầu, hoặc giờ không hợp lệ, thì in 0.",
  "tien-thua": "Mẹ đưa a đồng, món hàng giá b đồng. Tính tiền thừa. Nếu tiền đưa không đủ thì in 0.",
  "tong-ba-mon": "Hóa đơn có ba món giá a, b và c. Cần cộng cả ba món.",
  "giam-gia-co-tran": "Món hàng giá a đồng được giảm b phần trăm, nhưng số tiền giảm không vượt quá c đồng và cũng không vượt quá giá món hàng.",
  "tien-thue": "Giá hàng là a đồng. Thuế là b phần trăm của giá, lấy phần nguyên. Số tiền phải trả bằng giá cộng thuế.",
  "lam-tron-nghin": "Giá n đồng được làm tròn đến hàng nghìn gần nhất. Nếu phần lẻ từ 500 trở lên thì làm tròn lên.",
  "doi-km-ra-met": "Quãng đường gồm a ki lô mét và thêm b mét. Đổi tất cả ra mét.",
  "dien-tich-san": "Sân hình chữ nhật có chiều dài a mét và chiều rộng b mét. Diện tích bằng dài nhân rộng.",
  "chu-vi-san": "Sân chữ nhật dài a mét và rộng b mét.",
  "the-tich-hop": "Hộp quà có ba cạnh a, b và c xăng ti mét.",
  "dien-tich-manh-vuon": "Mảnh vườn hình tam giác có đáy a và chiều cao b. Diện tích lấy phần nguyên của đáy nhân cao rồi chia 2.",
  "chu-vi-tam-giac": "Ba que có độ dài a, b và c. Nếu ghép được thành tam giác thì in chu vi. Nếu không ghép được thì in 0.",
  "trung-binh-hai-ban": "Hai bạn được a điểm và b điểm. Trung bình lấy phần nguyên của tổng chia 2.",
  "trung-binh-ba-ban": "Ba bạn được a, b và c điểm. Trung bình lấy phần nguyên của tổng chia 3.",
  "mon-cao-nhat": "Ba môn được a, b và c điểm. Chọn điểm cao nhất.",
  "mon-thap-nhat": "Ba môn được a, b và c điểm. Chọn điểm thấp nhất.",
  "lech-ba-mon": "Lấy điểm cao nhất trừ điểm thấp nhất trong ba môn a, b và c.",
  "diem-o-giua": "Có ba điểm a, b và c. Sau khi xếp từ nhỏ đến lớn, lấy điểm đứng giữa.",
  "so-mon-dat": "Đạt môn khi điểm từ 5 trở lên. Đếm trong ba điểm a, b và c có bao nhiêu môn đạt.",
  "ngay-cua-thang": "Trong năm không nhuận, tháng 1, 3, 5, 7, 8, 10 và 12 có 31 ngày. Tháng 4, 6, 9 và 11 có 30 ngày. Tháng 2 có 28 ngày. Nếu n không phải tháng hợp lệ thì in 0.",
  "quy-cua-thang": "Tháng 1 đến 3 là quý 1, tháng 4 đến 6 là quý 2, tháng 7 đến 9 là quý 3, tháng 10 đến 12 là quý 4. Nếu n không phải tháng thì in 0.",
  "dien-hinh-vuong": "Hình vuông có cạnh n xăng ti mét. Diện tích bằng cạnh nhân cạnh.",
  "the-tich-khoi": "Khối lập phương có cạnh n. Thể tích bằng cạnh nhân ba lần.",
  "chu-vi-hinh-vuong": "Hình vuông cạnh n có bốn cạnh bằng nhau.",
  "vien-gach-san": "Sân có a hàng và b cột ô. Ô viền là ô nằm trên mép. Nếu một chiều bằng 0 thì không có ô nào. Nếu một chiều bằng 1 thì mọi ô đều là viền.",
  "o-giua-san": "Sân a hàng b cột. Bỏ hàng đầu, hàng cuối, cột đầu và cột cuối. Số ô còn lại là ô giữa. Nếu không còn thì in 0.",
  "ngay-doc-xong": "Mỗi ngày đọc được a trang. Cuốn sách có b trang. Tính số ngày tối thiểu để đọc xong. Nếu a bằng 0 thì in 0.",
  "thung-son": "Bức tường diện tích bằng a nhân b. Mỗi thùng sơn phủ được c mét vuông. Tính số thùng tối thiểu. Nếu c bằng 0 thì in 0.",
  "so-vien-gach-lat": "Sân dài a, rộng b, mỗi viên gạch vuông cạnh c. Cả chiều dài và chiều rộng đều phải phủ kín, viên cuối được tính tròn lên. Nếu c bằng 0 thì in 0.",
  "lich-truc-nhat": "Có a bạn, đánh số từ 1 đến a. Nếu a hoặc b bằng 0 thì in 0.",
  "mua-hai-loai": "Có a đồng. Kẹo giá b đồng, bánh giá c đồng. Mỗi món mua bao nhiêu cũng được. Tìm tổng số món nhiều nhất. Nếu một giá bằng 0 thì in 0.",
  "du-tien-mua": "Bạn có a đồng, món đồ giá b đồng. In 1 nếu đủ tiền, in 0 nếu thiếu.",
  "du-cho-ngoi": "Có a hàng, mỗi hàng b ghế. Đoàn có c bạn. In 1 nếu ghế đủ, in 0 nếu thiếu.",
  "thieu-cho-ngoi": "Có a hàng, mỗi hàng b ghế, đoàn có c bạn. Tính số bạn chưa có ghế. Nếu ghế dư thì in 0.",
  "diem-cong-toi-da": "Điểm gốc là a, điểm thưởng là b. Tổng không được quá 10. Nếu vượt thì chỉ lấy 10.",
  "phan-tram-dat": "Lớp có b bạn, trong đó a bạn đạt. Phần trăm lấy phần nguyên của a nhân 100 rồi chia b. Nếu b bằng 0 thì in 0.",
  "chenh-hai-ban": "Hai bạn cao a xăng ti mét và b xăng ti mét. Độ chênh là số lớn hơn trừ số nhỏ hơn.",
  "ai-cao-hon": "So sánh chiều cao a và b. In 1 nếu a cao hơn, in 2 nếu b cao hơn, in 0 nếu bằng nhau.",
  "tien-ve-xe": "Người lớn mua vé 20000 đồng, trẻ em mua vé 10000 đồng. Có a người lớn và b trẻ em.",
  "gia-cuoc-taxi": "Taxi mở cửa 8000 đồng và mỗi ki lô mét thêm 12000 đồng. Quãng đường là n ki lô mét.",
  "giam-khi-mua-nhieu": "Mỗi quyển giá b đồng. Mua a quyển. Nếu mua từ 10 quyển thì chỉ trả một nửa, lấy phần nguyên.",
  "tien-phat-sach": "Trả sách muộn n ngày, mỗi ngày phạt 1000 đồng. Tiền phạt không vượt quá 20000 đồng.",
  "nen-thong-nhau": "Có a cây nến. Cứ b mẫu nến thì đổi được một cây nến mới. Nến mới khi cháy xong cũng thành mẫu. Tính tổng số nến đã cháy. Nếu b nhỏ hơn 2 thì không đổi được và kết quả là a.",
  "ech-len-gieng": "Giếng sâu c tấc. Ban ngày ếch lên a tấc, ban đêm tuột b tấc. Khi chạm miệng giếng trong ban ngày thì dừng, không tuột nữa. Nếu không lên được thì in 0.",
  "so-coc-hang-rao": "Hàng rào dài a mét, cứ b mét lại có một cọc, tính cả cọc ở hai đầu. Nếu b bằng 0 thì in 0.",
  "so-nhat-cat": "Sợi dây dài a xăng ti mét, mỗi đoạn cần dài b xăng ti mét. Chỉ đếm số nhát cắt để được các đoạn trọn, không tính đoạn vụn. Nếu không cắt được đoạn nào thì in 0.",
  "tong-day-so": "Dòng thứ hai có n số tự nhiên. Cộng hết các số đó.",
  "so-lon-nhat-day": "Trong n số tự nhiên, chọn số lớn nhất.",
  "so-nho-nhat-day": "Trong n số tự nhiên, chọn số nhỏ nhất.",
  "dem-so-chan-day": "Đếm trong dãy có bao nhiêu số chẵn. Số 0 cũng là số chẵn.",
  "tong-so-chan-day": "Chỉ cộng các số chẵn trong dãy. Nếu không có số chẵn thì kết quả là 0.",
  "hieu-lon-nho": "Lấy số lớn nhất trong dãy trừ số nhỏ nhất.",
  "day-tang-chat": "Dãy tăng chặt khi mỗi số sau lớn hơn số liền trước. In 1 nếu đúng, in 0 nếu không. Dãy một số luôn đúng.",
  "dem-cap-tang-ke": "Đếm số vị trí mà số sau lớn hơn số liền trước.",
  "dem-cap-giam-ke": "Đếm số vị trí mà số sau nhỏ hơn số liền trước.",
  "dem-cap-bang-ke": "Đếm số vị trí mà hai số liền nhau bằng nhau.",
  "doan-bang-dai-nhat": "Một đoạn bằng là nhiều số giống nhau đứng liền. Tìm độ dài đoạn bằng dài nhất.",
  "dem-doan-bang": "Mỗi cụm số giống nhau đứng liền được tính là một đoạn. Đếm số đoạn.",
  "tong-lech-ke": "Với mỗi cặp số liền nhau, lấy số lớn hơn trừ số nhỏ hơn, rồi cộng các hiệu đó.",
  "loi-ban-ve": "Giá vé từng ngày là các số trong dãy. Mua một ngày và bán một ngày sau đó. Lời là giá bán trừ giá mua. Nếu không có lời thì in 0.",
  "ky-luc-cao": "Đi từ trái sang phải. Mỗi lần gặp số lớn hơn mọi số đứng trước thì tính một kỷ lục. Số đầu tiên luôn là kỷ lục.",
  "co-so-trung": "In 1 nếu có ít nhất một số xuất hiện từ hai lần, in 0 nếu mọi số đều khác nhau.",
  "dem-so-khac-nhau": "Đếm có bao nhiêu giá trị khác nhau trong dãy.",
  "gia-tri-xuat-hien-nhieu": "Chọn số xuất hiện nhiều lần nhất. Nếu nhiều số cùng số lần thì chọn số nhỏ hơn.",
  "so-lan-nhieu-nhat": "Tìm số lần xuất hiện lớn nhất của một giá trị trong dãy.",
  "tong-binh-moi-so": "Bình phương từng số trong dãy rồi cộng lại.",
  "tich-khac-khong": "Nhân mọi số khác 0 trong dãy. Nếu mọi số đều là 0 thì in 0.",
  "vi-tri-dau-tien": "Tìm vị trí đầu tiên, tính từ 1, của số k. Nếu không có thì in 0. Nếu k lớn hơn n thì vẫn tìm theo giá trị, không phải theo vị trí.",
  "vi-tri-cuoi-cung": "Tìm vị trí cuối cùng, tính từ 1, của số k. Nếu không có thì in 0.",
  "phan-tu-thu-k": "Lấy số đứng ở vị trí k, tính từ 1. Nếu k lớn hơn số phần tử thì in 0.",
  "dem-lon-hon-k": "Đếm số phần tử lớn hơn k.",
  "dem-bang-k": "Đếm số phần tử bằng k.",
  "dem-chia-het-k": "Đếm số phần tử chia hết cho k. Nếu k bằng 0 thì in 0.",
  "so-lon-thu-hai": "Tìm số lớn thứ hai trong các giá trị khác số lớn nhất. Nếu mọi số bằng nhau thì in 0.",
  "so-nho-thu-hai": "Tìm số nhỏ thứ hai trong các giá trị khác số nhỏ nhất. Nếu mọi số bằng nhau thì in 0.",
  "tong-hai-so-lon": "Cộng hai số lớn nhất trong dãy, tính cả khi chúng bằng nhau và đứng ở hai vị trí. Dãy có ít nhất một số. Nếu chỉ có một số thì in chính số đó.",
  "tich-hai-so-lon": "Nhân hai số lớn nhất ở hai vị trí khác nhau. Nếu dãy chỉ có một số thì in 0.",
  "tong-vi-tri-le": "Vị trí tính từ 1. Cộng các số đứng ở vị trí lẻ.",
  "trung-binh-nguyen-day": "Cộng mọi số rồi chia cho số phần tử, chỉ lấy phần nguyên.",
  "dem-bang-so-lon": "Đếm có bao nhiêu phần tử bằng số lớn nhất của dãy.",
  "tong-bo-so-lon": "Cộng mọi số rồi trừ đi một lần số lớn nhất. Nếu có nhiều số lớn nhất thì chỉ bỏ một số.",
  "khoang-cach-hai-dau": "Tìm vị trí đầu và vị trí cuối của số lớn nhất, tính từ 1. Khoảng cách là hiệu hai vị trí.",
  "day-doi-xung": "Dãy đối xứng khi đọc từ trái sang phải giống đọc từ phải sang trái. In 1 nếu đúng, in 0 nếu không.",
  "tong-doan-trai-phai": "L và R là hai chỉ số tính từ 1, L không lớn hơn R. Cộng các số từ vị trí L đến R.",
  "lon-nhat-doan": "Trong đoạn từ vị trí L đến R, tính từ 1, chọn số lớn nhất.",
  "diem-can-bang": "Vị trí cân bằng, tính từ 1, là chỗ tổng bên trái bằng tổng bên phải. Không tính chính số tại vị trí đó. Nếu có nhiều vị trí thì lấy vị trí nhỏ nhất. Nếu không có thì in 0.",
  "so-cap-nghich": "Một cặp nghịch là hai vị trí i nhỏ hơn j nhưng số ở i lớn hơn số ở j. Đếm số cặp đó.",
  "day-con-dai-nhat": "Dãy con tăng chặt không cần liền nhau. Tìm độ dài dài nhất của một dãy con như vậy.",
  "cap-co-tong-k": "Đếm số cặp vị trí i nhỏ hơn j mà tổng hai số bằng k.",
  "doan-con-tong-k": "Đoạn con là một khúc liền nhau. Đếm số đoạn có tổng bằng k.",
  "doan-dai-khong-vuot": "Tìm độ dài dài nhất của một đoạn liền có tổng không vượt quá k. Nếu không có đoạn nào thì in 0.",
  "cua-so-tong-lon": "Cửa sổ là k số liền nhau. Tìm tổng lớn nhất của một cửa sổ. Nếu k lớn hơn số phần tử thì in 0.",
  "cua-so-tong-nho": "Tìm tổng nhỏ nhất của k số liền nhau. Nếu k lớn hơn số phần tử hoặc k bằng 0 thì in 0.",
  "vi-tri-tien-to-dat-k": "Cộng dần từ trái sang. Tìm vị trí đầu tiên, tính từ 1, mà tổng từ đầu dãy đến đó không nhỏ hơn k. Nếu không đạt thì in 0.",
  "uoc-chung-ca-day": "Tìm ước chung lớn nhất của mọi số trong dãy. Nếu có số 0 thì ước chung là ước chung của các số còn lại.",
  "uoc-ke-lon-nhat": "Với hai số liền nhau, nếu số trước khác 0 và số sau chia hết cho số trước thì tính một cặp. Đếm số cặp đó.",
  "dem-nguyen-to-day": "Đếm bao nhiêu số trong dãy là số nguyên tố. Số 0 và 1 không phải số nguyên tố.",
  "so-thieu-nho-nhat": "Tìm số tự nhiên nhỏ nhất không xuất hiện trong dãy. Số 0 được tính.",
  "khong-lay-hai-o-lien": "Chọn một số ô trên dãy để tổng các số được chọn là lớn nhất, nhưng không chọn hai ô đứng liền nhau.",
  "dem-dinh-nho": "Đỉnh là số lớn hơn cả số liền trước và số liền sau. Hai đầu dãy không phải đỉnh. Đếm số đỉnh.",
  "dem-day-nho": "Đáy là số nhỏ hơn cả số liền trước và số liền sau. Hai đầu dãy không phải đáy. Đếm số đáy.",
  "tong-dinh": "Cộng các số lớn hơn cả hai số kề. Hai đầu không được cộng.",
  "la-doi-nui": "Dãy là một đồi nếu nó tăng chặt một đoạn rồi giảm chặt một đoạn, và có ít nhất ba số. In 1 nếu đúng, in 0 nếu không.",
  "tong-ke-lon-nhat": "Tính tổng lớn nhất của hai số đứng liền nhau.",
  "tong-ke-nho-nhat": "Tính tổng nhỏ nhất của hai số đứng liền nhau. Dãy một số thì in chính số đó.",
  "trong-so-vi-tri": "Mỗi số được nhân với vị trí của nó, vị trí tính từ 1, rồi cộng lại.",
  "dem-cap-bang-xa": "Đếm số cặp vị trí khác nhau có hai số bằng nhau.",
  "so-dau-khac-so-cuoi": "In 1 nếu số đầu và số cuối khác nhau, in 0 nếu chúng bằng nhau.",
  "tong-bo-hai-dau": "Cộng mọi số rồi bỏ số đầu và số cuối. Nếu dãy có ít hơn ba số thì in 0.",
  "dem-so-0": "Đếm trong dãy có bao nhiêu số 0.",
  "dem-so-duong": "Đếm các số lớn hơn 0. Số 0 không được tính.",
  "tong-sau-k-so": "Bỏ k số đầu tiên rồi cộng phần còn lại. Nếu k lớn hơn số phần tử thì in 0.",
  "lon-nhat-sau-vi-tri": "Bỏ k số đầu, tìm số lớn nhất của phần còn lại. Nếu không còn số nào thì in 0.",
  "do-dai-xau": "Xâu chỉ gồm chữ thường. Độ dài là số ký tự của xâu.",
  "dem-nguyen-am": "Nguyên âm là a, e, i, o, u. Đếm số nguyên âm trong xâu.",
  "dem-phu-am": "Phụ âm là chữ thường không thuộc a, e, i, o, u. Xâu không có dấu cách. Đếm số phụ âm.",
  "dem-dau-cach": "Câu có thể có dấu cách. Đếm số dấu cách trong câu.",
  "dem-so-tu": "Từ là cụm chữ liền nhau, cách nhau bởi một dấu cách. Câu không rỗng. Đếm số từ.",
  "tu-dai-nhat": "Trong câu, tìm độ dài từ dài nhất. Dấu cách không tính vào độ dài từ.",
  "tu-ngan-nhat": "Tìm độ dài từ ngắn nhất trong câu. Câu luôn có ít nhất một chữ.",
  "xau-doi-xung": "Xâu đối xứng khi đọc xuôi giống đọc ngược. In 1 nếu đúng, in 0 nếu không.",
  "dem-chu-khac-nhau-xau": "Đếm số chữ cái khác nhau xuất hiện trong xâu. Chữ lặp chỉ tính một lần.",
  "tan-suat-lon-nhat": "Tìm số lần xuất hiện nhiều nhất của một chữ trong xâu.",
  "bat-dau-nguyen-am": "In 1 nếu ký tự đầu là nguyên âm, in 0 nếu không.",
  "dem-cum-ab": "Đếm số lần hai chữ liền nhau tạo thành đúng cụm ab. Xâu chỉ gồm a, b, c.",
  "dem-giong-ke-xau": "Đếm số vị trí mà chữ sau giống chữ liền trước.",
  "doan-tang-chu": "Một đoạn tăng là các chữ đứng liền, mỗi chữ sau đứng sau chữ trước trong bảng chữ cái. Tìm độ dài đoạn tăng dài nhất.",
  "doan-giong-chu": "Đoạn giống là nhiều chữ giống nhau đứng liền. Tìm độ dài đoạn giống dài nhất.",
  "dem-doan-chu": "Mỗi cụm chữ giống nhau đứng liền là một đoạn. Đếm số đoạn.",
  "xau-khong-giam": "Xâu không giảm khi mỗi chữ sau không đứng trước chữ liền trước trong bảng chữ cái. In 1 nếu đúng, in 0 nếu không.",
  "xau-khong-tang": "Xâu không tăng khi mỗi chữ sau không đứng sau chữ liền trước trong bảng chữ cái. In 1 nếu đúng, in 0 nếu không.",
  "sua-ve-chu-dau": "Muốn mọi chữ bằng chữ đầu tiên thì phải sửa những chữ khác chữ đầu. Đếm số chữ cần sửa.",
  "khoang-cach-chu": "Dòng một là một chữ. Dòng hai là câu. Nếu chữ đó không có trong câu thì in 0. Nếu có, in khoảng cách từ lần gặp đầu đến lần gặp cuối, không kể chính các vị trí.",
  "vi-tri-chu-dau": "Tìm vị trí đầu tiên của chữ cho trước, tính từ 1. Nếu không có thì in 0.",
  "vi-tri-chu-cuoi": "Tìm vị trí cuối cùng của chữ cho trước, tính từ 1. Nếu không có thì in 0.",
  "dem-chu-cho-truoc": "Đếm số lần chữ ở dòng một xuất hiện trong câu ở dòng hai.",
  "doan-co-hai-mau": "Xâu chỉ gồm a, b, c như ba màu cờ. Đếm số đoạn con có đúng hai màu khác nhau.",
  "dem-doan-doi-xung-xau": "Đếm mọi đoạn con đọc xuôi giống đọc ngược. Mỗi đoạn một chữ cũng được tính.",
  "mot-loai-chu": "In 1 nếu xâu chỉ có một loại chữ, in 0 nếu có từ hai loại trở lên.",
  "do-dai-nen-chu": "Nén mỗi đoạn chữ giống nhau thành một chữ và số lần. Độ dài bản nén bằng tổng, trên mỗi đoạn, của 1 cộng số chữ số của độ dài đoạn.",
  "khong-trung-ke": "In 1 nếu không có hai chữ giống nhau đứng liền, in 0 nếu có.",
  "dem-ba-chu-giong": "Đếm số cửa sổ ba chữ liền nhau mà cả ba giống nhau.",
  "cua-so-ba-khac": "Đếm số cửa sổ ba chữ liền mà ba chữ đôi một khác nhau.",
  "cua-so-k-khac": "Dòng một là k. Dòng hai là xâu chữ a, b, c. Đếm số đoạn dài đúng k mà các chữ trong đoạn đôi một khác nhau. Vì chỉ có ba chữ, đoạn dài hơn 3 luôn đếm 0.",
  "chu-con-thieu": "Bảng chữ cái có 26 chữ. Đếm số chữ chưa xuất hiện trong xâu.",
  "tu-mo-nguyen-am": "Đếm số từ bắt đầu bằng nguyên âm a, e, i, o hoặc u.",
  "do-dai-tu-thu-k": "Dòng một là k. Dòng hai là câu gồm a, b, c và dấu cách. In độ dài từ thứ k, tính từ 1. Nếu không đủ từ thì in 0.",
  "tong-vi-tri-nguyen-am": "Cộng các vị trí nguyên âm, tính từ 1. Nếu không có nguyên âm thì in 0.",
  "lech-nguyen-am": "Nếu có ít hơn hai nguyên âm thì in 0. Ngược lại in hiệu vị trí nguyên âm cuối trừ vị trí nguyên âm đầu.",
  "dem-chuyen-am": "Đi từ trái sang phải, mỗi lần loại chữ đổi giữa nguyên âm và phụ âm thì đếm một lần. Xâu không có dấu cách.",
  "ghep-thanh-doi-xung": "Có thể xếp lại các chữ của xâu thành một xâu đối xứng khi có không quá một chữ xuất hiện lẻ lần. In 1 nếu xếp được, in 0 nếu không.",
  "chu-xuat-hien-mot-lan": "Đếm số chữ cái khác nhau mà mỗi chữ đó xuất hiện đúng một lần.",
  "chu-chan-lan": "Đếm số chữ cái khác nhau mà số lần xuất hiện là số chẵn.",
  "cap-chu-giong": "Mỗi chữ xuất hiện f lần thì tạo được f nhân (f trừ 1) chia 2 cặp. Cộng số cặp của mọi chữ.",
  "lech-tan-suat": "Trong các chữ có mặt, lấy số lần nhiều nhất trừ số lần ít nhất.",
  "chu-dau-bang-cuoi": "In 1 nếu chữ đầu và chữ cuối giống nhau, in 0 nếu khác. Xâu một chữ luôn in 1.",
  "tu-chan-chu": "Đếm số từ có số chữ chẵn.",
  "tu-doi-xung": "Đếm số từ đọc xuôi giống đọc ngược.",
  "vi-tri-am-dau": "Tìm vị trí nguyên âm đầu tiên, tính từ 1. Nếu không có thì in 0.",
  "dem-cum-nguyen-am": "Một cụm nguyên âm là một đoạn nguyên âm đứng liền. Đếm số cụm.",
  "ma-chu-dau": "Chữ a được tính là 1, chữ b là 2, tiếp tục đến z là 26. In mã của chữ đầu tiên.",
  "vi-tri-chu-lap": "Đi từ trái sang phải, nhớ các chữ đã gặp. Dừng ở chữ đầu tiên đã từng xuất hiện trước đó. In vị trí đó tính từ 1. Nếu không chữ nào lặp thì in 0.",
  "ma-chu-lon": "Tìm chữ đứng sau cùng trong bảng chữ cái rồi đổi thành mã, a là 1 và z là 26.",
  "ma-chu-nho": "Tìm chữ đứng trước cùng trong bảng chữ cái rồi đổi thành mã, a là 1.",
  "tong-ma-chu": "Cộng mã của mọi chữ, với a là 1 và z là 26.",
  "dem-chu-sau-m": "Đếm số chữ đứng sau m trong bảng chữ cái, tức là từ n đến z.",
  "dem-buoc-dung-mot": "Đếm số cặp chữ liền nhau mà mã hai chữ hơn kém nhau đúng 1.",
  "buoc-chu-lon": "Với mỗi cặp chữ liền nhau, lấy mã lớn trừ mã nhỏ. In bước lớn nhất. Xâu một chữ thì in 0.",
  "tong-buoc-chu": "Cộng độ hơn kém mã của mọi cặp chữ liền nhau. Xâu một chữ thì in 0.",
  "bo-ba-tang-chu": "Đếm số cửa sổ ba chữ liền mà chữ sau lớn hơn chữ trước theo bảng chữ cái.",
  "bo-ba-gap-lai": "Đếm số cửa sổ ba chữ liền mà chữ đầu và chữ cuối giống nhau.",
  "chi-so-chu-nho": "Tìm vị trí đầu tiên của chữ nhỏ nhất, tính từ 1.",
  "cap-guong-chu": "Xét từng vị trí với vị trí đối xứng. Đếm số vị trí mà hai chữ giống nhau. Vị trí giữa của xâu lẻ được tính.",
  "tien-to-doi-xung": "Tìm độ dài dài nhất của một đoạn đầu xâu mà đoạn đó đọc xuôi giống đọc ngược. Đoạn một chữ luôn hợp lệ.",
  "phu-am-giua-hai-am": "Nếu có ít hơn hai nguyên âm thì in 0. Ngược lại đếm số phụ âm nằm sau nguyên âm đầu và trước nguyên âm cuối.",
  "dem-chu-a-dau-tu": "Đếm số từ bắt đầu bằng đúng chữ a.",
  "so-chu-khac-chu-dau": "Đếm số loại chữ khác với chữ đầu tiên. Chữ đầu không được tính vào số loại đó.",
  "dem-lap-phuong": "Số lập phương dương là 1, 8, 27 và các số cùng dạng. Đếm các số lập phương dương không vượt quá n.",
  "dem-so-tam-giac": "Đếm các số tam giác dương không vượt quá n.",
  "dem-so-nam-giac": "Đếm các số năm giác dương không vượt quá n.",
  "dem-boi-3-hoac-5": "Đếm các số từ 1 đến n chia hết cho 3 hoặc cho 5. Số chia hết cho cả hai chỉ tính một lần.",
  "tong-tu-l-den-r": "Cộng mọi số nguyên từ L đến R, kể cả hai đầu. L không lớn hơn R.",
  "dem-chinh-phuong-doan": "Đếm số chính phương từ L đến R, kể cả hai đầu. Số 1 là chính phương.",
  "so-cach-gom-tien": "Có các tờ 1 đồng, 5 đồng và 10 đồng, dùng bao nhiêu tờ cũng được. Thứ tự các tờ không làm đổi cách. Đếm số cách gom đúng n đồng.",
  "so-doi-xung-k-chu": "Số có đúng k chữ số và đọc xuôi giống đọc ngược, không có chữ số 0 ở đầu.",
  "dem-so-uoc": "Đếm số ước dương của n. Số 1 có đúng một ước là chính nó.",
  "dem-uoc-le": "Đếm số ước dương lẻ của n.",
  "bac-mu-lon": "Phân tích n thành thừa số nguyên tố. In số mũ lớn nhất. Số 1 không có thừa số nguyên tố nên in 0.",
  "dem-cap-tong-chan": "Đếm số cặp số khác nhau từ 1 đến n mà tổng hai số là số chẵn. Hai số cùng chẵn hoặc cùng lẻ thì tổng chẵn.",
  "dem-cap-tong-le": "Đếm số cặp số khác nhau từ 1 đến n mà tổng hai số là số lẻ. Một số chẵn và một số lẻ thì tổng lẻ.",
  "dem-bo-ba-chia-ba": "Chọn ba số khác nhau từ 1 đến n. Đếm số cách chọn để tổng chia hết cho 3. Thứ tự trong bộ ba không quan trọng.",
  "nghiem-ba-so": "Đếm số bộ ba số tự nhiên x, y, z, có thể bằng 0, sao cho x cộng y cộng z bằng n. Hai bộ khác thứ tự được tính khác nhau.",
  "mu-trong-giai-thua": "Cho n và p, với p lớn hơn 1. Cộng n chia p, rồi n chia p nhân p, rồi tiếp tục cho đến khi lũy thừa vượt n. Nếu p nhỏ hơn 2 thì in 0.",
  "dem-khong-lap-chu": "Đếm các số từ 1 đến n mà các chữ số đôi một khác nhau.",
  "dem-toan-chu-chan": "Đếm các số từ 1 đến n mà mọi chữ số đều chẵn. Chữ số 0 là chữ số chẵn.",
  "dem-chu-tang": "Đếm các số từ 1 đến n mà các chữ số tăng nghiêm ngặt từ trái sang phải.",
  "dem-hanh-phuc-den": "Một số hạnh phúc khi thay nó bằng tổng bình phương các chữ số, lặp lại, rồi tới 1. Đếm các số hạnh phúc từ 1 đến n.",
  "dem-fibonacci-khong-vuot": "Dãy Fibonacci bắt đầu 1, 1, rồi mỗi số sau bằng tổng hai số trước. Đếm các giá trị khác nhau trong dãy mà không vượt quá n.",
  "dem-chinh-phuong-chan": "Đếm các số chính phương dương chẵn không vượt quá n. Đó là 4, 16, 36 và các số (2k) nhân (2k).",
  "dem-uoc-chinh-phuong": "Đếm số ước dương của n mà bản thân ước đó là số chính phương.",
  "dem-hoan-hao-den": "Số hoàn hảo bằng tổng các ước dương nhỏ hơn chính nó. Đếm các số hoàn hảo từ 1 đến n.",
  "dem-so-thieu": "Số thiếu là số lớn hơn tổng các ước dương nhỏ hơn nó. Đếm các số thiếu từ 1 đến n. Số 1 được tính là số thiếu.",
  "dem-so-du-thua": "Số dư thừa là số nhỏ hơn tổng các ước dương nhỏ hơn nó. Đếm các số dư thừa từ 1 đến n.",
  "tong-phi-den-n": "Với mỗi số từ 1 đến n, đếm các số không lớn hơn nó và nguyên tố cùng nhau với nó. Cộng các kết quả đó lại. Với số 1 thì kết quả riêng là 1.",
  "dem-cap-nguyen-to-cung": "Đếm số cặp 1 ≤ x ≤ y ≤ n sao cho ước chung lớn nhất của x và y bằng 1.",
  "dem-doi-xung-den-n": "Đếm các số từ 1 đến n đọc xuôi giống đọc ngược.",
  "dem-bat-dau-bang-1": "Đếm các số từ 1 đến n có chữ số trái nhất bằng 1.",
  "dem-ket-thuc-bang-1": "Đếm các số từ 1 đến n có chữ số hàng đơn vị bằng 1.",
  "dem-chu-so-1": "Đếm tổng số lần chữ số 1 xuất hiện khi viết mọi số từ 1 đến n. Không thêm chữ số 0 ở đầu.",
  "dem-chia-ba-du-mot": "Đếm các số từ 1 đến n chia 3 dư 1.",
  "tong-chia-ba-du-mot": "Cộng các số từ 1 đến n chia 3 dư 1. Nếu không có số nào thì in 0.",
  "cach-buoc-mot-hai-ba": "Một cầu thang có n bậc. Mỗi bước được bước 1, 2 hoặc 3 bậc. Hai cách khác thứ tự bước được tính khác nhau. Đếm số cách lên đúng n bậc.",
  "so-phan-tich": "Phân tích n thành tổng các số nguyên dương, không kể thứ tự. Số 1 chỉ có một cách. Đếm số cách.",
  "dem-dung-ba-uoc": "Số có đúng ba ước dương là bình phương của một số nguyên tố. Đếm các số như vậy không vượt quá n.",
  "dem-cap-pitago": "Đếm số bộ ba 1 ≤ a ≤ b < c ≤ n sao cho a nhân a cộng b nhân b bằng c nhân c.",
  "dem-tong-hai-binh": "Đếm số cách viết n thành x nhân x cộng y nhân y với 0 ≤ x ≤ y. Thứ tự x, y không đổi cách nếu đã sắp x không lớn hơn y.",
  "dem-tu-hinh-den": "Số tự hình là số xuất hiện ở cuối bình phương của chính nó. Đếm các số tự hình từ 1 đến n.",
  "dem-xen-ke-chan-le": "Đếm các số từ 1 đến n mà các chữ số lần lượt đổi tính chẵn lẻ. Số một chữ số luôn được tính.",
  "dem-chu-so-bang-nhau": "Đếm các số từ 1 đến n mà mọi chữ số giống nhau, như 7, 11, 55 hoặc 222.",
  "dem-tang-dung-mot": "Đếm các số từ 1 đến n mà mỗi chữ số sau lớn hơn chữ số trước đúng 1, như 12, 89 hoặc 567. Số một chữ số cũng được tính.",
  "tong-lap-phuong-nho": "Cộng các số lập phương dương không vượt quá n. Không cộng 0.",
  "cap-nguyen-to-sinh-doi": "Hai số nguyên tố hơn kém nhau 2 được gọi là một cặp sinh đôi. Đếm số cặp mà số lớn hơn không vượt quá n.",
  "dem-tong-chu-chan": "Đếm các số từ 1 đến n có tổng chữ số là số chẵn.",
  "dem-so-co-chu-0": "Đếm các số từ 1 đến n có ít nhất một chữ số 0.",
  "so-chu-nhat": "Có a ngày liên tiếp. Ngày đầu là thứ b, với 0 là chủ nhật và 6 là thứ bảy, rồi lặp lại. Đếm số ngày chủ nhật.",
  "so-k-chu-chia-ba": "Đếm các số có đúng k chữ số và chia hết cho 3. Không tính số 0 ở đầu.",
  "so-k-chu-chia-chin": "Đếm các số có đúng k chữ số và chia hết cho 9.",
  "dem-bit-chan": "Đếm các số từ 1 đến n có số chữ số 1 trong dạng nhị phân là số chẵn.",
  "dem-lon-hon-so-dao": "Đảo các chữ số của một số rồi bỏ chữ số 0 ở đầu. Đếm các số từ 1 đến n lớn hơn đúng số đảo của nó.",
  "dem-chia-het-chu-cuoi": "Xét các số từ 1 đến n có chữ số cuối khác 0. Đếm số nào chia hết cho chính chữ số cuối của nó.",
  "dem-harshad-den": "Số Harshad chia hết cho tổng chữ số của nó. Đếm các số Harshad từ 1 đến n.",
  "tong-so-luong-uoc": "Với mỗi số từ 1 đến n, đếm số ước dương của nó, rồi cộng các kết quả đó.",
  "dem-so-fib-chan": "Đếm các giá trị Fibonacci khác nhau, không vượt quá n, và là số chẵn. Dãy bắt đầu bằng 1, 1.",
  "tong-fib-chan": "Cộng các giá trị Fibonacci chẵn khác nhau không vượt quá n. Dãy bắt đầu bằng 1, 1.",
  "dem-buoc-cong-chu": "Mỗi bước thay n bằng tổng các chữ số của n. Đếm số bước cho đến khi n còn một chữ số.",
  "dem-cach-lat-dong": "Có n viên bi xếp một hàng, giá trị không cần nhập vì mỗi cách chỉ quan tâm số viên lấy. Mỗi lượt lấy một viên ở một trong hai đầu. Đếm số cách lấy hết n viên. Hai thứ tự đầu khác nhau là hai cách.",
  "dem-mu-hai-den": "Làm đúng quy tắc đã nghe, từng bước, chỉ với số tự nhiên.",
  "ban-cuoi-vong-tron": "Có a bạn đứng thành vòng, đánh số từ 1 theo chiều kim đồng hồ. Đếm từ bạn số 1, đủ b bạn còn lại thì bạn đó rời vòng và bạn kế tiếp bắt đầu lại từ một. Lặp lại đến khi còn một bạn.",
  "thap-ha-noi": "Có n đĩa xếp đúng thứ tự ở cọc đầu. Mỗi bước chuyển một đĩa, không đặt đĩa to lên đĩa nhỏ.",
  "tro-lay-mot-hai": "Một đống có n viên bi. Hai bạn lần lượt lấy 1 hoặc 2 viên. Bạn nào lấy viên cuối thì thắng. Bạn đi trước thắng khi n không chia hết cho 3. In 1 nếu bạn đi trước thắng, in 0 nếu không.",
  "thoi-gian-cho": "Các bạn xếp một hàng, thời gian phục vụ từng bạn là các số đã cho, làm lần lượt từ đầu hàng. Bạn đứng sau phải chờ hết phần của những bạn phía trước. Tính tổng thời gian chờ của cả hàng, không cộng thời gian đang được phục vụ.",
  "giu-vi-tri-chan": "Có n bạn xếp hàng, số từ 1 đến n. Mỗi vòng giữ lại những bạn đang đứng ở vị trí chẵn, tính từ 1 trên hàng còn lại, rồi xếp chặt lại. Lặp đến khi còn một bạn.",
  "robot-trai-phai": "Robot đứng ở vạch 0, bên trái là tường. Chữ R là bước sang phải một ô. Chữ L là bước sang trái, nhưng nếu đang ở 0 thì đứng yên. Tính vị trí sau cùng.",
  "robot-bon-phia": "Robot ở góc tường, tọa độ xuất phát là 0 và 0. Chữ r tăng hoành độ, chữ u tăng tung độ. Chữ l giảm hoành độ và chữ d giảm tung độ, nhưng không bao giờ xuống dưới 0. In tổng hoành độ và tung độ sau cùng.",
  "thang-may": "Thang máy đang ở tầng 1. Dãy số là các tầng cần đến, theo đúng thứ tự. Mỗi lần chuyển tầng, số bước bằng hiệu hai tầng, lấy số lớn trừ số nhỏ. Tính tổng số bước.",
  "xe-buyt-xuong": "Ở mỗi bến, số khách trong dãy là số người lên xe. Sau khi lên, nếu chưa phải bến cuối và trên xe còn khách thì đúng một khách xuống. Tính số khách còn trên xe sau bến cuối.",
  "so-lan-xao-faro": "Có n lá bài xếp từ 0 đến n trừ 1. Mỗi lần xáo, chia đôi, nửa đầu nhiều hơn một lá nếu n lẻ, rồi trộn xen kẽ bắt đầu từ nửa đầu. Đếm số lần xáo để bộ bài trở lại thứ tự ban đầu.",
  "bot-chinh-phuong": "Từ n, mỗi bước được trừ một số chính phương dương. Tìm số bước ít nhất để về 0. Ví dụ 12 bớt được bằng ba lần trừ 4.",
  "xor-ca-day": "Cộng loại trừ hai số là so từng bit, bit khác nhau thì bit kết quả là 1. Lần lượt cộng loại trừ mọi số trong dãy, bắt đầu từ 0. In kết quả.",
  "den-luot-thu-k": "Quầy làm việc theo thứ tự từ người 1 đến người n. Thời gian của từng người nằm trên dòng thứ hai. Người thứ k xong việc khi cộng đủ thời gian của k người đầu. Nếu k nhỏ hơn 1 hoặc k lớn hơn n thì in 0.",
  "so-lan-doi-chon": "Sắp dãy tăng dần bằng cách chọn: với mỗi vị trí, tìm số nhỏ nhất từ đó về cuối. Nếu số đó chưa nằm sẵn ở vị trí thì đổi chỗ và đếm một lần. In tổng số lần đổi.",
  "so-luot-noi-bot": "Một lượt nổi bọt đi từ trái sang phải, gặp cặp đứng sai thứ tự tăng thì đổi chỗ. Lặp lại từng lượt cho đến khi một lượt không đổi chỗ nào. Đếm số lượt đã thực sự đổi chỗ.",
  "mot-luot-noi-bot": "Chỉ đi một lượt từ trái sang phải. Mỗi lần hai số kề đứng giảm thì đổi chỗ và đếm một lần. In số lần đổi trong lượt đó.",
  "kien-gan-dau": "Que dài a đơn vị, kiến đứng ở điểm b. Nếu b lớn hơn a thì dữ liệu không hợp lệ, in 0. Ngược lại kiến bò về đầu gần hơn. In quãng đường ngắn hơn trong hai đầu.",
  "hai-kien-roi": "Que dài a. Hai kiến ở b và c. Chỉ khi b không lớn hơn c và c không lớn hơn a thì mới tính. Khi đó một kiến bò hết que về phía phải từ b, kiến kia bò về mốc 0 từ c. In thời gian lớn hơn. Trường hợp khác in 0.",
  "rot-nuoc-hai-binh": "Có hai bình chứa được a và b lít, lúc đầu rỗng. Mỗi bước được đổ đầy một bình, đổ hết một bình, hoặc rót từ bình này sang bình kia đến khi đầy hoặc hết. In số bước ít nhất để một bình, hoặc cả hai bình cộng lại, đúng c lít. Nếu c bằng 0 hoặc không làm được thì in 0.",
  "ma-den-goc": "Bàn cờ có n hàng và n cột, ô góc trên trái là điểm xuất phát. Quân mã nhảy theo kiểu một ô rồi hai ô vuông góc. In số bước ít nhất để tới ô góc đối diện. Nếu n bằng 1 hoặc không tới được thì in 0.",
  "virus-nhan-doi": "Lúc đầu có a con virus. Mỗi ngày số virus nhân đôi. Đếm số ngày ít nhất để có ít nhất b con. Nếu a đã không nhỏ hơn b thì in 0.",
  "xe-it-buoc": "Quân xe đi hàng hoặc cột. Bốn số là hàng, cột của ô xuất phát rồi hàng, cột của ô đích. Cùng một ô thì 0 bước. Cùng hàng hoặc cùng cột thì 1 bước. Khác hàng và khác cột thì 2 bước.",
  "tuong-it-buoc": "Quân tượng đi chéo. Bốn số là hàng và cột của hai ô. Cùng ô thì 0. Cùng một đường chéo thì 1. Khác ô nhưng cùng màu ô, nghĩa là tổng hàng và cột cùng chẵn hoặc cùng lẻ, thì 2. Khác màu thì không tới được, in 0.",
  "hau-it-buoc": "Quân hậu đi như xe hoặc như tượng. Bốn số là hàng và cột hai ô. Cùng ô thì 0. Cùng hàng, cùng cột hoặc cùng đường chéo thì 1. Các trường hợp còn lại thì 2.",
  "ma-mot-nuoc": "Bốn số là hàng và cột của hai ô. In 1 nếu quân mã nhảy một nước từ ô này tới ô kia, nghĩa là một chiều lệch 1 và chiều kia lệch 2. Nếu không thì in 0.",
  "xuc-xac-nhieu-con": "Có a con xúc xắc, mỗi con hiện một mặt từ 1 đến 6. Đếm số cách để tổng các mặt đúng bằng b. Hai cách khác nhau nếu có một con hiện mặt khác. Thứ tự con giữ nguyên.",
  "hai-xuc-xac": "Tung hai con xúc xắc, mỗi con từ 1 đến 6. Đếm số cách để tổng hai mặt bằng n. Nếu n nhỏ hơn 2 hoặc lớn hơn 12 thì không có cách nào.",
  "oan-tu-ti-cap": "Xâu chỉ gồm a, b, c. Xét từng cặp không chồng nhau: vị trí 1 với 2, 3 với 4, và cứ thế. a thắng c, b thắng a, c thắng b. Đếm số cặp mà chữ bên trái thắng chữ bên phải. Nếu còn lẻ một chữ thì bỏ chữ đó.",
  "suc-chua-phong": "Xâu gồm chữ i và o. i là một bạn bước vào, o là một bạn bước ra. Nếu phòng đang trống thì chữ o không làm gì. Ghi lại số bạn đông nhất từng có trong phòng.",
  "ai-ve-truoc": "Hai bạn chạy quãng đường dài c. Bạn thứ nhất mỗi đơn vị thời gian chạy được a, bạn thứ hai chạy được b. Thời gian là số nguyên làm tròn lên của c chia vận tốc. In 1 nếu bạn thứ nhất về trước, in 2 nếu bạn thứ hai về trước, in 0 nếu hòa.",
  "chu-so-cuoi-bieu-thuc": "Tính a cộng với tích của b và c, rồi chỉ giữ chữ số hàng đơn vị.",
  "cham-boi-muoi": "Cộng dãy từ trái sang phải. Mỗi lần tổng đang có chia hết cho 10 thì đếm một lần. In số lần như vậy.",
  "dinh-collatz": "Bắt đầu từ n. Số chẵn thì chia 2, số lẻ lớn hơn 1 thì lấy 3 lần số đó rồi cộng 1. Lặp đến khi bằng 1. In số lớn nhất từng gặp, kể cả n.",
  "bot-uoc-rieng": "Ước riêng lớn nhất của một số lớn hơn 1 là ước lớn nhất và nhỏ hơn chính nó. Mỗi bước trừ đi ước đó. Với số 1 thì trừ 1. Đếm số bước để về 0.",
  "la-bai-cuoi": "Bộ bài gồm n lá, số từ 1 đến n, lá 1 ở trên cùng. Mỗi lượt bỏ lá trên cùng, rồi chuyển lá trên cùng mới xuống đáy. Lặp đến khi còn một lá. In số trên lá đó.",
  "so-vong-loai-chan": "Có n bạn. Mỗi vòng giữ lại một nửa, làm tròn lên, rồi tiếp tục với số bạn còn lại. Đếm số vòng cho đến khi còn đúng một bạn.",
  "nhay-dung-o": "Đứng ở ô đầu tiên của dãy. Mỗi lần đang ở một ô thì phải nhảy đúng bằng số ghi ở ô đó, về phía cuối dãy. Nhảy 0 ô thì kẹt. In 1 nếu có lúc đáp đúng ngay sau ô cuối, in 0 nếu không.",
  "nuoc-mua-trong-o": "Dãy số là độ cao các cột. Nước đọng trên một cột bằng mức thấp hơn trong hai bức tường cao nhất bên trái và bên phải, rồi trừ độ cao cột đó nếu còn dương. Cột ở hai đầu không đọng nước theo cách này vì một phía không có tường. In tổng nước.",
  "do-sau-ngoac": "Xâu chỉ có dấu ngoặc mở và ngoặc đóng. Độ sâu tăng khi gặp ngoặc mở và giảm khi gặp ngoặc đóng nếu độ sâu đang dương. In độ sâu lớn nhất từng đạt.",
  "them-ngoac-can": "Xâu chỉ có ngoặc mở và ngoặc đóng. Mỗi ngoặc đóng khi không có ngoặc mở tương ứng thì cần thêm một ngoặc mở. Cuối cùng, mỗi ngoặc mở còn thừa cần thêm một ngoặc đóng. In tổng số ngoặc cần thêm.",
  "giam-dan-mot-nua": "Bắt đầu từ n. Nếu số đang xét chẵn thì chia 2. Nếu lẻ và lớn hơn 1 thì bớt 1. Đếm số bước đến khi còn 1.",
  "dao-cum-k": "Chia dãy thành từng cụm k phần tử từ trái sang phải. Cụm cuối có thể ngắn hơn. Đảo mỗi cụm tại chỗ. Đếm số vị trí có giá trị khác với dãy ban đầu. Nếu k lớn hơn n thì đảo cả dãy một lần.",
  "may-mua-duoc": "Trong túi có k đồng. Đi lần lượt từng món. Món nào không đắt hơn số tiền còn lại thì mua, trừ tiền, và vẫn đi tiếp các món sau. Đếm số món mua được.",
  "pin-lam-viec": "Pin còn k đơn vị. Các việc nằm theo thứ tự, mỗi việc tốn đúng số năng lượng ghi trên dãy. Làm từ đầu đến khi việc kế tiếp tốn nhiều hơn pin còn lại thì dừng. Đếm số việc đã làm.",
  "den-xanh-do": "Đèn xanh trong a phút, rồi đỏ trong b phút, sau đó lặp lại. Tại phút thứ c, tính từ 0, đèn đang xanh nếu phần dư của c khi chia cho a cộng b nhỏ hơn a. In 1 nếu xanh, in 0 nếu đỏ.",
  "bong-nay-nua": "Bóng được thả từ độ cao n. Sau mỗi nhịp, độ cao mới bằng phần nguyên của một nửa độ cao cũ. Đếm số nhịp cho đến khi độ cao về 0.",
  "lech-khoi-goc": "Robot đứng ở 0 trên một đường thẳng không tường. R bước sang phải, L bước sang trái. In khoảng cách tới gốc sau cùng, là hiệu số bước phải và bước trái lấy số lớn trừ số nhỏ.",
  "ghep-cap-ke": "Lặp đi lặp lại: tìm hai số giống nhau đứng kề, bỏ cả hai và đếm một cặp, rồi dồn hàng lại. Một lượt có thể bỏ nhiều cặp không chồng nhau. Dừng khi không còn cặp kề nào. In số cặp đã bỏ.",
  "chia-bai-vong": "Có k người, đánh số từ 0. Lá bài trong dãy được phát lần lượt: lá đầu cho người 0, lá sau cho người 1, hết vòng thì quay lại người 0. In tổng giá trị những lá của người 0. Nếu k bằng 0 thì in 0.",
  "so-hang-tam-giac": "Cộng lần lượt 1, rồi 2, rồi 3. Dừng khi tổng không nhỏ hơn n. In số hạng vừa dùng, chính là số nguyên dương nhỏ nhất có tổng từ 1 đến đó không nhỏ hơn n.",
  "ve-goc-phong": "Robot ở góc phòng, hai tường chặn tại 0. r và u đi ra, l và d đi vào nhưng không xuyên tường. Mỗi lần sau một bước mà cả hai tọa độ cùng về 0 thì đếm một lần. In số lần đó.",
  "buoc-da-qua-k": "Các số là vị trí hòn đá theo thứ tự phải bước, xuất phát từ vị trí 0 trước hòn đầu. Được nhảy tối đa k. Nếu một hòn nằm trước hòn vừa đứng hoặc cách hơn k thì không qua được. In 1 nếu qua hết các hòn theo đúng thứ tự, in 0 nếu không.",
  "boc-den-du-k": "Bốc quà từ trái sang phải, mỗi lần cộng giá trị một món và đếm một món. Dừng khi tổng không nhỏ hơn k. Nếu bốc hết mà vẫn chưa đủ thì in 0. Ngược lại in số món đã bốc.",
  "xoay-trai-lay-dau": "Xoay dãy sang trái k lần, phần tử đầu chuyển xuống cuối. In phần tử đứng đầu sau khi xoay. Nếu k lớn hơn n thì chỉ phần dư khi chia cho n là số lần cần xoay.",
  "xoay-phai-lay-dau": "Xoay dãy sang phải k lần, phần tử cuối chuyển lên đầu. In phần tử đứng đầu sau khi xoay. Số lần thực sự là phần dư của k khi chia cho n.",
  "hai-nguoi-chay": "Đường vòng dài c. Hai bạn mỗi bước chạy a và b đơn vị, cùng xuất phát. In số bước dương nhỏ nhất để hai bạn lại đứng cùng một điểm. Nếu hai vận tốc chia cho c cùng dư thì in 0.",
  "dem-lan-lay-ra": "Xâu gồm i và o. i là đặt một vật vào chồng, o là lấy một vật ra nếu chồng không rỗng. Đếm số lần lấy ra thành công.",
  "dat-n-bang-cong-nhan": "Đang có số a. Mỗi bước được cộng 1 hoặc nhân 2, và không vượt quá b. In số bước ít nhất để thành đúng b. Nếu a lớn hơn b, hoặc a bằng b thì không cần bước khi a bằng b, in 0 khi không bắt đầu từ a nhỏ hơn b.",
  "doi-huong-di": "Xâu chỉ gồm R và L. Mỗi lần một chữ khác chữ liền trước thì tính là một lần đổi hướng. Chữ đầu tiên chưa phải đổi hướng. In số lần đổi.",
  "diem-nhan-doi": "Điểm bắt đầu bằng 0. Đọc xâu từ trái sang phải. Chữ a cộng thêm 1 điểm. Chữ b nhân đôi số điểm đang có. In điểm sau cùng.",
  "giam-theo-235": "Bắt đầu từ n. Nếu chia hết cho 2 thì chia 2, không thì nếu chia hết cho 3 thì chia 3, không thì nếu chia hết cho 5 thì chia 5, còn lại thì bớt 1. Đếm số bước đến khi còn 1.",
  "nguoi-dau-sau-k": "Có a bạn xếp hàng, số từ 1 đến a, bạn 1 đang đứng đầu. Mỗi lượt, bạn đứng đầu chuyển xuống cuối hàng. Sau b lượt, in số của bạn đang đứng đầu. Nếu b lớn hơn a thì chỉ tính phần dư khi chia cho a.",
  "doi-tien-viet": "Chỉ dùng các tờ 500000, 200000, 100000, 50000, 20000, 10000, 5000, 2000 và 1000. Luôn lấy tờ lớn nhất còn lấy được. Nếu còn tiền lẻ không đổi được thì in 0, không thì in số tờ.",
  "doi-xu-mot-nam": "Có các xu 25, 10, 5 và 1. Luôn lấy xu lớn nhất còn lấy được. Mọi số tiền đều đổi được. In số xu.",
  "doi-xu-bon-ba-mot": "Chỉ có xu 4, 3 và 1. Luôn lấy xu lớn nhất còn lấy được, dù cách này chưa chắc ít xu nhất. In số xu theo đúng quy tắc đó.",
  "sua-so-sau": "Được đổi đúng một chữ số 6 thành 9, chọn chữ 6 đứng trước nhất. Nếu không có chữ 6 thì giữ nguyên số. In số sau khi sửa.",
  "tich-be-ba": "Viết n thành tổng các số nguyên dương, n ít nhất là 2, sao cho tích các số đó lớn nhất. Cách làm là dùng thật nhiều số 3. Nếu n chia 3 dư 1 thì đổi một số 3 và số 1 thành hai số 2. In tích đó.",
  "chon-viec-ket-thuc-som": "Mỗi việc có lúc bắt đầu và lúc kết thúc, lúc bắt đầu nhỏ hơn lúc kết thúc. Sắp các việc theo lúc kết thúc sớm dần. Nhận một việc nếu nó bắt đầu không sớm hơn lúc việc vừa nhận kết thúc. Lúc kết thúc ban đầu là 0. In số việc nhận được.",
  "chon-luc-bat-dau-som": "Quy tắc này sắp việc theo lúc bắt đầu, không theo lúc kết thúc. Nhận việc nếu lúc bắt đầu không sớm hơn lúc việc vừa nhận kết thúc. Đây là quy tắc đã nêu, không phải cách tối ưu theo lúc kết thúc. In số việc nhận được.",
  "cap-doan-giao": "Hai đoạn giao nhau khi đoạn này bắt đầu trước lúc đoạn kia kết thúc và ngược lại. Chạm đúng một mốc thì chưa gọi là giao. Đếm số cặp đoạn giao nhau.",
  "san-tau-it-nhat": "Mỗi tàu vào sân lúc L và rời lúc R. Nếu một tàu đến đúng lúc tàu khác rời thì sân đó được dùng lại. Tìm số sân ít nhất để không có hai tàu cùng chiếm một sân.",
  "mot-viec-mot-ngay": "Mỗi việc chỉ làm được trong các ngày từ L đến trước R, và mỗi ngày chỉ làm một việc. Sắp việc theo ngày kết thúc. Với mỗi việc, chọn ngày còn trống sớm nhất trong khoảng đó. In số việc làm được.",
  "do-dai-doan-gop": "Gộp các đoạn nếu đoạn sau bắt đầu không muộn hơn lúc đoạn đang gộp kết thúc, kể cả chạm mốc. Độ dài một đoạn là lúc kết thúc trừ lúc bắt đầu. In tổng độ dài sau khi gộp.",
  "so-cum-doan": "Sắp đoạn theo lúc bắt đầu. Nếu đoạn sau bắt đầu không muộn hơn lúc cụm hiện tại kết thúc thì gộp vào cụm, kéo dài mốc kết thúc nếu cần. Nếu không thì mở cụm mới. In số cụm.",
  "chia-banh-cho-ban": "Dòng thứ hai là độ đói của từng bạn. Dòng thứ tư là kích thước từng chiếc bánh. Sắp bạn và bánh tăng dần. Mỗi bánh nhỏ nhất còn đủ độ đói thì phát cho bạn đói ít nhất chưa có bánh. In số bạn được bánh.",
  "chuot-tim-lo": "Dòng thứ hai là vị trí chuột. Dòng thứ tư là vị trí lỗ. Ghép theo thứ tự sau khi sắp cả hai dãy tăng dần, chỉ ghép đến hết dãy ngắn hơn. In khoảng cách lớn nhất trong các cặp đã ghép. Khoảng cách là hiệu hai vị trí, lấy số lớn trừ số nhỏ.",
  "viec-loi-nhat": "Dòng thứ hai là tiền công của từng việc. Dòng thứ tư là hạn của việc đó, hạn là số ngày dương. Làm việc tiền công cao trước. Mỗi việc chiếm một ngày không muộn hơn hạn và chưa có việc khác. In tổng tiền công nhận được.",
  "hai-thanh-pho": "Mỗi người có chi phí tới thành phố A ở dòng thứ hai và tới thành phố B ở dòng thứ tư, lấy theo dãy ngắn hơn. Gửi một nửa số người, làm tròn xuống, tới A. Chọn những người có chi phí A trừ chi phí B nhỏ nhất. Những người còn lại tới B. In tổng chi phí.",
  "tram-xang-mot-vong": "Dòng thứ hai là số lít đổ được ở mỗi trạm. Dòng thứ tư là số lít tốn để tới trạm sau, lấy cùng độ dài. Đi một vòng theo thứ tự. Nếu tổng lít đổ nhỏ hơn tổng lít tốn thì in 0. Ngược lại in số thứ tự trạm xuất phát, tính từ 1, để không bao giờ hết xăng giữa đường.",
  "thuyen-cho-it-nhat": "Mỗi thuyền chở được tối đa k và không quá hai người. Sắp cân nặng tăng dần. Người nhẹ nhất và người nặng nhất đi cùng nếu tổng không quá k, không thì người nặng đi một mình. In số thuyền.",
  "ke-sach-theo-thu-tu": "Sách phải xếp đúng thứ tự trong dãy. Mỗi kệ chứa được tối đa k. Xếp từ trái sang phải, đầy kệ hiện tại thì mở kệ mới. In số kệ.",
  "xep-thung-giam-dan": "Mỗi thùng chứa tối đa k. Sắp vật nặng trước. Mỗi vật bỏ vào thùng đầu tiên còn đủ chỗ. Không có thì mở thùng mới. In số thùng.",
  "thung-cho-rong-nhat": "Sắp vật nặng trước. Mỗi vật bỏ vào thùng còn đủ chỗ và đang trống nhiều nhất. Không có thì mở thùng mới. In số thùng. Sức mỗi thùng là k.",
  "ghep-que-go": "Mỗi bước lấy hai que ngắn nhất, ghép thành một que dài bằng tổng, và cộng tổng đó vào chi phí. Lặp đến khi còn một que. In tổng chi phí.",
  "cho-viec-ngan-nhat": "Làm việc ngắn trước. Người sau phải chờ hết các việc đã làm trước đó. In tổng thời gian chờ, không cộng thời gian đang làm.",
  "viec-xong-truoc-han": "Mọi việc phải xong không muộn hơn thời điểm k. Làm việc ngắn trước. Nhận thêm một việc nếu tổng thời gian vẫn không vượt k. In số việc làm được.",
  "hai-nhom-lech-nhau": "Sắp số lớn trước. Mỗi số bỏ vào nhóm đang có tổng nhỏ hơn, nếu bằng nhau thì bỏ vào nhóm thứ nhất. In hiệu hai tổng, lấy tổng lớn trừ tổng nhỏ.",
  "chia-luot-lon-nho": "Sắp số lớn trước. Lượt chẵn tính từ 0 cộng vào, lượt lẻ trừ đi. In kết quả. Người đi trước luôn nhận các số ở lượt chẵn.",
  "tong-k-so-lon": "Sắp dãy giảm dần. Cộng k số đầu. Nếu k lớn hơn số phần tử thì cộng cả dãy. In tổng đó.",
  "tong-xen-ke": "Sắp dãy giảm dần. Cộng các số ở vị trí 1, 3, 5, tính từ 1. In tổng đó.",
  "mua-hai-tang-mot": "Sắp giá giảm dần. Trong mỗi nhóm ba món, món rẻ nhất được tặng. Món đứng ở vị trí 3, 6, 9 tính từ 1 không phải trả. In số tiền phải trả.",
  "giam-gia-k-mon": "Sắp giá giảm dần. k món đầu, hoặc cả dãy nếu k lớn hơn, chỉ phải trả một nửa giá, lấy phần nguyên. Các món còn lại trả đủ. In tổng tiền.",
  "cap-tong-khong-vuot": "Sắp dãy tăng dần. Đếm số cặp hai vị trí khác nhau có tổng không vượt quá k. Hai con trỏ đi từ hai đầu.",
  "cap-tong-sat-k": "Sắp dãy tăng dần. Tìm tổng lớn nhất của hai vị trí khác nhau mà tổng không vượt quá k. Nếu không có cặp nào thì in 0.",
  "cap-hieu-khong-vuot": "Sắp dãy tăng dần. Đếm số cặp hai vị trí khác nhau mà số lớn trừ số nhỏ không vượt quá k.",
  "cua-so-phu-diem": "Sắp các điểm trên một đường. Tìm một đoạn dài không quá k phủ được nhiều điểm nhất. In số điểm đó.",
  "nhom-diem-gan-nhau": "Sắp các điểm tăng dần. Điểm đầu mở một nhóm. Nếu điểm sau cách điểm liền trước hơn k thì mở nhóm mới. In số nhóm.",
  "bo-den-du-tong": "Được bỏ bớt các số. Muốn tổng phần còn lại không vượt quá k và số lần bỏ ít nhất. Cách làm là bỏ số lớn trước. In số số đã bỏ.",
  "do-trai-k-so-nho": "Sắp dãy tăng dần. Lấy k số nhỏ nhất, hoặc cả dãy nếu k lớn hơn. In số lớn trừ số nhỏ trong nhóm vừa lấy.",
  "tong-lech-tung-cap": "Sắp dãy tăng dần. Ghép số thứ nhất với số thứ hai, số thứ ba với số thứ tư, và cứ thế. Nếu còn lẻ một số thì bỏ số đó. Mỗi cặp lấy số lớn trừ số nhỏ. In tổng các hiệu.",
  "cap-hai-dau-lon": "Sắp dãy tăng dần. Ghép số nhỏ nhất đang còn với số lớn nhất đang còn. Nếu còn một số thì nhóm đó chỉ có một số. In tổng lớn nhất trong các nhóm vừa ghép.",
  "nuot-da-nho": "Hành tinh có khối lượng ban đầu là k. Sắp các đá tăng dần. Nếu khối lượng không nhỏ hơn viên đá thì nuốt và cộng thêm đúng khối lượng viên đó. Nếu có viên không nuốt được thì in 0. Nuốt hết thì in 1.",
  "tong-lech-trung-vi": "Sắp dãy tăng dần. Số ở giữa, nếu số phần tử chẵn thì lấy số đứng ngay trước vị trí giữa, gọi là mốc. Với mỗi số, cộng hiệu so với mốc, lấy số lớn trừ số nhỏ. In tổng các hiệu.",
  "diem-hop-giua": "Sắp dãy tăng dần. Điểm họp là số đứng ở giữa. Nếu số phần tử chẵn thì lấy số đứng ngay trước vị trí giữa. In số đó.",
  "bu-len-so-lon": "Mỗi bước được tăng một số thêm 1. Muốn mọi số bằng số lớn nhất của dãy. In tổng số bước, bằng tổng của số lớn nhất trừ từng số.",
  "bu-den-boi": "Với mỗi số, nếu chưa chia hết cho k thì cộng thêm cho tới bội gần nhất của k phía trên. In tổng phần phải cộng.",
  "lai-mua-ban": "Mỗi ngày có một giá. Chỉ mua một lần rồi bán một lần sau đó. Nếu giá không bao giờ tăng sau ngày đã qua thì in 0. In phần lãi lớn nhất.",
  "chia-keo-theo-diem": "Mỗi bạn ít nhất một viên. Nếu điểm cao hơn bạn bên trái thì phải có nhiều kẹo hơn bạn đó. Nếu điểm cao hơn bạn bên phải thì cũng phải nhiều hơn. Đi một lượt trái sang phải rồi một lượt phải sang trái. In tổng số kẹo.",
  "tang-de-khac-nhau": "Sắp dãy tăng dần. Duyệt từ trái sang phải. Nếu số hiện tại không lớn hơn số đã chiếm trước đó thì tăng nó lên đúng bằng số đã chiếm cộng 1. In tổng phần đã tăng.",
  "chu-vi-tam-giac-lon": "Sắp dãy tăng dần. Tìm ba số đứng gần cuối nhất mà hai số nhỏ cộng lại lớn hơn số lớn. In chu vi, là tổng ba số. Nếu không có ba số như vậy thì in 0.",
  "lay-o-hai-dau": "Có đúng k lượt, hoặc hết dãy nếu k lớn hơn. Mỗi lượt lấy số ở đầu trái hoặc đầu phải, luôn lấy đầu đang lớn hơn. Nếu bằng nhau thì lấy đầu trái. In tổng đã lấy.",
  "bot-de-con-mot-nua": "Cần bỏ ít nhất một nửa số phần tử, làm tròn lên. Mỗi lần bỏ hết mọi phần tử mang cùng một giá trị. Ưu tiên giá trị xuất hiện nhiều trước. In số giá trị khác nhau đã bỏ.",
  "ghep-so-lon-nhat": "Ghép các số trong dãy thành một số. Sắp sao cho xâu của số này nối số kia lớn hơn khi đổi ngược hai số. Bỏ các chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "ghep-so-be-nhat": "Ghép các số thành một số nhỏ nhất. Sắp sao cho xâu của số này nối số kia nhỏ hơn khi đổi ngược. Bỏ chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "xoa-chu-so-cho-lon": "Xâu là một số, có thể có chữ 0. Được xóa đúng k chữ số. Xóa sao cho số còn lại lớn nhất, rồi bỏ chữ 0 đứng đầu. Nếu không còn chữ nào thì in 0.",
  "nhay-it-buoc-nhat": "Đứng ở ô đầu. Số ở một ô là tầm nhảy tối đa từ ô đó. Tìm số lần nhảy ít nhất để tới hoặc vượt ô cuối. Nếu không tới được thì in 0. Dãy một ô thì in 0.",
  "k-chuyen-som-nhat": "Mỗi máy ở dòng thứ hai làm một chuyến mất đúng số thời gian ghi trên đó. Cần hoàn thành k chuyến. Các máy chạy cùng lúc. In thời gian nhỏ nhất để tổng số chuyến không nhỏ hơn k.",
  "chia-doan-k-phan": "Cắt dãy thành không quá k đoạn liền nhau. Nếu k lớn hơn n thì mỗi phần tử một đoạn. Tìm cách cắt sao cho tổng lớn nhất của một đoạn là nhỏ nhất. In tổng đó.",
  "tui-the-bai": "Có k điểm năng lượng. Sắp thẻ tăng dần. Mua thẻ rẻ nếu đủ năng lượng, mất đúng giá thẻ và được 1 điểm. Nếu không mua được và đang có điểm, đồng thời còn thẻ hai phía, thì bán thẻ đắt nhất để lấy lại năng lượng và mất 1 điểm. In số điểm cao nhất từng có.",
  "may-chiu-tai-it": "Có k máy. Sắp việc nặng trước. Mỗi việc giao cho máy đang có tổng tải nhỏ nhất. In tổng tải của máy nặng nhất sau khi giao hết.",
  "nhay-tram-xa-nhat": "Các số là vị trí trạm, xuất phát từ 0. Mỗi bước nhảy được không quá k và phải đáp đúng một trạm hoặc điểm 0. Luôn nhảy xa nhất có thể. In số bước để tới trạm xa nhất. Nếu có khoảng trống lớn hơn k thì in 0.",
  "lech-phut-nho-nhat": "Các số là số phút trong ngày, từ 0 đến 1439. Nếu có hai mốc trùng nhau thì in 0. Nếu chỉ một mốc thì in 1440. Ngược lại sắp các mốc, kể cả khoảng từ mốc cuối vòng về mốc đầu qua hết một ngày 1440 phút. In khoảng nhỏ nhất.",
  "xep-chu-cach-nhau": "Xâu chữ thường. Có thể xếp lại các chữ. In 1 nếu xếp được để không có hai chữ giống nhau đứng kề. Điều này đúng khi chữ xuất hiện nhiều nhất không quá một nửa độ dài, làm tròn lên. Ngược lại in 0.",
  "doi-cho-de-xep": "Nếu có hai số bằng nhau thì in 0. Nếu mọi số khác nhau, hoán vị về dãy tăng dần bằng cách đổi các số chưa đứng đúng chỗ theo từng vòng. Số lần đổi ít nhất trong một vòng có t số là t trừ 1. In tổng số lần đổi.",
  "cap-cung-tinh-chan": "Hai số cùng chẵn hoặc cùng lẻ thì ghép được một cặp. Ghép nhiều nhất có thể. Số cặp bằng số chẵn chia 2, cộng số lẻ chia 2. In số cặp.",
  "dem-o-duong": "Bảng có các số tự nhiên. Ô dương là ô lớn hơn 0. Cần đếm những ô đó.",
  "dem-o-so-khong": "Đếm số ô mang giá trị 0 trên bảng.",
  "tong-moi-o": "Cộng giá trị của mọi ô trên bảng.",
  "o-to-nhat": "Tìm số lớn nhất xuất hiện trên bảng.",
  "o-be-nhat": "Tìm số nhỏ nhất xuất hiện trên bảng.",
  "dem-o-chan-tren-bang": "Số 0 cũng là số chẵn. Đếm số ô chẵn trên bảng.",
  "tong-dong-dau": "Chỉ cộng các ô ở dòng đầu tiên của bảng.",
  "tong-cot-mot": "Chỉ cộng các ô ở cột đầu tiên của bảng.",
  "dem-cap-bang-ngang": "Hai ô đứng cạnh nhau trên cùng một dòng và bằng nhau thì tính là một cặp. Đếm số cặp như vậy.",
  "dem-cap-bang-doc": "Hai ô đứng cạnh nhau trên cùng một cột và bằng nhau thì tính là một cặp. Đếm số cặp như vậy.",
  "khoang-manhattan": "Có hai ô (a, b) và (c, d) trên lưới, toạ độ là số tự nhiên. Khoảng cách đi ngang rồi dọc bằng hiệu hàng cộng hiệu cột, lấy số lớn trừ số nhỏ.",
  "so-lop-vien": "Một sân a hàng và b cột có thể bóc từng lớp viền. Số lớp bằng phần nguyên của cạnh ngắn hơn chia 2.",
  "o-giua-khi-le": "Nếu cả số hàng và số cột đều lẻ thì bảng có đúng một ô giữa. Khi đó in 1, nếu không thì in 0.",
  "quan-xe-chieu": "Bàn cờ a hàng a cột. Quân xe đứng ở hàng b cột c. Nếu ô đó không nằm trên bàn thì in 0. Ngược lại xe chiếu mọi ô khác cùng hàng hoặc cùng cột.",
  "vi-tri-ghe-hang": "Hàng ghế có c cột. Ghế hàng a, cột b được đánh số từ 1 theo từng hàng.",
  "tong-vien-bang": "Cộng các ô nằm trên bốn cạnh của bảng. Ô góc chỉ được cộng một lần.",
  "tong-cheo-xuoi": "Đường chéo xuôi gồm các ô mà số dòng bằng số cột, tính từ 1. Nếu bảng không vuông thì lấy đến hết cạnh ngắn.",
  "tong-cheo-nguoc": "Đường chéo ngược đi từ phải sang trái. Ở dòng i, lấy cột m trừ i, chỉ khi cột đó còn nằm trong bảng và dòng không vượt quá số cột.",
  "lech-hai-cheo": "Tính tổng chéo xuôi và tổng chéo ngược theo cùng quy ước với bảng chữ nhật. In hiệu của tổng lớn trừ tổng nhỏ.",
  "tong-phia-tren": "Cộng các ô có số cột lớn hơn số dòng. Những ô đó nằm phía trên đường chéo xuôi.",
  "tong-phia-duoi": "Cộng các ô có số dòng lớn hơn số cột. Những ô đó nằm phía dưới đường chéo xuôi.",
  "dem-dong-tang": "Một dòng tăng dần khi mỗi ô sau lớn hơn ô liền trước. Dòng một ô luôn được tính. Đếm số dòng tăng dần.",
  "dem-cot-tang": "Một cột tăng dần khi đi từ trên xuống, mỗi ô sau lớn hơn ô liền trên. Cột một ô luôn được tính.",
  "dem-dong-doi-xung": "Một dòng đối xứng khi đọc từ trái sang phải giống đọc từ phải sang trái. Đếm số dòng như vậy.",
  "tong-bon-goc-bang": "Cộng các ô ở bốn góc. Nếu bảng chỉ có một ô thì ô đó được tính một lần. Ô trùng góc không cộng hai lần.",
  "dem-duong-tren-vien": "Chỉ đếm các ô viền có giá trị lớn hơn 0.",
  "vi-tri-o-to": "Đánh số các ô từ 1 theo từng dòng, từ trái sang phải. In số thứ tự của ô lớn nhất đầu tiên.",
  "dem-o-bang-to": "Tìm giá trị lớn nhất rồi đếm có bao nhiêu ô mang đúng giá trị đó.",
  "hieu-o-to-be": "Lấy ô lớn nhất trên bảng trừ ô nhỏ nhất.",
  "tong-tru-o-to": "Cộng mọi ô rồi bỏ đi đúng một ô lớn nhất. Nếu có nhiều ô cùng lớn thì chỉ bỏ một ô.",
  "dem-dong-deu": "Một dòng đều nhau khi mọi ô trên dòng đó bằng nhau. Đếm số dòng như vậy.",
  "so-o-vuong-con": "Cộng mọi cạnh k từ 1 đến cạnh ngắn hơn.",
  "quan-vua-chieu": "Vua đứng ở hàng b cột c trên bàn a hàng a cột. Vua chiếu các ô kề cạnh hoặc kề góc, không tính ô đang đứng. Ô ngoài bàn thì in 0.",
  "nuoc-nhay-cua-ma": "Mã nhảy hình chữ L: một ô một hướng và hai ô hướng vuông góc. Đếm số nước còn rơi trên bàn a hàng a cột khi mã đứng ở hàng b cột c. Ô ngoài bàn thì in 0.",
  "quan-tuong-chieu": "Tượng đi chéo và không bị chặn vì bàn trống. Đếm số ô tượng chiếu được khi đứng ở hàng b cột c trên bàn vuông cạnh a. Ô ngoài bàn thì in 0.",
  "buoc-di-cua-vua": "Vua đi từ ô (a, b) tới ô (c, d). Mỗi bước đổi hàng hoặc cột hoặc cả hai đúng một đơn vị. Số bước ít nhất là hiệu lớn hơn trong hai hiệu hàng và hiệu cột.",
  "so-duong-di-xuong": "Từ ô góc trên bên trái chỉ được đi sang phải hoặc đi xuống. Đếm số cách tới ô góc dưới bên phải của sân a hàng b cột.",
  "so-o-lech-mau": "Bàn cờ tô ô dòng 1 cột 1 bằng 1, rồi xen kẽ 0 và 1. Ô dòng i cột j phải là 1 khi i cộng j chẵn, và là 0 khi i cộng j lẻ, với i và j tính từ 0. Đếm số ô trên bảng không đúng màu đó.",
  "dem-dong-co-so-0": "Đếm số dòng có ít nhất một ô bằng 0.",
  "vung-nghe-loa": "Loa đặt ở ô giữa sân. Mỗi phía có n ô, nên mỗi chiều có 2 nhân n cộng 1 ô. Số ô nghe được loa bằng bình phương của số ô trên một chiều.",
  "tong-ghe-mot-cot": "Hội trường có n hàng, mỗi hàng m ghế. Ghế đánh số từ 1 theo từng hàng, từ trái sang phải. Cột x gồm các ghế cùng vị trí trong mọi hàng.",
  "vung-di-bo": "Từ ô giữa, em chỉ được đi ngang hoặc dọc tổng cộng không quá n bước. Số ô đi tới, kể cả ô xuất phát, bằng 2 nhân n nhân (n cộng 1) rồi cộng 1.",
  "so-hinh-chu-nhat-con": "Trên lưới a hàng b cột, số hình chữ nhật con bằng tích của tổng 1 đến a với tổng 1 đến b.",
  "o-mau-den": "Bàn cờ a hàng b cột tô ô góc trên bên trái màu đen, rồi xen kẽ. Số ô đen nhiều hơn ô trắng đúng một ô khi cả hai chiều đều lẻ, và bằng nửa số ô khi một chiều chẵn. Công thức là (a nhân b cộng 1) chia lấy phần nguyên cho 2.",
  "duong-nho-nhat": "Đi từ ô góc trên bên trái tới ô góc dưới bên phải, mỗi bước chỉ sang phải hoặc xuống. Tìm tổng ô nhỏ nhất trên một đường đi.",
  "duong-lon-nhat": "Vẫn chỉ đi sang phải hoặc xuống, từ góc trên bên trái tới góc dưới bên phải. Lần này tìm tổng ô lớn nhất.",
  "so-manh-dat": "Ô lớn hơn 0 là đất, ô 0 là nước. Hai ô đất kề cạnh thuộc cùng một mảnh. Đếm số mảnh đất.",
  "chu-vi-manh-dat": "Mỗi ô đất có 4 cạnh. Hai ô đất kề nhau thì bớt 2 cạnh chung. Chu vi là số cạnh đất còn tiếp xúc với nước hoặc với ngoài bảng.",
  "ly-gio-cat": "Một ly giờ cát gồm 3 ô trên, 1 ô giữa và 3 ô dưới. Chỉ xét khi bảng có ít nhất 3 dòng và 3 cột. In tổng ly lớn nhất. Nếu bảng quá nhỏ thì in 0.",
  "quan-hau-chieu": "Hậu đi ngang, dọc và chéo như xe cộng tượng, trên bàn trống. Đếm số ô hậu chiếu được từ hàng b cột c của bàn vuông cạnh a. Ô ngoài bàn thì in 0.",
  "o-yen-ngua": "Ô yên ngựa là ô lớn nhất trên dòng của nó và nhỏ nhất trên cột của nó. Nếu có nhiều ô cùng giá trị thì ô bằng mức lớn của dòng và bằng mức nhỏ của cột vẫn được tính.",
  "dem-dong-giong-het": "Đếm số cặp dòng giống nhau hoàn toàn. Hai dòng chỉ được ghép một lần.",
  "dem-cot-giong-het": "Đếm số cặp cột giống nhau hoàn toàn, mỗi cặp tính một lần.",
  "bang-doi-xung-cheo": "Bảng đối xứng qua chéo xuôi khi số dòng bằng số cột và ô hàng i cột j luôn bằng ô hàng j cột i. In 1 nếu đúng, in 0 nếu không.",
  "ba-o-ngang": "Đếm số bộ ba ô dương đứng liền nhau trên cùng một dòng.",
  "ba-o-doc": "Đếm số bộ ba ô dương đứng liền nhau trên cùng một cột.",
  "o-nhin-tu-trai": "Nhìn từng dòng từ trái sang phải. Ô đầu tiên luôn thấy. Ô sau được thấy khi nó lớn hơn mọi ô đã thấy trên dòng đó.",
  "tich-o-duong": "Nhân mọi ô lớn hơn 0. Nếu không có ô nào lớn hơn 0 thì in 0.",
  "dem-o-cuc-dai": "Ô cực đại lớn hơn mọi ô kề cạnh. Ô ở mép chỉ so với những ô kề còn nằm trong bảng. Ô không có ô kề vẫn được tính.",
  "dong-toan-duong": "Đếm số dòng mà mọi ô đều lớn hơn 0.",
  "tong-hai-duong-cheo": "Cộng các ô thuộc chéo xuôi hoặc chéo ngược. Ô nằm trên cả hai đường chỉ được cộng một lần.",
  "dem-cot-toan-0": "Đếm số cột mà mọi ô đều bằng 0.",
  "dem-cot-co-duong": "Đếm số cột có ít nhất một ô lớn hơn 0.",
  "tong-chu-dau-cuoi": "Lấy chữ số tận cùng bên trái và chữ số tận cùng bên phải của n rồi cộng hai chữ số ấy.",
  "tong-vuot-truoc": "Đi từ số thứ hai. Nếu số đang xét lớn hơn số đứng ngay trước nó thì cộng số đang xét vào tổng. Số đầu không cộng.",
  "vi-tri-bat-giam": "Tìm vị trí đầu tiên, tính từ 1, mà số ở đó nhỏ hơn số đứng ngay trước. Nếu dãy không chỗ nào giảm thì in 0.",
  "dem-xuat-hien-mot": "Trong dãy, đếm những giá trị xuất hiện đúng một lần. Giá trị lặp lại từ hai lần trở lên thì không đếm.",
  "dem-doi-huong": "Nhìn ba số liền nhau. Nếu số giữa không bằng hai số bên và hướng đi đổi từ tăng sang giảm hoặc từ giảm sang tăng thì đếm một lần.",
  "so-cum-lien": "Một cụm là đoạn dài nhất gồm cùng một chữ đứng liền. Đếm có bao nhiêu cụm như thế trong xâu.",
  "doan-khac-dai": "Tìm đoạn con liền nhau dài nhất mà không có chữ nào lặp lại trong đoạn đó. In độ dài đoạn tìm được.",
  "tu-chu-kep": "Một từ có chữ kép khi có hai chữ giống nhau đứng liền, như aa hoặc bb. Đếm số từ như thế trong câu.",
  "tong-chu-chan-n": "Tách từng chữ số của n. Chỉ cộng các chữ số chẵn. Chữ số lẻ bỏ qua. Nếu không có chữ số chẵn thì in 0.",
  "dem-chu-khac-n": "Xét các chữ số xuất hiện trong n. Mỗi chữ số khác nhau chỉ tính một lần, dù viết nhiều lần.",
  "uoc-le-lon": "Cứ chia hết cho 2 thì chia đôi n. Khi không còn chia hết cho 2, số còn lại chính là ước lẻ lớn nhất.",
  "chenh-chu-ke": "Lấy từng cặp chữ số đứng cạnh nhau trong n. Cộng độ chênh của mỗi cặp, là chữ số lớn hơn trừ chữ số nhỏ hơn. Số có một chữ số thì không có cặp nào, kết quả bằng 0.",
  "so-lon-khong-lap": "Tìm số lớn nhất không vượt quá n mà các chữ số đôi một khác nhau. Đi lùi từ n, số nào lặp chữ số thì bỏ qua.",
  "chu-so-nhieu": "Đếm số lần mỗi chữ số từ 0 đến 9 xuất hiện trong n. Chọn chữ số xuất hiện nhiều lần nhất. Nếu hòa thì lấy chữ số nhỏ hơn.",
  "tong-chu-vi-le": "Đánh số vị trí chữ số từ trái sang, bắt đầu bằng 1. Cộng các chữ số đứng ở vị trí lẻ. Vị trí chẵn không cộng.",
  "den-nhay-luot": "Có a bóng đèn, lúc đầu đều tắt. Lượt t, với t từ 1 đến b, bật hoặc tắt mọi đèn có số chia hết cho t. Đèn đang tắt thì bật, đang bật thì tắt. In số đèn còn bật sau lượt b.",
  "so-ngay-doc-them": "Còn a trang. Ngày đầu đọc b trang, mỗi ngày sau đọc nhiều hơn ngày trước đúng một trang. Đếm số ngày để đọc hết.",
  "so-cap-cung-gia": "Các món có giá là số từ 1 đến 40. Ghép mỗi hai món cùng giá thành một cặp. Một món chỉ vào một cặp. In số cặp ghép được.",
  "lon-nhat-cheo": "Trên bảng n dòng m cột, xét các ô có số dòng bằng số cột. Chọn số lớn nhất trong các ô đó.",
};

export function explainGoc(id: string, input: string, output: string): string {
  const data = input.trim().replace(/\n/g, ' ');
  const result = output.trim().replace(/\n/g, ' | ');
  const walk = walkGoc(WALK[id] || 'gen', input, output);
  const rule = (RULE[id] || '').trim();
  const extra = rule ? rule : 'Giữ đúng quy tắc của đề, không đổi các số đã cho.';
  return `${walk} ${extra} Với dữ liệu ${data}, kết quả là ${result}.`;
}

export function solveGoc(id: string, input: string): string {
  switch (id) {
    case "tong-1-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n * (n + 1n) / 2n;
return String(out);
    }
    case "tong-chan-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const k = n / 2n; const out = k * (k + 1n);
return String(out);
    }
    case "bi-van-le": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const k = (n + 1n) / 2n; const out = k * k;
return String(out);
    }
    case "tong-binh-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n * (n + 1n) * (2n * n + 1n) / 6n;
return String(out);
    }
    case "tong-lap-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const s = n * (n + 1n) / 2n; const out = s * s;
return String(out);
    }
    case "giai-thua": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let p = 1n; for (let i = 1n; i <= n; i++) p *= i; const out = p;
return String(out);
    }
    case "uoc-chung-lon": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let x = a, y = b; while (y) { const t = x % y; x = y; y = t; } const out = x;
return String(out);
    }
    case "boi-chung-nho": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let x = a, y = b; while (y) { const t = x % y; x = y; y = t; } const out = (a === 0n || b === 0n) ? 0n : (a / x) * b;
return String(out);
    }
    case "la-so-nguyen-to": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ok = n >= 2n ? 1n : 0n; let i = 2n; while (ok === 1n && i * i <= n) { if (n % i === 0n) ok = 0n; i++; } const out = ok;
return String(out);
    }
    case "dem-nguyen-to-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let s = 0n; for (let x = 2n; x <= n; x++) s += P(x); const out = s;
return String(out);
    }
    case "nguyen-to-thu-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let need = n; let x = 1n; while (need) { x += 1n; let ok = 1n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) { ok = 0n; break; } if (ok === 1n) need -= 1n; } const out = x;
return String(out);
    }
    case "tong-nguyen-to-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const Q = (x) => { if (x < 2n) return false; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return false; return true; }; let s = 0n; for (let x = 2n; x <= n; x++) if (Q(x)) s += x; const out = s;
return String(out);
    }
    case "uoc-nt-lon-nhat": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let ans = 1n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { ans = i; while (x % i === 0n) x /= i; } else i++; } if (x > 1n) ans = x; const out = ans;
return String(out);
    }
    case "uoc-nt-nho-nhat": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ans = n; if (n === 1n) ans = 1n; else { for (let i = 2n; i * i <= n; i++) if (n % i === 0n) { ans = i; break; } } const out = ans;
return String(out);
    }
    case "dem-thua-so-lap": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let c = 0n; let i = 2n; while (i * i <= x) { while (x % i === 0n) { x /= i; c++; } i++; } if (x > 1n) c++; const out = c;
return String(out);
    }
    case "dem-thua-so-khac-nhau": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let c = 0n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { c++; while (x % i === 0n) x /= i; } i++; } if (x > 1n) c++; const out = c;
return String(out);
    }
    case "la-so-chinh-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let lo = 0n; let hi = n; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= n) lo = mid; else hi = mid - 1n; } const out = lo * lo === n ? 1n : 0n;
return String(out);
    }
    case "la-luy-thua-cua-hai": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = (n > 0n && (n & (n - 1n)) === 0n) ? 1n : 0n;
return String(out);
    }
    case "so-lan-chia-het-cho-hai": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x % 2n === 0n && x > 0n) { x /= 2n; c++; } const out = c;
return String(out);
    }
    case "can-bac-hai-nguyen": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let lo = 0n; let hi = n; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= n) lo = mid; else hi = mid - 1n; } const out = lo;
return String(out);
    }
    case "tong-cac-chu-so": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; let x = n; while (x) { s += x % 10n; x /= 10n; } const out = s;
return String(out);
    }
    case "dem-so-chu-so": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = BigInt(n.toString().length);
return String(out);
    }
    case "chu-so-lon-nhat": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let m = 0n; for (const ch of n.toString()) { const d = BigInt(ch); if (d > m) m = d; } const out = m;
return String(out);
    }
    case "chu-so-nho-nhat": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let m = 9n; let seen = false; for (const ch of n.toString()) { const d = BigInt(ch); if (!seen || d < m) { m = d; seen = true; } } const out = m;
return String(out);
    }
    case "tich-chu-so-khac-0": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let p = 1n; for (const ch of n.toString()) if (ch !== '0') p *= BigInt(ch); const out = p;
return String(out);
    }
    case "so-dao-chieu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = BigInt(n.toString().split('').reverse().join('') || '0');
return String(out);
    }
    case "so-doc-xuoi-nguoc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const s = n.toString(); const out = s === s.split('').reverse().join('') ? 1n : 0n;
return String(out);
    }
    case "dem-chu-so-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (const ch of n.toString()) if (Number(ch) % 2 === 0) c++; const out = c;
return String(out);
    }
    case "chu-so-ben-trai": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = BigInt(n.toString()[0]);
return String(out);
    }
    case "chu-so-hang-don-vi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n % 10n;
return String(out);
    }
    case "lech-hai-nua": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const s = n.toString(); const h = Math.floor(s.length / 2); let trai = 0n; let phai = 0n; for (let i = 0; i < h; i++) trai += BigInt(s[i]); for (let i = s.length - h; i < s.length; i++) phai += BigInt(s[i]); const out = trai > phai ? trai - phai : phai - trai;
return String(out);
    }
    case "den-long-trung-thu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], c = ps[1], n = ps[2];
const out = (a % 10n) * modPow(c, n, 10n) % 10n;
return String(out);
    }
    case "so-bao-danh": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const q = n / 4n; const r = n % 4n; const out = r === 0n ? 10n * (q - 1n) + 9n : r === 1n ? 10n * q + 1n : r === 2n ? 10n * q + 3n : 10n * q + 7n;
return String(out);
    }
    case "chia-cam": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ans = 0n; for (let d = 9n; d >= 2n; d--) if (n % d === 0n) { ans = d; break; } const out = ans;
return String(out);
    }
    case "chu-so-day-lien": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let left = n; let length = 1n; let count = 9n; let start = 1n; while (left > length * count) { left -= length * count; length += 1n; count *= 10n; start *= 10n; } const idx = left - 1n; const num = start + idx / length; const out = BigInt(num.toString()[Number(idx % length)]);
return String(out);
    }
    case "tong-boi-3-hoac-5": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const m3 = n / 3n; const m5 = n / 5n; const m15 = n / 15n; const out = 3n * m3 * (m3 + 1n) / 2n + 5n * m5 * (m5 + 1n) / 2n - 15n * m15 * (m15 + 1n) / 2n;
return String(out);
    }
    case "buoc-collatz": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x > 1n) { x = x % 2n === 0n ? x / 2n : 3n * x + 1n; c++; } const out = c;
return String(out);
    }
    case "tong-uoc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { s += i; if (i * i !== n) s += n / i; } const out = s;
return String(out);
    }
    case "tong-uoc-thuc-su": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { if (i < n) s += i; const j = n / i; if (j < n && j !== i) s += j; } const out = s;
return String(out);
    }
    case "so-hoan-hao": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { if (i < n) s += i; const j = n / i; if (j < n && j !== i) s += j; } const out = s === n && n > 1n ? 1n : 0n;
return String(out);
    }
    case "phi-euler": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let r = n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { r = r / i * (i - 1n); while (x % i === 0n) x /= i; } i++; } if (x > 1n) r = r / x * (x - 1n); const out = r;
return String(out);
    }
    case "so-khong-cuoi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let p = 5n; while (p <= n) { c += n / p; p *= 5n; } const out = c;
return String(out);
    }
    case "xor-tu-1-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const r = n % 4n; const out = r === 0n ? n : r === 1n ? 1n : r === 2n ? n + 1n : 0n;
return String(out);
    }
    case "so-bit-mot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x) { c += x & 1n; x >>= 1n; } const out = c;
return String(out);
    }
    case "do-dai-nhi-phan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x) { c++; x >>= 1n; } const out = c;
return String(out);
    }
    case "tong-chu-so-binh": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (const ch of (n * n).toString()) s += BigInt(ch); const out = s;
return String(out);
    }
    case "tong-chu-so-lap": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 1n + (n - 1n) % 9n;
return String(out);
    }
    case "so-lan-nhan-chu-so": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x > 9n) { let p = 1n; for (const ch of x.toString()) p *= BigInt(ch); x = p; c++; } const out = c;
return String(out);
    }
    case "so-hanh-phuc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; const seen = new Set(); while (x > 1n && !seen.has(String(x))) { seen.add(String(x)); let s = 0n; for (const ch of x.toString()) { const d = BigInt(ch); s += d * d; } x = s; } const out = x === 1n ? 1n : 0n;
return String(out);
    }
    case "so-chia-het-tong-chu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (const ch of n.toString()) s += BigInt(ch); const out = s !== 0n && n % s === 0n ? 1n : 0n;
return String(out);
    }
    case "so-tu-hinh": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const sq = (n * n).toString(); const t = n.toString(); const out = sq.endsWith(t) ? 1n : 0n;
return String(out);
    }
    case "la-lap-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let r = 0n; while ((r + 1n) * (r + 1n) * (r + 1n) <= n) r++; const out = r * r * r === n ? 1n : 0n;
return String(out);
    }
    case "fibonacci-thu-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let a = 1n; let b = 1n; if (n > 2n) { for (let i = 3n; i <= n; i++) { const t = a + b; a = b; b = t; } } const out = b;
return String(out);
    }
    case "tong-fibonacci": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let a = 1n; let b = 1n; let s = 0n; for (let i = 0n; i < n; i++) { s += a; const t = a + b; a = b; b = t; } const out = s;
return String(out);
    }
    case "to-hop": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let p = 1n; if (b > a) p = 0n; else { for (let i = 0n; i < b; i++) p = p * (a - i) / (i + 1n); } const out = p;
return String(out);
    }
    case "so-catalan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let out = 1n; if (n > 1n) { const m = n - 1n; let p = 1n; for (let i = 0n; i < m; i++) p = p * (2n * m - i) / (i + 1n); out = p / n; }
return String(out);
    }
    case "so-xep-lech": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let out = 0n; if (n > 1n) { let a = 1n; let b = 0n; for (let i = 2n; i <= n; i++) { const nb = (i - 1n) * (a + b); a = b; b = nb; } out = b; }
return String(out);
    }
    case "chu-so-trang-sach": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ans = 0n; let length = 1n; let start = 1n; while (start <= n) { let end = start * 10n - 1n; if (end > n) end = n; ans += (end - start + 1n) * length; start *= 10n; length += 1n; } const out = ans;
return String(out);
    }
    case "ga-va-cho": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = (b % 2n !== 0n || b > 4n * a || b < 2n * a) ? 0n : 2n * a - b / 2n;
return String(out);
    }
    case "thuong-nguyen": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = b === 0n ? 0n : a / b;
return String(out);
    }
    case "so-du": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = b === 0n ? 0n : a % b;
return String(out);
    }
    case "luy-thua-nho": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let p = 1n; if (b === 0n) p = 1n; else { for (let i = 0n; i < b; i++) p *= a; } const out = p;
return String(out);
    }
    case "chu-so-cuoi-luy-thua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = modPow(a, b, 10n);
return String(out);
    }
    case "phut-trong-ngay": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = h * 60n + m;
return String(out);
    }
    case "giay-trong-ngay": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = h * 3600n + m * 60n;
return String(out);
    }
    case "muon-gio-chao-co": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const now = h * 60n + m; const out = now <= 420n ? 0n : now - 420n;
return String(out);
    }
    case "phut-toi-gio-sau": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = m === 0n ? 0n : 60n - m;
return String(out);
    }
    case "buoi-chieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = h >= 12n ? 1n : 0n;
return String(out);
    }
    case "tong-chu-so-dong-ho": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = h / 10n + h % 10n + m / 10n + m % 10n;
return String(out);
    }
    case "phut-ke-tiep": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = m + 1n === 60n ? String((h + 1n) % 24n) + ' 0' : String(h) + ' ' + String(m + 1n);
return String(out);
    }
    case "phut-lien-truoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1];
const out = m > 0n ? String(h) + ' ' + String(m - 1n) : h > 0n ? String(h - 1n) + ' 59' : '23 59';
return String(out);
    }
    case "cong-phut-trong-ngay": {
const ps = input.trim().split(/\s+/).map(BigInt); const h = ps[0], m = ps[1], k = ps[2];
const total = (h * 60n + m + k) % (24n * 60n); const out = String(total / 60n) + ' ' + String(total % 60n);
return String(out);
    }
    case "gio-phut-tu-phut": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = String(n / 60n) + ' ' + String(n % 60n);
return String(out);
    }
    case "dem-o-lai": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = BigInt(doy(d2, m2) - doy(d1, m1));
return String(out);
    }
    case "ngay-ca-hai-dau": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = BigInt(doy(d2, m2) - doy(d1, m1) + 1);
return String(out);
    }
    case "ngay-thu-trong-nam": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = BigInt(doy(d2, m2));
return String(out);
    }
    case "ngay-con-trong-nam": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = BigInt(365 - doy(d2, m2));
return String(out);
    }
    case "cung-mot-thang": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = m1 === m2 ? 1 : 0;
return String(out);
    }
    case "so-thang-di-qua": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const out = BigInt(m2 - m1);
return String(out);
    }
    case "thang-ba-muoi-mot": {
const ps = input.trim().split(/\s+/).map(Number); const d1 = ps[0], m1 = ps[1], d2 = ps[2], m2 = ps[3];
const big = new Set([1, 3, 5, 7, 8, 10, 12]); let c = 0; for (let m = m1; m <= m2; m++) if (big.has(m)) c++; const out = BigInt(c);
return String(out);
    }
    case "thu-cua-ngay": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const md = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; const day = Number(a); const month = Number(b); const w = Number(c); let out = 0n; if (month >= 1 && month <= 12 && day >= 1 && day <= md[month]) { let s = day; for (let i = 1; i < month; i++) s += md[i]; out = BigInt((w + s - 1) % 7); }
return String(out);
    }
    case "so-tiet-giua-hai-gio": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const ok = (h, m) => h <= 23n && m <= 59n; let out = 0n; if (ok(a, b) && ok(c, d)) { const t1 = a * 60n + b; const t2 = c * 60n + d; if (t2 >= t1) out = (t2 - t1) / 45n; }
return String(out);
    }
    case "tien-thua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a < b ? 0n : a - b;
return String(out);
    }
    case "tong-ba-mon": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = a + b + c;
return String(out);
    }
    case "giam-gia-co-tran": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let giam = a * b / 100n; if (giam > c) giam = c; if (giam > a) giam = a; const out = a - giam;
return String(out);
    }
    case "tien-thue": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a + a * b / 100n;
return String(out);
    }
    case "lam-tron-nghin": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = (n + 500n) / 1000n * 1000n;
return String(out);
    }
    case "doi-km-ra-met": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a * 1000n + b;
return String(out);
    }
    case "dien-tich-san": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a * b;
return String(out);
    }
    case "chu-vi-san": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = 2n * (a + b);
return String(out);
    }
    case "the-tich-hop": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = a * b * c;
return String(out);
    }
    case "dien-tich-manh-vuon": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a * b / 2n;
return String(out);
    }
    case "chu-vi-tam-giac": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (a + b > c && a + c > b && b + c > a) ? a + b + c : 0n;
return String(out);
    }
    case "trung-binh-hai-ban": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = (a + b) / 2n;
return String(out);
    }
    case "trung-binh-ba-ban": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (a + b + c) / 3n;
return String(out);
    }
    case "mon-cao-nhat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let m = a; if (b > m) m = b; if (c > m) m = c; const out = m;
return String(out);
    }
    case "mon-thap-nhat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let m = a; if (b < m) m = b; if (c < m) m = c; const out = m;
return String(out);
    }
    case "lech-ba-mon": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let hi = a; let lo = a; for (const x of [b, c]) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;
return String(out);
    }
    case "diem-o-giua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let x = a; let y = b; let z = c; if (x > y) { const t = x; x = y; y = t; } if (y > z) { const t = y; y = z; z = t; } if (x > y) { const t = x; x = y; y = t; } const out = y;
return String(out);
    }
    case "so-mon-dat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (a >= 5n ? 1n : 0n) + (b >= 5n ? 1n : 0n) + (c >= 5n ? 1n : 0n);
return String(out);
    }
    case "ngay-cua-thang": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const md = [0n, 31n, 28n, 31n, 30n, 31n, 30n, 31n, 31n, 30n, 31n, 30n, 31n]; const out = n >= 1n && n <= 12n ? md[Number(n)] : 0n;
return String(out);
    }
    case "quy-cua-thang": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n >= 1n && n <= 12n ? (n - 1n) / 3n + 1n : 0n;
return String(out);
    }
    case "dien-hinh-vuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n * n;
return String(out);
    }
    case "the-tich-khoi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n * n * n;
return String(out);
    }
    case "chu-vi-hinh-vuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 4n * n;
return String(out);
    }
    case "vien-gach-san": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let out = 0n; if (a === 0n || b === 0n) out = 0n; else if (a === 1n || b === 1n) out = a * b; else out = (a + b - 2n) * 2n;
return String(out);
    }
    case "o-giua-san": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const aa = a < 2n ? 0n : a - 2n; const bb = b < 2n ? 0n : b - 2n; const out = aa * bb;
return String(out);
    }
    case "ngay-doc-xong": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a === 0n ? 0n : (b + a - 1n) / a;
return String(out);
    }
    case "thung-son": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = c === 0n ? 0n : (a * b + c - 1n) / c;
return String(out);
    }
    case "so-vien-gach-lat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = c === 0n ? 0n : ((a + c - 1n) / c) * ((b + c - 1n) / c);
return String(out);
    }
    case "lich-truc-nhat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a === 0n || b === 0n ? 0n : (b - 1n) % a + 1n;
return String(out);
    }
    case "mua-hai-loai": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let out = 0n; if (b !== 0n && c !== 0n) { let x = 0n; while (x * b <= a) { const y = (a - x * b) / c; if (x + y > out) out = x + y; x++; } }
return String(out);
    }
    case "du-tien-mua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a >= b ? 1n : 0n;
return String(out);
    }
    case "du-cho-ngoi": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = a * b >= c ? 1n : 0n;
return String(out);
    }
    case "thieu-cho-ngoi": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const need = a * b; const out = c <= need ? 0n : c - need;
return String(out);
    }
    case "diem-cong-toi-da": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const s = a + b; const out = s > 10n ? 10n : s;
return String(out);
    }
    case "phan-tram-dat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = b === 0n ? 0n : a * 100n / b;
return String(out);
    }
    case "chenh-hai-ban": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a > b ? a - b : b - a;
return String(out);
    }
    case "ai-cao-hon": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a > b ? 1n : b > a ? 2n : 0n;
return String(out);
    }
    case "tien-ve-xe": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a * 20000n + b * 10000n;
return String(out);
    }
    case "gia-cuoc-taxi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 8000n + n * 12000n;
return String(out);
    }
    case "giam-khi-mua-nhieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = a >= 10n ? a * b / 2n : a * b;
return String(out);
    }
    case "tien-phat-sach": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const t = n * 1000n; const out = t > 20000n ? 20000n : t;
return String(out);
    }
    case "nen-thong-nhau": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let out = a; if (b > 1n) { let stub = a; while (stub >= b) { const made = stub / b; out += made; stub = stub % b + made; } }
return String(out);
    }
    case "ech-len-gieng": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let out = 0n; if (a >= c) out = (c === 0n && a === 0n) ? 0n : 1n; else if (a > b) { const net = a - b; out = (c - a + net - 1n) / net + 1n; }
return String(out);
    }
    case "so-coc-hang-rao": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = b === 0n ? 0n : a / b + 1n;
return String(out);
    }
    case "so-nhat-cat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const p = b === 0n ? 0n : a / b; const out = p === 0n ? 0n : p - 1n;
return String(out);
    }
    case "tong-day-so": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) s += x; const out = s;
return String(out);
    }
    case "so-lon-nhat-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = a[0]; for (const x of a) if (x > m) m = x; const out = m;
return String(out);
    }
    case "so-nho-nhat-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = a[0]; for (const x of a) if (x < m) m = x; const out = m;
return String(out);
    }
    case "dem-so-chan-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) if (x % 2n === 0n) c++; const out = c;
return String(out);
    }
    case "tong-so-chan-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) if (x % 2n === 0n) s += x; const out = s;
return String(out);
    }
    case "hieu-lon-nho": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let hi = a[0]; let lo = a[0]; for (const x of a) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;
return String(out);
    }
    case "day-tang-chat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ok = 1n; for (let i = 1; i < a.length; i++) if (a[i] <= a[i - 1]) ok = 0n; const out = ok;
return String(out);
    }
    case "dem-cap-tang-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] > a[i - 1]) c++; const out = c;
return String(out);
    }
    case "dem-cap-giam-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] < a[i - 1]) c++; const out = c;
return String(out);
    }
    case "dem-cap-bang-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i < a.length; i++) if (a[i] === a[i - 1]) c++; const out = c;
return String(out);
    }
    case "doan-bang-dai-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = 1n; let cur = 1n; for (let i = 1; i < a.length; i++) { cur = a[i] === a[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;
return String(out);
    }
    case "dem-doan-bang": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 1n; for (let i = 1; i < a.length; i++) if (a[i] !== a[i - 1]) c++; const out = c;
return String(out);
    }
    case "tong-lech-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (let i = 1; i < a.length; i++) s += a[i] > a[i - 1] ? a[i] - a[i - 1] : a[i - 1] - a[i]; const out = s;
return String(out);
    }
    case "loi-ban-ve": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = 0n; let low = a[0]; for (let i = 1; i < a.length; i++) { const x = a[i]; if (x > low && x - low > best) best = x - low; if (x < low) low = x; } const out = best;
return String(out);
    }
    case "ky-luc-cao": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = -1n; let c = 0n; for (const x of a) if (x > best) { c++; best = x; } const out = c;
return String(out);
    }
    case "co-so-trung": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const seen = new Set(); let ok = 0n; for (const x of a) { const t = String(x); if (seen.has(t)) ok = 1n; seen.add(t); } const out = ok;
return String(out);
    }
    case "dem-so-khac-nhau": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const seen = new Set(a.map((x) => String(x))); const out = BigInt(seen.size);
return String(out);
    }
    case "gia-tri-xuat-hien-nhieu": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const cnt = new Map(); for (const x of a) cnt.set(String(x), (cnt.get(String(x)) ?? 0n) + 1n); let best = a[0]; let freq = 0n; for (const x of a) { const f = cnt.get(String(x)) ?? 0n; if (f > freq || (f === freq && x < best)) { freq = f; best = x; } } const out = best;
return String(out);
    }
    case "so-lan-nhieu-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const cnt = new Map(); let best = 0n; for (const x of a) { const f = (cnt.get(String(x)) ?? 0n) + 1n; cnt.set(String(x), f); if (f > best) best = f; } const out = best;
return String(out);
    }
    case "tong-binh-moi-so": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) s += x * x; const out = s;
return String(out);
    }
    case "tich-khac-khong": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let p = 1n; let seen = 0n; for (const x of a) if (x !== 0n) { p *= x; seen = 1n; } const out = seen ? p : 0n;
return String(out);
    }
    case "vi-tri-dau-tien": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ans = 0n; for (let i = 0; i < a.length; i++) if (a[i] === k) { ans = BigInt(i + 1); break; } const out = ans;
return String(out);
    }
    case "vi-tri-cuoi-cung": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ans = 0n; for (let i = 0; i < a.length; i++) if (a[i] === k) ans = BigInt(i + 1); const out = ans;
return String(out);
    }
    case "phan-tu-thu-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const out = k >= 1n && k <= BigInt(a.length) ? a[Number(k) - 1] : 0n;
return String(out);
    }
    case "dem-lon-hon-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) if (x > k) c++; const out = c;
return String(out);
    }
    case "dem-bang-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) if (x === k) c++; const out = c;
return String(out);
    }
    case "dem-chia-het-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; if (k !== 0n) for (const x of a) if (x % k === 0n) c++; const out = c;
return String(out);
    }
    case "so-lon-thu-hai": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = -1n; let second = -1n; for (const x of a) { if (x > best) { second = best; best = x; } else if (x !== best && x > second) second = x; } const out = second < 0n ? 0n : second;
return String(out);
    }
    case "so-nho-thu-hai": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = -1n; let second = -1n; let started = false; for (const x of a) { if (!started || x < best) { second = best; best = x; started = true; } else if (x !== best && (second < 0n || x < second)) second = x; } const out = second < 0n ? 0n : second;
return String(out);
    }
    case "tong-hai-so-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let b = -1n; let s = -1n; for (const x of a) { if (b < 0n || x >= b) { s = b; b = x; } else if (s < 0n || x > s) s = x; } const out = s < 0n ? b : b + s;
return String(out);
    }
    case "tich-hai-so-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let b = -1n; let s = -1n; for (const x of a) { if (b < 0n || x >= b) { s = b; b = x; } else if (s < 0n || x > s) s = x; } const out = s < 0n ? 0n : b * s;
return String(out);
    }
    case "tong-vi-tri-le": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (let i = 0; i < a.length; i++) if ((i + 1) % 2 === 1) s += a[i]; const out = s;
return String(out);
    }
    case "trung-binh-nguyen-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) s += x; const out = s / BigInt(a.length);
return String(out);
    }
    case "dem-bang-so-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = a[0]; for (const x of a) if (x > m) m = x; let c = 0n; for (const x of a) if (x === m) c++; const out = c;
return String(out);
    }
    case "tong-bo-so-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; let m = a[0]; for (const x of a) { s += x; if (x > m) m = x; } const out = s - m;
return String(out);
    }
    case "khoang-cach-hai-dau": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = a[0]; for (const x of a) if (x > m) m = x; let lo = 0; let hi = 0; for (let i = 0; i < a.length; i++) if (a[i] === m) { lo = i; break; } for (let i = a.length - 1; i >= 0; i--) if (a[i] === m) { hi = i; break; } const out = BigInt(hi - lo);
return String(out);
    }
    case "day-doi-xung": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ok = 1n; for (let i = 0; i < a.length; i++) if (a[i] !== a[a.length - 1 - i]) ok = 0n; const out = ok;
return String(out);
    }
    case "tong-doan-trai-phai": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt); const lr = ls[2].trim().split(/\s+/).map(BigInt); const l = lr[0], r = lr[1];
let s = 0n; for (let i = Number(l) - 1; i < Number(r); i++) s += a[i]; const out = s;
return String(out);
    }
    case "lon-nhat-doan": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt); const lr = ls[2].trim().split(/\s+/).map(BigInt); const l = lr[0], r = lr[1];
let m = a[Number(l) - 1]; for (let i = Number(l) - 1; i < Number(r); i++) if (a[i] > m) m = a[i]; const out = m;
return String(out);
    }
    case "diem-can-bang": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let total = 0n; for (const x of a) total += x; let left = 0n; let ans = 0n; for (let i = 0; i < a.length; i++) { if (ans === 0n && left === total - left - a[i]) ans = BigInt(i + 1); left += a[i]; } const out = ans;
return String(out);
    }
    case "so-cap-nghich": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j]) c++; const out = c;
return String(out);
    }
    case "day-con-dai-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const dp = a.map(() => 1); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) if (a[j] < a[i] && dp[j] + 1 > dp[i]) dp[i] = dp[j] + 1; let out = 0n; for (const v of dp) if (BigInt(v) > out) out = BigInt(v);
return String(out);
    }
    case "cap-co-tong-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] + a[j] === k) c++; const out = c;
return String(out);
    }
    case "doan-con-tong-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 0; i < a.length; i++) { let s = 0n; for (let j = i; j < a.length; j++) { s += a[j]; if (s === k) c++; } } const out = c;
return String(out);
    }
    case "doan-dai-khong-vuot": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = 0n; let left = 0; let s = 0n; for (let i = 0; i < a.length; i++) { s += a[i]; while (s > k && left <= i) { s -= a[left]; left++; } if (s <= k && BigInt(i - left + 1) > best) best = BigInt(i - left + 1); } const out = best;
return String(out);
    }
    case "cua-so-tong-lon": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let out = 0n; if (k <= BigInt(a.length) && k >= 1n) { const kk = Number(k); let s = 0n; for (let i = 0; i < kk; i++) s += a[i]; out = s; for (let i = kk; i < a.length; i++) { s += a[i] - a[i - kk]; if (s > out) out = s; } }
return String(out);
    }
    case "cua-so-tong-nho": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let out = 0n; if (k >= 1n && k <= BigInt(a.length)) { const kk = Number(k); let s = 0n; for (let i = 0; i < kk; i++) s += a[i]; out = s; for (let i = kk; i < a.length; i++) { s += a[i] - a[i - kk]; if (s < out) out = s; } }
return String(out);
    }
    case "vi-tri-tien-to-dat-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; let ans = 0n; for (let i = 0; i < a.length; i++) { s += a[i]; if (ans === 0n && s >= k) ans = BigInt(i + 1); } const out = ans;
return String(out);
    }
    case "uoc-chung-ca-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let g = 0n; for (const x of a) { let y = x; let t = g; while (y) { const r = t % y; t = y; y = r; } g = t; } const out = g;
return String(out);
    }
    case "uoc-ke-lon-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i < a.length; i++) if (a[i - 1] !== 0n && a[i] % a[i - 1] === 0n) c++; const out = c;
return String(out);
    }
    case "dem-nguyen-to-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const pr = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let s = 0n; for (const x of a) s += pr(x); const out = s;
return String(out);
    }
    case "so-thieu-nho-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const s = new Set(a.map((x) => String(x))); let x = 0n; while (s.has(String(x))) x++; const out = x;
return String(out);
    }
    case "khong-lay-hai-o-lien": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let p2 = 0n; let p1 = 0n; for (const x of a) { const np = p1 > p2 + x ? p1 : p2 + x; p2 = p1; p1 = np; } const out = p1;
return String(out);
    }
    case "dem-dinh-nho": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] > a[i - 1] && a[i] > a[i + 1]) c++; const out = c;
return String(out);
    }
    case "dem-day-nho": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] < a[i - 1] && a[i] < a[i + 1]) c++; const out = c;
return String(out);
    }
    case "tong-dinh": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (let i = 1; i + 1 < a.length; i++) if (a[i] > a[i - 1] && a[i] > a[i + 1]) s += a[i]; const out = s;
return String(out);
    }
    case "la-doi-nui": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ok = 0n; if (a.length >= 3) { let i = 1; while (i < a.length && a[i] > a[i - 1]) i++; if (i > 1 && i < a.length) { while (i < a.length && a[i] < a[i - 1]) i++; if (i === a.length) ok = 1n; } } const out = ok;
return String(out);
    }
    case "tong-ke-lon-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = a.length > 1 ? a[0] + a[1] : a[0]; for (let i = 1; i + 1 < a.length; i++) if (a[i] + a[i + 1] > best) best = a[i] + a[i + 1]; const out = best;
return String(out);
    }
    case "tong-ke-nho-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = a.length > 1 ? a[0] + a[1] : a[0]; for (let i = 1; i + 1 < a.length; i++) if (a[i] + a[i + 1] < best) best = a[i] + a[i + 1]; const out = best;
return String(out);
    }
    case "trong-so-vi-tri": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (let i = 0; i < a.length; i++) s += BigInt(i + 1) * a[i]; const out = s;
return String(out);
    }
    case "dem-cap-bang-xa": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const cnt = new Map(); for (const x of a) cnt.set(String(x), (cnt.get(String(x)) ?? 0n) + 1n); let s = 0n; for (const f of cnt.values()) s += f * (f - 1n) / 2n; const out = s;
return String(out);
    }
    case "so-dau-khac-so-cuoi": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const out = a[0] !== a[a.length - 1] ? 1n : 0n;
return String(out);
    }
    case "tong-bo-hai-dau": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) s += x; const out = a.length < 3 ? 0n : s - a[0] - a[a.length - 1];
return String(out);
    }
    case "dem-so-0": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) if (x === 0n) c++; const out = c;
return String(out);
    }
    case "dem-so-duong": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) if (x > 0n) c++; const out = c;
return String(out);
    }
    case "tong-sau-k-so": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; const kk = Number(k); if (kk < a.length) for (let i = kk; i < a.length; i++) s += a[i]; const out = s;
return String(out);
    }
    case "lon-nhat-sau-vi-tri": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = 0n; let seen = false; const kk = Number(k); if (kk < a.length) { m = a[kk]; seen = true; for (let i = kk; i < a.length; i++) if (a[i] > m) m = a[i]; } const out = seen ? m : 0n;
return String(out);
    }
    case "do-dai-xau": {
const s = input.trim();
const out = BigInt(s.length);
return String(out);
    }
    case "dem-nguyen-am": {
const s = input.trim();
let c = 0n; for (const ch of s) if ('aeiou'.includes(ch)) c++; const out = c;
return String(out);
    }
    case "dem-phu-am": {
const s = input.trim();
let c = 0n; for (const ch of s) if (!'aeiou'.includes(ch)) c++; const out = c;
return String(out);
    }
    case "dem-dau-cach": {
const s = input.trim();
let c = 0n; for (const ch of s) if (ch === ' ') c++; const out = c;
return String(out);
    }
    case "dem-so-tu": {
const s = input.trim();
const parts = s.split(' ').filter((p) => p.length > 0); const out = BigInt(parts.length);
return String(out);
    }
    case "tu-dai-nhat": {
const s = input.trim();
let best = 0n; let cur = 0n; for (const ch of s) { if (ch === ' ') { if (cur > best) best = cur; cur = 0n; } else cur++; } if (cur > best) best = cur; const out = best;
return String(out);
    }
    case "tu-ngan-nhat": {
const s = input.trim();
let best = BigInt(s.length + 1); let cur = 0n; for (const ch of s + ' ') { if (ch === ' ') { if (cur > 0n && cur < best) best = cur; cur = 0n; } else cur++; } const out = best;
return String(out);
    }
    case "xau-doi-xung": {
const s = input.trim();
let ok = 1n; for (let i = 0; i < s.length; i++) if (s[i] !== s[s.length - 1 - i]) ok = 0n; const out = ok;
return String(out);
    }
    case "dem-chu-khac-nhau-xau": {
const s = input.trim();
const out = BigInt(new Set(s).size);
return String(out);
    }
    case "tan-suat-lon-nhat": {
const s = input.trim();
let best = 0n; const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); for (const v of freq.values()) if (v > best) best = v; const out = best;
return String(out);
    }
    case "bat-dau-nguyen-am": {
const s = input.trim();
const out = 'aeiou'.includes(s[0]) ? 1n : 0n;
return String(out);
    }
    case "dem-cum-ab": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 1 < s.length; i++) if (s[i] === 'a' && s[i + 1] === 'b') c++; const out = c;
return String(out);
    }
    case "dem-giong-ke-xau": {
const s = input.trim();
let c = 0n; for (let i = 1; i < s.length; i++) if (s[i] === s[i - 1]) c++; const out = c;
return String(out);
    }
    case "doan-tang-chu": {
const s = input.trim();
let best = 1n; let cur = 1n; for (let i = 1; i < s.length; i++) { cur = s[i] > s[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;
return String(out);
    }
    case "doan-giong-chu": {
const s = input.trim();
let best = 1n; let cur = 1n; for (let i = 1; i < s.length; i++) { cur = s[i] === s[i - 1] ? cur + 1n : 1n; if (cur > best) best = cur; } const out = best;
return String(out);
    }
    case "dem-doan-chu": {
const s = input.trim();
let c = 1n; for (let i = 1; i < s.length; i++) if (s[i] !== s[i - 1]) c++; const out = c;
return String(out);
    }
    case "xau-khong-giam": {
const s = input.trim();
let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] < s[i - 1]) ok = 0n; const out = ok;
return String(out);
    }
    case "xau-khong-tang": {
const s = input.trim();
let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] > s[i - 1]) ok = 0n; const out = ok;
return String(out);
    }
    case "sua-ve-chu-dau": {
const s = input.trim();
let c = 0n; for (const ch of s) if (ch !== s[0]) c++; const out = c;
return String(out);
    }
    case "khoang-cach-chu": {
const ls = input.trim().split(/\n/); const ch = ls[0].trim(); const s = (ls[1] ?? '').trim();
const first = s.indexOf(ch); const out = first < 0 ? 0n : BigInt(s.lastIndexOf(ch) - first);
return String(out);
    }
    case "vi-tri-chu-dau": {
const ls = input.trim().split(/\n/); const ch = ls[0].trim(); const s = (ls[1] ?? '').trim();
const pos = s.indexOf(ch); const out = pos < 0 ? 0n : BigInt(pos + 1);
return String(out);
    }
    case "vi-tri-chu-cuoi": {
const ls = input.trim().split(/\n/); const ch = ls[0].trim(); const s = (ls[1] ?? '').trim();
const pos = s.lastIndexOf(ch); const out = pos < 0 ? 0n : BigInt(pos + 1);
return String(out);
    }
    case "dem-chu-cho-truoc": {
const ls = input.trim().split(/\n/); const ch = ls[0].trim(); const s = (ls[1] ?? '').trim();
let c = 0n; for (const one of s) if (one === ch) c++; const out = c;
return String(out);
    }
    case "doan-co-hai-mau": {
const s = input.trim();
let c = 0n; for (let i = 0; i < s.length; i++) { const seen = new Set(); for (let j = i; j < s.length; j++) { seen.add(s[j]); if (seen.size > 2) break; if (seen.size === 2) c++; } } const out = c;
return String(out);
    }
    case "dem-doan-doi-xung-xau": {
const s = input.trim();
let c = 0n; const nlen = s.length; for (let cen = 0; cen < nlen; cen++) { let lo = cen; let hi = cen; while (lo >= 0 && hi < nlen && s[lo] === s[hi]) { c++; lo--; hi++; } lo = cen; hi = cen + 1; while (lo >= 0 && hi < nlen && s[lo] === s[hi]) { c++; lo--; hi++; } } const out = c;
return String(out);
    }
    case "mot-loai-chu": {
const s = input.trim();
const out = new Set(s).size === 1 ? 1n : 0n;
return String(out);
    }
    case "do-dai-nen-chu": {
const s = input.trim();
let i = 0; let total = 0n; while (i < s.length) { let j = i; while (j < s.length && s[j] === s[i]) j++; let run = j - i; let digits = 1n; let x = BigInt(run); while (x >= 10n) { x /= 10n; digits++; } total += 1n + digits; i = j; } const out = total;
return String(out);
    }
    case "khong-trung-ke": {
const s = input.trim();
let ok = 1n; for (let i = 1; i < s.length; i++) if (s[i] === s[i - 1]) ok = 0n; const out = ok;
return String(out);
    }
    case "dem-ba-chu-giong": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] === s[i + 1] && s[i] === s[i + 2]) c++; const out = c;
return String(out);
    }
    case "cua-so-ba-khac": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] !== s[i + 1] && s[i] !== s[i + 2] && s[i + 1] !== s[i + 2]) c++; const out = c;
return String(out);
    }
    case "cua-so-k-khac": {
const ls = input.trim().split(/\n/); const k = Number(ls[0]); const s = (ls[1] ?? '').trim();
let c = 0n; if (k >= 1 && k <= s.length) { for (let i = 0; i + k <= s.length; i++) { const seen = new Set(s.slice(i, i + k)); if (seen.size === k) c++; } } const out = c;
return String(out);
    }
    case "chu-con-thieu": {
const s = input.trim();
const out = 26n - BigInt(new Set(s).size);
return String(out);
    }
    case "tu-mo-nguyen-am": {
const s = input.trim();
const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if ('aeiou'.includes(p[0])) c++; const out = c;
return String(out);
    }
    case "do-dai-tu-thu-k": {
const ls = input.trim().split(/\n/); const k = Number(ls[0]); const s = (ls[1] ?? '').trim();
const parts = s.split(' ').filter((p) => p.length > 0); const out = k >= 1 && k <= parts.length ? BigInt(parts[k - 1].length) : 0n;
return String(out);
    }
    case "tong-vi-tri-nguyen-am": {
const s = input.trim();
let c = 0n; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) c += BigInt(i + 1); const out = c;
return String(out);
    }
    case "lech-nguyen-am": {
const s = input.trim();
const pos = []; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) pos.push(i); const out = pos.length < 2 ? 0n : BigInt(pos[pos.length - 1] - pos[0]);
return String(out);
    }
    case "dem-chuyen-am": {
const s = input.trim();
let c = 0n; const am = 'aeiou'; for (let i = 1; i < s.length; i++) if (am.includes(s[i - 1]) !== am.includes(s[i])) c++; const out = c;
return String(out);
    }
    case "ghep-thanh-doi-xung": {
const s = input.trim();
const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let odd = 0n; for (const v of freq.values()) if (v % 2n === 1n) odd++; const out = odd <= 1n ? 1n : 0n;
return String(out);
    }
    case "chu-xuat-hien-mot-lan": {
const s = input.trim();
const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) if (v === 1n) c++; const out = c;
return String(out);
    }
    case "chu-chan-lan": {
const s = input.trim();
const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) if (v % 2n === 0n) c++; const out = c;
return String(out);
    }
    case "cap-chu-giong": {
const s = input.trim();
const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let c = 0n; for (const v of freq.values()) c += v * (v - 1n) / 2n; const out = c;
return String(out);
    }
    case "lech-tan-suat": {
const s = input.trim();
const freq = new Map(); for (const ch of s) freq.set(ch, (freq.get(ch) ?? 0n) + 1n); let hi = 0n; let lo = BigInt(s.length); for (const v of freq.values()) { if (v > hi) hi = v; if (v < lo) lo = v; } const out = hi - lo;
return String(out);
    }
    case "chu-dau-bang-cuoi": {
const s = input.trim();
const out = s[0] === s[s.length - 1] ? 1n : 0n;
return String(out);
    }
    case "tu-chan-chu": {
const s = input.trim();
const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if (p.length % 2 === 0) c++; const out = c;
return String(out);
    }
    case "tu-doi-xung": {
const s = input.trim();
const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) { let ok = true; for (let i = 0; i < p.length; i++) if (p[i] !== p[p.length - 1 - i]) ok = false; if (ok) c++; } const out = c;
return String(out);
    }
    case "vi-tri-am-dau": {
const s = input.trim();
let ans = 0n; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) { ans = BigInt(i + 1); break; } const out = ans;
return String(out);
    }
    case "dem-cum-nguyen-am": {
const s = input.trim();
let c = 0n; let prev = false; for (const ch of s) { const now = 'aeiou'.includes(ch); if (now && !prev) c++; prev = now; } const out = c;
return String(out);
    }
    case "ma-chu-dau": {
const s = input.trim();
const out = BigInt(s.charCodeAt(0) - 96);
return String(out);
    }
    case "vi-tri-chu-lap": {
const s = input.trim();
let ans = 0n; let seen = ''; for (let i = 0; i < s.length; i++) { if (seen.includes(s[i])) { ans = BigInt(i + 1); break; } seen += s[i]; } const out = ans;
return String(out);
    }
    case "ma-chu-lon": {
const s = input.trim();
let best = s[0]; for (const ch of s) if (ch > best) best = ch; const out = BigInt(best.charCodeAt(0) - 96);
return String(out);
    }
    case "ma-chu-nho": {
const s = input.trim();
let best = s[0]; for (const ch of s) if (ch < best) best = ch; const out = BigInt(best.charCodeAt(0) - 96);
return String(out);
    }
    case "tong-ma-chu": {
const s = input.trim();
let c = 0n; for (const ch of s) c += BigInt(ch.charCodeAt(0) - 96); const out = c;
return String(out);
    }
    case "dem-chu-sau-m": {
const s = input.trim();
let c = 0n; for (const ch of s) if (ch > 'm') c++; const out = c;
return String(out);
    }
    case "dem-buoc-dung-mot": {
const s = input.trim();
let c = 0n; for (let i = 1; i < s.length; i++) { const d = s.charCodeAt(i) - s.charCodeAt(i - 1); if (d === 1 || d === -1) c++; } const out = c;
return String(out);
    }
    case "buoc-chu-lon": {
const s = input.trim();
let best = 0n; for (let i = 1; i < s.length; i++) { const x = s.charCodeAt(i); const y = s.charCodeAt(i - 1); const d = BigInt(x > y ? x - y : y - x); if (d > best) best = d; } const out = best;
return String(out);
    }
    case "tong-buoc-chu": {
const s = input.trim();
let sstep = 0n; for (let i = 1; i < s.length; i++) { const x = s.charCodeAt(i); const y = s.charCodeAt(i - 1); sstep += BigInt(x > y ? x - y : y - x); } const out = sstep;
return String(out);
    }
    case "bo-ba-tang-chu": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] < s[i + 1] && s[i + 1] < s[i + 2]) c++; const out = c;
return String(out);
    }
    case "bo-ba-gap-lai": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 2 < s.length; i++) if (s[i] === s[i + 2]) c++; const out = c;
return String(out);
    }
    case "chi-so-chu-nho": {
const s = input.trim();
let best = s[0]; let pos = 1n; for (let i = 0; i < s.length; i++) if (s[i] < best) { best = s[i]; pos = BigInt(i + 1); } const out = pos;
return String(out);
    }
    case "cap-guong-chu": {
const s = input.trim();
let c = 0n; for (let i = 0; i < s.length; i++) if (s[i] === s[s.length - 1 - i]) c++; const out = c;
return String(out);
    }
    case "tien-to-doi-xung": {
const s = input.trim();
let best = 1n; for (let j = 0; j < s.length; j++) { let ok = 1n; for (let a = 0; a <= j; a++) if (s[a] !== s[j - a]) ok = 0n; if (ok === 1n && BigInt(j + 1) > best) best = BigInt(j + 1); } const out = best;
return String(out);
    }
    case "phu-am-giua-hai-am": {
const s = input.trim();
const pos = []; for (let i = 0; i < s.length; i++) if ('aeiou'.includes(s[i])) pos.push(i); let c = 0n; if (pos.length >= 2) { for (let i = pos[0] + 1; i < pos[pos.length - 1]; i++) if (!'aeiou'.includes(s[i])) c++; } const out = c;
return String(out);
    }
    case "dem-chu-a-dau-tu": {
const s = input.trim();
const parts = s.split(' ').filter((p) => p.length > 0); let c = 0n; for (const p of parts) if (p[0] === 'a') c++; const out = c;
return String(out);
    }
    case "so-chu-khac-chu-dau": {
const s = input.trim();
const rest = new Set(); for (const ch of s) if (ch !== s[0]) rest.add(ch); const out = BigInt(rest.size);
return String(out);
    }
    case "dem-lap-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = 1n; while (x * x * x <= n) { c++; x++; } const out = c;
return String(out);
    }
    case "dem-so-tam-giac": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let k = 1n; while (k * (k + 1n) / 2n <= n) { c++; k++; } const out = c;
return String(out);
    }
    case "dem-so-nam-giac": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let k = 1n; while (k * (3n * k - 1n) / 2n <= n) { c++; k++; } const out = c;
return String(out);
    }
    case "dem-boi-3-hoac-5": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) if (x % 3n === 0n || x % 5n === 0n) c++; const out = c;
return String(out);
    }
    case "tong-tu-l-den-r": {
const ps = input.trim().split(/\s+/).map(BigInt); const l = ps[0], r = ps[1];
const out = (r * (r + 1n) - (l - 1n) * l) / 2n;
return String(out);
    }
    case "dem-chinh-phuong-doan": {
const ps = input.trim().split(/\s+/).map(BigInt); const l = ps[0], r = ps[1];
const isqrt = (x) => { let lo = 0n; let hi = x; while (lo < hi) { const mid = (lo + hi + 1n) / 2n; if (mid * mid <= x) lo = mid; else hi = mid - 1n; } return lo; }; const out = isqrt(r) - isqrt(l - 1n);
return String(out);
    }
    case "so-cach-gom-tien": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const dp = Array.from({length: Number(n) + 1}, () => 0n); dp[0] = 1n; for (const coin of [1n, 5n, 10n]) for (let x = coin; x <= n; x++) dp[Number(x)] += dp[Number(x - coin)]; const out = dp[Number(n)];
return String(out);
    }
    case "so-doi-xung-k-chu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 9n * 10n ** ((n - 1n) / 2n);
return String(out);
    }
    case "dem-so-uoc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let i = 1n; i * i <= n; i++) if (n % i === 0n) c += i * i === n ? 1n : 2n; const out = c;
return String(out);
    }
    case "dem-uoc-le": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let i = 1n; i <= n; i++) if (n % i === 0n && i % 2n === 1n) c++; const out = c;
return String(out);
    }
    case "bac-mu-lon": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let best = 0n; let i = 2n; while (i * i <= x) { let e = 0n; while (x % i === 0n) { x /= i; e++; } if (e > best) best = e; i++; } if (x > 1n && best < 1n) best = 1n; const out = best;
return String(out);
    }
    case "dem-cap-tong-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const odd = (n + 1n) / 2n; const even = n / 2n; const out = odd * (odd - 1n) / 2n + even * (even - 1n) / 2n;
return String(out);
    }
    case "dem-cap-tong-le": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const odd = (n + 1n) / 2n; const even = n / 2n; const out = odd * even;
return String(out);
    }
    case "dem-bo-ba-chia-ba": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const c0 = n / 3n; const c1 = (n + 2n) / 3n; const c2 = (n + 1n) / 2n * 0n + (n + 1n) / 3n; const C3 = (x) => x * (x - 1n) * (x - 2n) / 6n; const out = C3(c0) + C3(c1) + C3(c2) + c0 * c1 * c2;
return String(out);
    }
    case "nghiem-ba-so": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = (n + 1n) * (n + 2n) / 2n;
return String(out);
    }
    case "mu-trong-giai-thua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let e = 0n; if (b > 1n) { let pk = b; while (pk <= a) { e += a / pk; if (pk > a / b) break; pk *= b; } } const out = e;
return String(out);
    }
    case "dem-khong-lap-chu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let seen = 0n; let ok = 1n; while (y > 0n) { const d = y % 10n; const bit = 1n << d; if ((seen & bit) !== 0n) ok = 0n; seen |= bit; y /= 10n; } c += ok; } const out = c;
return String(out);
    }
    case "dem-toan-chu-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let ok = 1n; while (y > 0n) { if ((y % 10n) % 2n === 1n) ok = 0n; y /= 10n; } c += ok; } const out = c;
return String(out);
    }
    case "dem-chu-tang": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let prev = 10n; let ok = 1n; while (y > 0n) { const d = y % 10n; if (d >= prev) ok = 0n; prev = d; y /= 10n; } c += ok; } const out = c;
return String(out);
    }
    case "dem-hanh-phuc-den": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const happy = (start) => { let x = start; const seen = new Set(); while (x !== 1n && !seen.has(x)) { seen.add(x); let s = 0n; let y = x; while (y > 0n) { const d = y % 10n; s += d * d; y /= 10n; } x = s; } return x === 1n ? 1n : 0n; }; let c = 0n; for (let x = 1n; x <= n; x++) c += happy(x); const out = c;
return String(out);
    }
    case "dem-fibonacci-khong-vuot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const vals = new Set(); if (n >= 1n) { vals.add(1n); let a = 1n; let b = 1n; while (a + b <= n) { const nxt = a + b; a = b; b = nxt; vals.add(b); } } const out = BigInt(vals.size);
return String(out);
    }
    case "dem-chinh-phuong-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let k = 1n; while (4n * k * k <= n) { c++; k++; } const out = c;
return String(out);
    }
    case "dem-uoc-chinh-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let i = 1n; i * i <= n; i++) if (n % (i * i) === 0n) c++; const out = c;
return String(out);
    }
    case "dem-hoan-hao-den": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (x > 1n && s === x) c++; } const out = c;
return String(out);
    }
    case "dem-so-thieu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (s < x) c++; } const out = c;
return String(out);
    }
    case "dem-so-du-thua": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; for (let i = 1n; i * i <= x; i++) if (x % i === 0n) { if (i < x) s += i; const other = x / i; if (other !== i && other < x) s += other; } if (s > x) c++; } const out = c;
return String(out);
    }
    case "tong-phi-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const nn = Number(n); const phi = Array.from({length: nn + 1}, (_, i) => BigInt(i)); for (let i = 2; i <= nn; i++) if (phi[i] === BigInt(i)) { for (let j = i; j <= nn; j += i) phi[j] = phi[j] / BigInt(i) * BigInt(i - 1); } let s = 0n; for (let i = 1; i <= nn; i++) s += phi[i]; const out = s;
return String(out);
    }
    case "dem-cap-nguyen-to-cung": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const g = (x0, y0) => { let x = x0; let y = y0; while (y) { const t = x % y; x = y; y = t; } return x; }; let c = 0n; for (let x = 1n; x <= n; x++) for (let y = x; y <= n; y++) if (g(x, y) === 1n) c++; const out = c;
return String(out);
    }
    case "dem-doi-xung-den-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { const t = x.toString(); let ok = true; for (let i = 0; i < t.length; i++) if (t[i] !== t[t.length - 1 - i]) ok = false; if (ok) c++; } const out = c;
return String(out);
    }
    case "dem-bat-dau-bang-1": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; while (y >= 10n) y /= 10n; if (y === 1n) c++; } const out = c;
return String(out);
    }
    case "dem-ket-thuc-bang-1": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) if (x % 10n === 1n) c++; const out = c;
return String(out);
    }
    case "dem-chu-so-1": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; while (y > 0n) { if (y % 10n === 1n) c++; y /= 10n; } } const out = c;
return String(out);
    }
    case "dem-chia-ba-du-mot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = (n + 2n) / 3n;
return String(out);
    }
    case "tong-chia-ba-du-mot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const k = (n + 2n) / 3n; const out = k * (3n * k - 1n) / 2n;
return String(out);
    }
    case "cach-buoc-mot-hai-ba": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const nn = Number(n); const dp = Array.from({length: nn + 1}, () => 0n); dp[0] = 1n; for (let i = 1; i <= nn; i++) for (const step of [1, 2, 3]) if (i >= step) dp[i] += dp[i - step]; const out = dp[nn];
return String(out);
    }
    case "so-phan-tich": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const nn = Number(n); const dp = Array.from({length: nn + 1}, () => 0n); dp[0] = 1n; for (let coin = 1; coin <= nn; coin++) for (let x = coin; x <= nn; x++) dp[x] += dp[x - coin]; const out = dp[nn];
return String(out);
    }
    case "dem-dung-ba-uoc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let c = 0n; for (let x = 2n; x * x <= n; x++) c += P(x); const out = c;
return String(out);
    }
    case "dem-cap-pitago": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ans = 0n; for (let c = 5n; c <= n; c++) for (let a = 1n; a < c; a++) { const bb = c * c - a * a; let lo = 1n; let hi = c - 1n; let b = 0n; while (lo <= hi) { const mid = (lo + hi) / 2n; if (mid * mid === bb) { b = mid; break; } if (mid * mid < bb) lo = mid + 1n; else hi = mid - 1n; } if (a <= b && b < c && a * a + b * b === c * c) ans++; } const out = ans;
return String(out);
    }
    case "dem-tong-hai-binh": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let ans = 0n; for (let x = 0n; x * x <= n; x++) for (let y = x; x * x + y * y <= n; y++) if (x * x + y * y === n) ans++; const out = ans;
return String(out);
    }
    case "dem-tu-hinh-den": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let m = 1n; let t = x; while (t > 0n) { m *= 10n; t /= 10n; } if ((x * x) % m === x) c++; } const out = c;
return String(out);
    }
    case "dem-xen-ke-chan-le": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { const digs = []; let y = x; while (y > 0n) { digs.push(y % 10n); y /= 10n; } digs.reverse(); let ok = 1n; for (let i = 1; i < digs.length; i++) if ((digs[i] % 2n) === (digs[i - 1] % 2n)) ok = 0n; c += ok; } const out = c;
return String(out);
    }
    case "dem-chu-so-bang-nhau": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; const d = y % 10n; let ok = 1n; while (y > 0n) { if (y % 10n !== d) ok = 0n; y /= 10n; } c += ok; } const out = c;
return String(out);
    }
    case "dem-tang-dung-mot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { const digs = []; let y = x; while (y > 0n) { digs.push(Number(y % 10n)); y /= 10n; } digs.reverse(); let ok = 1n; for (let i = 1; i < digs.length; i++) if (digs[i] !== digs[i - 1] + 1) ok = 0n; c += ok; } const out = c;
return String(out);
    }
    case "tong-lap-phuong-nho": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; let x = 1n; while (x * x * x <= n) { s += x * x * x; x++; } const out = s;
return String(out);
    }
    case "cap-nguyen-to-sinh-doi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const P = (x) => { if (x < 2n) return 0n; for (let i = 2n; i * i <= x; i++) if (x % i === 0n) return 0n; return 1n; }; let c = 0n; for (let x = 3n; x <= n; x++) if (P(x) === 1n && P(x - 2n) === 1n) c++; const out = c;
return String(out);
    }
    case "dem-tong-chu-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; let y = x; while (y > 0n) { s += y % 10n; y /= 10n; } if (s % 2n === 0n) c++; } const out = c;
return String(out);
    }
    case "dem-so-co-chu-0": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let ok = 0n; while (y > 0n) { if (y % 10n === 0n) ok = 1n; y /= 10n; } c += ok; } const out = c;
return String(out);
    }
    case "so-chu-nhat": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const first = (7n - (b % 7n)) % 7n; const out = first >= a ? 0n : (a - first - 1n) / 7n + 1n;
return String(out);
    }
    case "so-k-chu-chia-ba": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 3n * 10n ** (n - 1n);
return String(out);
    }
    case "so-k-chu-chia-chin": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 10n ** (n - 1n);
return String(out);
    }
    case "dem-bit-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let bits = 0n; while (y > 0n) { bits += y % 2n; y /= 2n; } if (bits % 2n === 0n) c++; } const out = c;
return String(out);
    }
    case "dem-lon-hon-so-dao": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let y = x; let rev = 0n; while (y > 0n) { rev = rev * 10n + y % 10n; y /= 10n; } if (x > rev) c++; } const out = c;
return String(out);
    }
    case "dem-chia-het-chu-cuoi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { const d = x % 10n; if (d !== 0n && x % d === 0n) c++; } const out = c;
return String(out);
    }
    case "dem-harshad-den": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= n; x++) { let s = 0n; let y = x; while (y > 0n) { s += y % 10n; y /= 10n; } if (s > 0n && x % s === 0n) c++; } const out = c;
return String(out);
    }
    case "tong-so-luong-uoc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; for (let i = 1n; i <= n; i++) s += n / i; const out = s;
return String(out);
    }
    case "dem-so-fib-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const vals = new Set(); let a = 1n; let b = 1n; while (a + b <= n) { const nxt = a + b; a = b; b = nxt; if (b % 2n === 0n) vals.add(b.toString()); } const out = BigInt(vals.size);
return String(out);
    }
    case "tong-fib-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let a = 1n; let b = 1n; let s = 0n; const seen = new Set(); while (a + b <= n) { const nxt = a + b; a = b; b = nxt; if (b % 2n === 0n && !seen.has(b.toString())) { seen.add(b.toString()); s += b; } } const out = s;
return String(out);
    }
    case "dem-buoc-cong-chu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x >= 10n) { let s = 0n; while (x > 0n) { s += x % 10n; x /= 10n; } x = s; c++; } const out = c;
return String(out);
    }
    case "dem-cach-lat-dong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const nn = Number(n); const dp = Array.from({length: nn}, () => Array(nn).fill(0n)); for (let i = 0; i < nn; i++) dp[i][i] = 1n; for (let length = 2; length <= nn; length++) for (let i = 0; i + length <= nn; i++) { const j = i + length - 1; dp[i][j] = dp[i + 1][j] + dp[i][j - 1]; } const out = dp[0][nn - 1];
return String(out);
    }
    case "dem-mu-hai-den": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = 1n; while (x <= n) { c++; if (x > n / 2n) break; x *= 2n; } const out = c;
return String(out);
    }
    case "ban-cuoi-vong-tron": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const people = []; for (let x = 1n; x <= a; x++) people.push(x); let i = 0; while (people.length > 1) { i = Number((BigInt(i) + b - 1n) % BigInt(people.length)); people.splice(i, 1); } const out = people[0];
return String(out);
    }
    case "thap-ha-noi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = (1n << n) - 1n;
return String(out);
    }
    case "tro-lay-mot-hai": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = n % 3n === 0n ? 0n : 1n;
return String(out);
    }
    case "thoi-gian-cho": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let wait = 0n; let tot = 0n; for (const x of a) { tot += wait; wait += x; } const out = tot;
return String(out);
    }
    case "giu-vi-tri-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let people = []; for (let x = 1n; x <= n; x++) people.push(x); while (people.length > 1) { const nxt = []; for (let i = 1; i < people.length; i += 2) nxt.push(people[i]); people = nxt; } const out = people[0];
return String(out);
    }
    case "robot-trai-phai": {
const s = input.trim();
let x = 0n; for (const ch of s) { if (ch === 'R') x++; else if (x > 0n) x--; } const out = x;
return String(out);
    }
    case "robot-bon-phia": {
const s = input.trim();
let x = 0n; let y = 0n; for (const ch of s) { if (ch === 'r') x++; else if (ch === 'l' && x > 0n) x--; else if (ch === 'u') y++; else if (ch === 'd' && y > 0n) y--; } const out = x + y;
return String(out);
    }
    case "thang-may": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let cur = 1n; let s = 0n; for (const x of a) { const d = x > cur ? x - cur : cur - x; s += d; cur = x; } const out = s;
return String(out);
    }
    case "xe-buyt-xuong": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let cur = 0n; for (let i = 0; i < a.length; i++) { cur += a[i]; if (i !== a.length - 1 && cur > 0n) cur--; } const out = cur;
return String(out);
    }
    case "so-lan-xao-faro": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let deck = []; for (let i = 0; i < Number(n); i++) deck.push(i); const start = deck.join(','); let steps = 0; const lim = Number(n) * Number(n) + 1; while (steps < lim) { const half = Math.floor((Number(n) + 1) / 2); const left = deck.slice(0, half); const right = deck.slice(half); const nxt = []; for (let i = 0; i < half; i++) { nxt.push(left[i]); if (i < right.length) nxt.push(right[i]); } deck = nxt; steps++; if (deck.join(',') === start) break; } const out = BigInt(steps);
return String(out);
    }
    case "bot-chinh-phuong": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const nn = Number(n); const dp = Array(nn + 1).fill(n + 1n); dp[0] = 0n; for (let x = 1; x <= nn; x++) { let s = 1; while (s * s <= x) { const cand = dp[x - s * s] + 1n; if (cand < dp[x]) dp[x] = cand; s++; } } const out = dp[nn];
return String(out);
    }
    case "xor-ca-day": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let x = 0n; for (const v of a) x ^= v; const out = x;
return String(out);
    }
    case "den-luot-thu-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let out = 0n; if (k >= 1n && k <= n) { const kk = Number(k); for (let i = 0; i < kk && i < a.length; i++) out += a[i]; }
return String(out);
    }
    case "so-lan-doi-chon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice(); let c = 0n; for (let i = 0; i < b.length; i++) { let j = i; for (let t = i + 1; t < b.length; t++) if (b[t] < b[j]) j = t; if (j !== i) { const tmp = b[i]; b[i] = b[j]; b[j] = tmp; c++; } } const out = c;
return String(out);
    }
    case "so-luot-noi-bot": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice(); let passes = 0n; while (true) { let swapped = false; for (let i = 0; i + 1 < b.length; i++) { if (b[i] > b[i + 1]) { const tmp = b[i]; b[i] = b[i + 1]; b[i + 1] = tmp; swapped = true; } } if (!swapped) break; passes++; } const out = passes;
return String(out);
    }
    case "mot-luot-noi-bot": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice(); let c = 0n; for (let i = 0; i + 1 < b.length; i++) { if (b[i] > b[i + 1]) { const tmp = b[i]; b[i] = b[i + 1]; b[i + 1] = tmp; c++; } } const out = c;
return String(out);
    }
    case "kien-gan-dau": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = b > a ? 0n : (b < a - b ? b : a - b);
return String(out);
    }
    case "hai-kien-roi": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let out = 0n; if (b <= c && c <= a) { const left = c; const right = a - b; out = left > right ? left : right; }
return String(out);
    }
    case "rot-nuoc-hai-binh": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const A = Number(a), B = Number(b), C = Number(c); let out = 0n; if (C !== 0 && C <= A + B) { const seen = new Set(['0,0']); const q = [[0, 0, 0]]; let found = false; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], y = q[qi][1], d = q[qi][2]; if (x === C || y === C || x + y === C) { out = BigInt(d); found = true; break; } const nxt = [[A, y], [x, B], [0, y], [x, 0], [x - Math.min(x, B - y), y + Math.min(x, B - y)], [x + Math.min(y, A - x), y - Math.min(y, A - x)]]; for (const p of nxt) { const key = p[0] + ',' + p[1]; if (!seen.has(key)) { seen.add(key); q.push([p[0], p[1], d + 1]); } } } if (!found) out = 0n; }
return String(out);
    }
    case "ma-den-goc": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const N = Number(n); let out = 0n; if (N > 1) { const seen = new Set(['0,0']); const q = [[0, 0, 0]]; const dirs = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]]; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], y = q[qi][1], d = q[qi][2]; if (x === N - 1 && y === N - 1) { out = BigInt(d); break; } for (const dir of dirs) { const nx = x + dir[0], ny = y + dir[1]; const key = nx + ',' + ny; if (nx >= 0 && ny >= 0 && nx < N && ny < N && !seen.has(key)) { seen.add(key); q.push([nx, ny, d + 1]); } } } }
return String(out);
    }
    case "virus-nhan-doi": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let x = a; let c = 0n; while (x < b) { x *= 2n; c += 1n; } const out = c;
return String(out);
    }
    case "xe-it-buoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const out = a === c && b === d ? 0n : (a === c || b === d ? 1n : 2n);
return String(out);
    }
    case "tuong-it-buoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; let out = 0n; if (a === c && b === d) out = 0n; else if (dx === dy) out = 1n; else if ((a + b) % 2n === (c + d) % 2n) out = 2n;
return String(out);
    }
    case "hau-it-buoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; let out = 2n; if (a === c && b === d) out = 0n; else if (a === c || b === d || dx === dy) out = 1n;
return String(out);
    }
    case "ma-mot-nuoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const dx = a > c ? a - c : c - a; const dy = b > d ? b - d : d - b; const out = dx * dy === 2n ? 1n : 0n;
return String(out);
    }
    case "xuc-xac-nhieu-con": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const A = Number(a), B = Number(b); const dp = Array(B + 1).fill(0); dp[0] = 1; for (let t = 0; t < A; t++) { const nd = Array(B + 1).fill(0); for (let s = 0; s <= B; s++) { if (!dp[s]) continue; for (let f = 1; f <= 6; f++) if (s + f <= B) nd[s + f] += dp[s]; } for (let s = 0; s <= B; s++) dp[s] = nd[s]; } const out = BigInt(dp[B]);
return String(out);
    }
    case "hai-xuc-xac": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; for (let x = 1n; x <= 6n; x++) { const y = n - x; if (y >= 1n && y <= 6n) c++; } const out = c;
return String(out);
    }
    case "oan-tu-ti-cap": {
const s = input.trim();
let c = 0n; for (let i = 0; i + 1 < s.length; i += 2) { const x = s[i], y = s[i + 1]; if ((x === 'a' && y === 'c') || (x === 'b' && y === 'a') || (x === 'c' && y === 'b')) c++; } const out = c;
return String(out);
    }
    case "suc-chua-phong": {
const s = input.trim();
let cur = 0n; let best = 0n; for (const ch of s) { if (ch === 'i') { cur++; if (cur > best) best = cur; } else if (cur > 0n) cur--; } const out = best;
return String(out);
    }
    case "ai-ve-truoc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const ta = (c + a - 1n) / a; const tb = (c + b - 1n) / b; const out = ta === tb ? 0n : (ta < tb ? 1n : 2n);
return String(out);
    }
    case "chu-so-cuoi-bieu-thuc": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (a + b * c) % 10n;
return String(out);
    }
    case "cham-boi-muoi": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; let c = 0n; for (const x of a) { s += x; if (s % 10n === 0n) c++; } const out = c;
return String(out);
    }
    case "dinh-collatz": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let best = n; while (x !== 1n) { if (x % 2n === 0n) x /= 2n; else x = 3n * x + 1n; if (x > best) best = x; } const out = best;
return String(out);
    }
    case "bot-uoc-rieng": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let c = 0n; while (x > 0n) { let d = 1n; let i = 2n; while (i * i <= x) { if (x % i === 0n) { d = x / i; break; } i++; } x -= d; c++; } const out = c;
return String(out);
    }
    case "la-bai-cuoi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const q = []; for (let x = 1n; x <= n; x++) q.push(x); while (q.length > 1) { q.shift(); if (q.length) q.push(q.shift()); } const out = q[0];
return String(out);
    }
    case "so-vong-loai-chan": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; let c = 0n; while (x > 1n) { x = (x + 1n) / 2n; c++; } const out = c;
return String(out);
    }
    case "nhay-dung-o": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let i = 0; let guard = 0; let ok = 0n; const nn = a.length; while (i < nn && guard <= nn) { const step = Number(a[i]); if (step === 0) break; i += step; guard++; if (i === nn) { ok = 1n; break; } } const out = ok;
return String(out);
    }
    case "nuoc-mua-trong-o": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const nn = a.length; const left = Array(nn).fill(0n); const right = Array(nn).fill(0n); let m = 0n; for (let i = 0; i < nn; i++) { if (a[i] > m) m = a[i]; left[i] = m; } m = 0n; for (let i = nn - 1; i >= 0; i--) { if (a[i] > m) m = a[i]; right[i] = m; } let s = 0n; for (let i = 0; i < nn; i++) { const h = left[i] < right[i] ? left[i] : right[i]; if (h > a[i]) s += h - a[i]; } const out = s;
return String(out);
    }
    case "do-sau-ngoac": {
const s = input.trim();
let d = 0n; let best = 0n; for (const ch of s) { if (ch === '(') { d++; if (d > best) best = d; } else if (d > 0n) d--; } const out = best;
return String(out);
    }
    case "them-ngoac-can": {
const s = input.trim();
let d = 0n; let need = 0n; for (const ch of s) { if (ch === '(') d++; else if (d > 0n) d--; else need++; } const out = need + d;
return String(out);
    }
    case "giam-dan-mot-nua": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x > 1n) { if (x % 2n === 0n) x /= 2n; else x -= 1n; c++; } const out = c;
return String(out);
    }
    case "dao-cum-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice(); const kk = k > 0n ? Number(k) : a.length; let i = 0; while (i < b.length) { const j = Math.min(b.length, i + kk); const seg = b.slice(i, j).reverse(); for (let t = i; t < j; t++) b[t] = seg[t - i]; i += kk; } let c = 0n; for (let t = 0; t < a.length; t++) if (b[t] !== a[t]) c++; const out = c;
return String(out);
    }
    case "may-mua-duoc": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let money = k; let c = 0n; for (const x of a) { if (money >= x) { money -= x; c++; } } const out = c;
return String(out);
    }
    case "pin-lam-viec": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let left = k; let c = 0n; for (const x of a) { if (left < x) break; left -= x; c++; } const out = c;
return String(out);
    }
    case "den-xanh-do": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = c % (a + b) < a ? 1n : 0n;
return String(out);
    }
    case "bong-nay-nua": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x > 0n) { x /= 2n; c++; } const out = c;
return String(out);
    }
    case "lech-khoi-goc": {
const s = input.trim();
let x = 0n; for (const ch of s) { if (ch === 'R') x++; else x--; } const out = x > 0n ? x : -x;
return String(out);
    }
    case "ghep-cap-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let b = a.slice(); let removed = 0n; let changed = true; while (changed) { changed = false; const nxt = []; let i = 0; while (i < b.length) { if (i + 1 < b.length && b[i] === b[i + 1]) { removed++; i += 2; changed = true; } else { nxt.push(b[i]); i++; } } b = nxt; } const out = removed;
return String(out);
    }
    case "chia-bai-vong": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; if (k > 0n) { const kk = Number(k); for (let i = 0; i < a.length; i++) if (i % kk === 0) s += a[i]; } const out = s;
return String(out);
    }
    case "so-hang-tam-giac": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; let k = 0n; while (s < n) { k++; s += k; } const out = k;
return String(out);
    }
    case "ve-goc-phong": {
const s = input.trim();
let x = 0n; let y = 0n; let c = 0n; for (const ch of s) { if (ch === 'r') x++; else if (ch === 'l' && x > 0n) x--; else if (ch === 'u') y++; else if (ch === 'd' && y > 0n) y--; if (x === 0n && y === 0n) c++; } const out = c;
return String(out);
    }
    case "buoc-da-qua-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ok = 1n; let prev = 0n; for (const x of a) { if (x < prev || x - prev > k) ok = 0n; prev = x; } const out = ok;
return String(out);
    }
    case "boc-den-du-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; let c = 0n; let hit = 0n; for (const x of a) { if (hit === 1n) break; s += x; c++; if (s >= k) hit = 1n; } const out = hit === 1n ? c : 0n;
return String(out);
    }
    case "xoay-trai-lay-dau": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const out = a[Number(k % n)];
return String(out);
    }
    case "xoay-phai-lay-dau": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const out = a[Number((n - (k % n)) % n)];
return String(out);
    }
    case "hai-nguoi-chay": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let out = 0n; if (a % c !== b % c) { let i = 1n; while (i <= c && (i * a) % c !== (i * b) % c) i++; if (i <= c) out = i; }
return String(out);
    }
    case "dem-lan-lay-ra": {
const s = input.trim();
let st = 0n; let c = 0n; for (const ch of s) { if (ch === 'i') st++; else if (st > 0n) { st--; c++; } } const out = c;
return String(out);
    }
    case "dat-n-bang-cong-nhan": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let out = 0n; if (a < b) { const seen = new Set([a.toString()]); const q = [[a, 0n]]; for (let qi = 0; qi < q.length; qi++) { const x = q[qi][0], d = q[qi][1]; if (x === b) { out = d; break; } const nxt = [x + 1n, x * 2n]; for (const y of nxt) { const key = y.toString(); if (y <= b && !seen.has(key)) { seen.add(key); q.push([y, d + 1n]); } } } }
return String(out);
    }
    case "doi-huong-di": {
const s = input.trim();
let c = 0n; let prev = ''; for (const ch of s) { if (prev !== '' && ch !== prev) c++; prev = ch; } const out = c;
return String(out);
    }
    case "diem-nhan-doi": {
const s = input.trim();
let p = 0n; for (const ch of s) { if (ch === 'a') p++; else p *= 2n; } const out = p;
return String(out);
    }
    case "giam-theo-235": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; while (x > 1n) { if (x % 2n === 0n) x /= 2n; else if (x % 3n === 0n) x /= 3n; else if (x % 5n === 0n) x /= 5n; else x -= 1n; c++; } const out = c;
return String(out);
    }
    case "nguoi-dau-sau-k": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const q = []; for (let x = 1n; x <= a; x++) q.push(x); const t = Number(b % a); for (let i = 0; i < t; i++) q.push(q.shift()); const out = q[0];
return String(out);
    }
    case "doi-tien-viet": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const notes = [500000n, 200000n, 100000n, 50000n, 20000n, 10000n, 5000n, 2000n, 1000n]; let c = 0n; let x = n; for (const v of notes) { c += x / v; x %= v; } const out = x === 0n ? c : 0n;
return String(out);
    }
    case "doi-xu-mot-nam": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; for (const v of [25n, 10n, 5n, 1n]) { c += x / v; x %= v; } const out = c;
return String(out);
    }
    case "doi-xu-bon-ba-mot": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let c = 0n; let x = n; for (const v of [4n, 3n, 1n]) { c += x / v; x %= v; } const out = c;
return String(out);
    }
    case "sua-so-sau": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = BigInt(n.toString().replace('6', '9'));
return String(out);
    }
    case "tich-be-ba": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let out = 0n; if (n === 2n) out = 1n; else if (n === 3n) out = 2n; else if (n % 3n === 0n) out = 3n ** (n / 3n); else if (n % 3n === 1n) out = (3n ** (n / 3n - 1n)) * 4n; else out = (3n ** (n / 3n)) * 2n;
return String(out);
    }
    case "chon-viec-ket-thuc-som": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const jobs = seg.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0]); let end = 0; let c = 0; for (const job of jobs) { if (job[0] >= end) { c++; end = job[1]; } } const out = BigInt(c);
return String(out);
    }
    case "chon-luc-bat-dau-som": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let end = 0; let c = 0; for (const job of jobs) { if (job[0] >= end) { c++; end = job[1]; } } const out = BigInt(c);
return String(out);
    }
    case "cap-doan-giao": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
let c = 0n; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { if (seg[i][0] < seg[j][1] && seg[j][0] < seg[i][1]) c++; } const out = c;
return String(out);
    }
    case "san-tau-it-nhat": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const arrs = seg.map((t) => t[0]).sort((p, q) => p - q); const deps = seg.map((t) => t[1]).sort((p, q) => p - q); let i = 0, j = 0, cur = 0, best = 0; while (i < n && j < n) { if (arrs[i] < deps[j]) { cur++; if (cur > best) best = cur; i++; } else { cur--; j++; } } const out = BigInt(best);
return String(out);
    }
    case "mot-viec-mot-ngay": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const jobs = seg.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0]); const used = new Set(); let c = 0; for (const job of jobs) { let d = job[0]; while (d < job[1] && used.has(d)) d++; if (d < job[1]) { used.add(d); c++; } } const out = BigInt(c);
return String(out);
    }
    case "do-dai-doan-gop": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let curL = jobs[0][0], curR = jobs[0][1], covered = 0; for (let i = 1; i < jobs.length; i++) { const l = jobs[i][0], r = jobs[i][1]; if (l <= curR) { if (r > curR) curR = r; } else { covered += curR - curL; curL = l; curR = r; } } covered += curR - curL; const out = BigInt(covered);
return String(out);
    }
    case "so-cum-doan": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const seg = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).map(Number));
const jobs = seg.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); let c = 1; let curR = jobs[0][1]; for (let i = 1; i < jobs.length; i++) { const l = jobs[i][0], r = jobs[i][1]; if (l <= curR) { if (r > curR) curR = r; } else { c++; curR = r; } } const out = BigInt(c);
return String(out);
    }
    case "chia-banh-cho-ban": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\s+/).map(Number);
const need = g.slice().sort((p, q) => p - q); const cakes = sz.slice().sort((p, q) => p - q); let i = 0, j = 0, c = 0; while (i < need.length && j < cakes.length) { if (cakes[j] >= need[i]) { c++; i++; } j++; } const out = c;
return String(out);
    }
    case "chuot-tim-lo": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\s+/).map(Number);
const mice = g.slice().sort((p, q) => p - q); const holes = sz.slice().sort((p, q) => p - q); const m0 = Math.min(mice.length, holes.length); let best = 0; for (let i = 0; i < m0; i++) { const d = mice[i] >= holes[i] ? mice[i] - holes[i] : holes[i] - mice[i]; if (d > best) best = d; } const out = best;
return String(out);
    }
    case "viec-loi-nhat": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\s+/).map(Number);
const m0 = Math.min(g.length, sz.length); const jobs = []; for (let i = 0; i < m0; i++) jobs.push([g[i], sz[i]]); jobs.sort((p, q) => q[0] - p[0]); const used = new Set(); let profit = 0; for (const job of jobs) { let slot = job[1]; while (slot > 0 && used.has(slot)) slot--; if (slot > 0) { used.add(slot); profit += job[0]; } } const out = profit;
return String(out);
    }
    case "hai-thanh-pho": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\s+/).map(Number);
const m0 = Math.min(g.length, sz.length); const people = []; for (let i = 0; i < m0; i++) people.push([g[i] - sz[i], g[i], sz[i]]); people.sort((p, q) => p[0] - q[0]); const half = Math.floor(m0 / 2); let cost = 0; for (let i = 0; i < m0; i++) cost += i < half ? people[i][1] : people[i][2]; const out = cost;
return String(out);
    }
    case "tram-xang-mot-vong": {
const ls = input.trim().split(/\n/); const n = Number(ls[0]); const g = ls[1].trim().split(/\s+/).map(Number); const m = Number(ls[2]); const sz = ls[3].trim().split(/\s+/).map(Number);
const m0 = Math.min(g.length, sz.length); let totalG = 0; let totalS = 0; for (let i = 0; i < m0; i++) { totalG += g[i]; totalS += sz[i]; } let out = 0; if (totalG >= totalS) { let tank = 0; let start = 0; for (let i = 0; i < m0; i++) { tank += g[i] - sz[i]; if (tank < 0) { tank = 0; start = i + 1; } } out = start >= m0 ? 0 : start + 1; }
return String(out);
    }
    case "thuyen-cho-it-nhat": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let c = 0n; while (i <= j) { if (b[i] + b[j] <= k) i++; j--; c++; } const out = c;
return String(out);
    }
    case "ke-sach-theo-thu-tu": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 1n; let cur = 0n; for (const x of a) { if (cur + x <= k) cur += x; else { c++; cur = x; } } const out = c;
return String(out);
    }
    case "xep-thung-giam-dan": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const bins = []; for (const x of b) { let placed = false; for (let i = 0; i < bins.length; i++) { if (bins[i] + x <= k) { bins[i] += x; placed = true; break; } } if (!placed) bins.push(x); } const out = BigInt(bins.length);
return String(out);
    }
    case "thung-cho-rong-nhat": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const bins = []; for (const x of b) { let best = -1; let space = -1; for (let i = 0; i < bins.length; i++) { const rem = Number(k - bins[i]); if (Number(k - bins[i]) >= Number(x) && rem > space) { space = rem; best = i; } } if (best < 0) bins.push(x); else bins[best] += x; } const out = BigInt(bins.length);
return String(out);
    }
    case "ghep-que-go": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.map((x) => Number(x)).sort((p, q) => p - q); let cost = 0; while (b.length > 1) { const x = b.shift(); const y = b.shift(); cost += x + y; const z = x + y; let i = 0; while (i < b.length && b[i] < z) i++; b.splice(i, 0, z); } const out = BigInt(cost);
return String(out);
    }
    case "cho-viec-ngan-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let wait = 0n; let tot = 0n; for (const x of b) { tot += wait; wait += x; } const out = tot;
return String(out);
    }
    case "viec-xong-truoc-han": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let t = 0n; let c = 0n; for (const x of b) { if (t + x <= k) { t += x; c++; } else break; } const out = c;
return String(out);
    }
    case "hai-nhom-lech-nhau": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let x = 0n; let y = 0n; for (const v of b) { if (x <= y) x += v; else y += v; } const out = x >= y ? x - y : y - x;
return String(out);
    }
    case "chia-luot-lon-nho": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i++) s += i % 2 === 0 ? b[i] : -b[i]; const out = s;
return String(out);
    }
    case "tong-k-so-lon": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; let s = 0n; for (let i = 0; i < kk; i++) s += b[i]; const out = s;
return String(out);
    }
    case "tong-xen-ke": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i += 2) s += b[i]; const out = s;
return String(out);
    }
    case "mua-hai-tang-mot": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (let i = 0; i < b.length; i++) if (i % 3 !== 2) s += b[i]; const out = s;
return String(out);
    }
    case "giam-gia-k-mon": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; let s = 0n; for (let i = 0; i < b.length; i++) s += i < kk ? b[i] / 2n : b[i]; const out = s;
return String(out);
    }
    case "cap-tong-khong-vuot": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let c = 0n; while (i < j) { if (b[i] + b[j] <= k) { c += BigInt(j - i); i++; } else j--; } const out = c;
return String(out);
    }
    case "cap-tong-sat-k": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let best = 0n; while (i < j) { const s = b[i] + b[j]; if (s <= k) { if (s > best) best = s; i++; } else j--; } const out = best;
return String(out);
    }
    case "cap-hieu-khong-vuot": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let j = 0; let c = 0n; for (let i = 0; i < b.length; i++) { while (b[i] - b[j] > k) j++; c += BigInt(i - j); } const out = c;
return String(out);
    }
    case "cua-so-phu-diem": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let j = 0; let best = 0n; for (let i = 0; i < b.length; i++) { while (b[i] - b[j] > k) j++; const got = BigInt(i - j + 1); if (got > best) best = got; } const out = best;
return String(out);
    }
    case "nhom-diem-gan-nhau": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let c = 1n; for (let i = 1; i < b.length; i++) if (b[i] - b[i - 1] > k) c++; const out = c;
return String(out);
    }
    case "bo-den-du-tong": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); let s = 0n; for (const x of a) s += x; let c = 0n; let i = 0; while (s > k && i < b.length) { s -= b[i]; i++; c++; } const out = c;
return String(out);
    }
    case "do-trai-k-so-nho": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const kk = k < BigInt(b.length) ? Number(k) : b.length; const out = kk === 0 ? 0n : b[kk - 1] - b[0];
return String(out);
    }
    case "tong-lech-tung-cap": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let s = 0n; for (let i = 0; i + 1 < b.length; i += 2) s += b[i + 1] - b[i]; const out = s;
return String(out);
    }
    case "cap-hai-dau-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let best = 0n; while (i <= j) { const s = i === j ? b[i] : b[i] + b[j]; if (s > best) best = s; i++; j--; } const out = best;
return String(out);
    }
    case "nuot-da-nho": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let mass = k; let ok = 1n; const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); for (const x of b) { if (ok === 1n) { if (mass >= x) mass += x; else ok = 0n; } } const out = ok;
return String(out);
    }
    case "tong-lech-trung-vi": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const med = b[Math.floor((b.length - 1) / 2)]; let s = 0n; for (const x of b) s += x >= med ? x - med : med - x; const out = s;
return String(out);
    }
    case "diem-hop-giua": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); const out = b[Math.floor((b.length - 1) / 2)];
return String(out);
    }
    case "bu-len-so-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let m = a[0]; for (const x of a) if (x > m) m = x; let s = 0n; for (const x of a) s += m - x; const out = s;
return String(out);
    }
    case "bu-den-boi": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (const x of a) { const r = x % k; if (r !== 0n) s += k - r; } const out = s;
return String(out);
    }
    case "lai-mua-ban": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let best = 0n; let low = a[0]; for (const x of a) { if (x < low) low = x; const gain = x - low; if (gain > best) best = gain; } const out = best;
return String(out);
    }
    case "chia-keo-theo-diem": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const nn = a.length; const can = Array(nn).fill(1); for (let i = 1; i < nn; i++) if (a[i] > a[i - 1]) can[i] = can[i - 1] + 1; for (let i = nn - 2; i >= 0; i--) if (a[i] > a[i + 1] && can[i] <= can[i + 1]) can[i] = can[i + 1] + 1; let out = 0n; for (const x of can) out += BigInt(x);
return String(out);
    }
    case "tang-de-khac-nhau": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let moves = 0n; let prev = 0n; let first = true; for (const x of b) { if (first) { prev = x; first = false; } else if (x <= prev) { prev += 1n; moves += prev - x; } else prev = x; } const out = moves;
return String(out);
    }
    case "chu-vi-tam-giac-lon": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let ans = 0n; for (let i = b.length - 1; i >= 2; i--) { if (b[i - 2] + b[i - 1] > b[i]) { ans = b[i - 2] + b[i - 1] + b[i]; break; } } const out = ans;
return String(out);
    }
    case "lay-o-hai-dau": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice(); let s = 0n; const kk = k < BigInt(b.length) ? Number(k) : b.length; for (let t = 0; t < kk; t++) { if (b[0] >= b[b.length - 1]) s += b.shift(); else s += b.pop(); } const out = s;
return String(out);
    }
    case "bot-de-con-mot-nua": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const cnt = new Map(); for (const x of a) { const key = x.toString(); cnt.set(key, (cnt.get(key) ?? 0) + 1); } const freqs = Array.from(cnt.values()).sort((p, q) => q - p); let removed = 0; let kinds = 0; const need = Math.floor((a.length + 1) / 2); for (const f of freqs) { if (removed >= need) break; removed += f; kinds++; } const out = BigInt(kinds);
return String(out);
    }
    case "ghep-so-lon-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const parts = a.map((x) => x.toString()); parts.sort((x, y) => { const p = x + y; const q = y + x; if (p > q) return -1; if (p < q) return 1; return 0; }); const t = parts.join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);
return String(out);
    }
    case "ghep-so-be-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const parts = a.map((x) => x.toString()); parts.sort((x, y) => { const p = x + y; const q = y + x; if (p < q) return -1; if (p > q) return 1; return 0; }); const t = parts.join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);
return String(out);
    }
    case "xoa-chu-so-cho-lon": {
const ls = input.trim().split(/\n/); const k = Number(ls[0]); const s = (ls[1] ?? '').trim();
let kk = k; const need = s.length - kk; const stack = []; for (const ch of s) { while (stack.length && kk > 0 && stack[stack.length - 1] < ch) { stack.pop(); kk--; } stack.push(ch); } const t = stack.slice(0, need).join('').replace(/^0+/, ''); const out = t === '' ? 0n : BigInt(t);
return String(out);
    }
    case "nhay-it-buoc-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let out = 0n; const nn = a.length; if (nn > 1) { let jumps = 0; let curEnd = 0; let far = 0; for (let i = 0; i < nn - 1; i++) { const reach = i + Number(a[i]); if (reach > far) far = reach; if (i === curEnd) { jumps++; curEnd = far; if (curEnd >= nn - 1) break; } } if (curEnd >= nn - 1) out = BigInt(jumps); }
return String(out);
    }
    case "k-chuyen-som-nhat": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let mn = a[0]; for (const x of a) if (x < mn) mn = x; let lo = 1n; let hi = mn * k; while (lo < hi) { const mid = (lo + hi) / 2n; let trips = 0n; for (const x of a) trips += mid / x; if (trips >= k) hi = mid; else lo = mid + 1n; } const out = lo;
return String(out);
    }
    case "chia-doan-k-phan": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let lo = a[0]; let hi = 0n; for (const x of a) { if (x > lo) lo = x; hi += x; } let kk = k < n ? k : n; while (lo < hi) { const mid = (lo + hi) / 2n; let parts = 1n; let cur = 0n; for (const x of a) { if (cur + x > mid) { parts++; cur = x; } else cur += x; } if (parts <= kk) hi = mid; else lo = mid + 1n; } const out = lo;
return String(out);
    }
    case "tui-the-bai": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let j = b.length - 1; let power = k; let score = 0n; let best = 0n; while (i <= j) { if (power >= b[i]) { power -= b[i]; i++; score++; if (score > best) best = score; } else if (score > 0n && i < j) { power += b[j]; j--; score--; } else break; } const out = best;
return String(out);
    }
    case "may-chiu-tai-it": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const kk = Number(k); const loads = Array(kk).fill(0n); const b = a.slice().sort((p, q) => (p > q ? -1 : p < q ? 1 : 0)); for (const x of b) { let j = 0; for (let i = 1; i < kk; i++) if (loads[i] < loads[j]) j = i; loads[j] += x; } let out = 0n; for (const v of loads) if (v > out) out = v;
return String(out);
    }
    case "nhay-tram-xa-nhat": {
const ls = input.trim().split(/\n/); const hk = ls[0].trim().split(/\s+/).map(BigInt); const n = hk[0], k = hk[1]; const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const pts = Array.from(new Set([0n, ...a])).sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let i = 0; let hops = 0n; let possible = true; while (i < pts.length - 1) { let j = i; while (j + 1 < pts.length && pts[j + 1] - pts[i] <= k) j++; if (j === i) { possible = false; break; } hops++; i = j; } const out = possible ? hops : 0n;
return String(out);
    }
    case "lech-phut-nho-nhat": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const b = a.slice().sort((p, q) => (p < q ? -1 : p > q ? 1 : 0)); let same = false; for (let i = 1; i < b.length; i++) if (b[i] === b[i - 1]) same = true; let out = 0n; if (!same && b.length === 1) out = 1440n; else if (!same && b.length > 1) { out = b[0] + 1440n - b[b.length - 1]; for (let i = 1; i < b.length; i++) { const d = b[i] - b[i - 1]; if (d < out) out = d; } }
return String(out);
    }
    case "xep-chu-cach-nhau": {
const s = input.trim();
const cnt = new Map(); let most = 0; for (const ch of s) { const v = (cnt.get(ch) ?? 0) + 1; cnt.set(ch, v); if (v > most) most = v; } const out = most <= Math.floor((s.length + 1) / 2) ? 1n : 0n;
return String(out);
    }
    case "doi-cho-de-xep": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
const vals = a.slice(); const uniq = new Set(vals.map((x) => x.toString())); let out = 0n; if (uniq.size === vals.length) { const sorted = vals.slice().sort((x, y) => (x < y ? -1 : x > y ? 1 : 0)); const pos = new Map(); for (let i = 0; i < sorted.length; i++) pos.set(sorted[i].toString(), i); const seen = Array(vals.length).fill(false); let swaps = 0; for (let i = 0; i < vals.length; i++) { if (seen[i] || pos.get(vals[i].toString()) === i) { seen[i] = true; continue; } let cyc = 0; let j = i; while (!seen[j]) { seen[j] = true; j = pos.get(vals[j].toString()); cyc++; } if (cyc > 1) swaps += cyc - 1; } out = BigInt(swaps); }
return String(out);
    }
    case "cap-cung-tinh-chan": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let e = 0n; let o = 0n; for (const x of a) { if (x % 2n === 0n) e++; else o++; } const out = e / 2n + o / 2n;
return String(out);
    }
    case "dem-o-duong": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) for (const x of row) if (x > 0n) c++; const out = c;
return String(out);
    }
    case "dem-o-so-khong": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) for (const x of row) if (x === 0n) c++; const out = c;
return String(out);
    }
    case "tong-moi-o": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (const row of g) for (const x of row) s += x; const out = s;
return String(out);
    }
    case "o-to-nhat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = g[0][0]; for (const row of g) for (const x of row) if (x > best) best = x; const out = best;
return String(out);
    }
    case "o-be-nhat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = g[0][0]; for (const row of g) for (const x of row) if (x < best) best = x; const out = best;
return String(out);
    }
    case "dem-o-chan-tren-bang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) for (const x of row) if (x % 2n === 0n) c++; const out = c;
return String(out);
    }
    case "tong-dong-dau": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (const x of g[0]) s += x; const out = s;
return String(out);
    }
    case "tong-cot-mot": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (let i = 0; i < n; i++) s += g[i][0]; const out = s;
return String(out);
    }
    case "dem-cap-bang-ngang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 0; i < n; i++) for (let j = 1; j < m; j++) if (g[i][j] === g[i][j - 1]) c++; const out = c;
return String(out);
    }
    case "dem-cap-bang-doc": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 1; i < n; i++) for (let j = 0; j < m; j++) if (g[i][j] === g[i - 1][j]) c++; const out = c;
return String(out);
    }
    case "khoang-manhattan": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const dr = a > c ? a - c : c - a; const dc = b > d ? b - d : d - b; const out = dr + dc;
return String(out);
    }
    case "so-lop-vien": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const side = a < b ? a : b; const out = side / 2n;
return String(out);
    }
    case "o-giua-khi-le": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = (a % 2n === 1n && b % 2n === 1n) ? 1n : 0n;
return String(out);
    }
    case "quan-xe-chieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (b < 1n || c < 1n || b > a || c > a) ? 0n : 2n * (a - 1n);
return String(out);
    }
    case "vi-tri-ghe-hang": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
const out = (a - 1n) * c + b;
return String(out);
    }
    case "tong-vien-bang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (i === 0 || j === 0 || i === n - 1 || j === m - 1) s += g[i][j]; const out = s;
return String(out);
    }
    case "tong-cheo-xuoi": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) s += g[i][i]; const out = s;
return String(out);
    }
    case "tong-cheo-nguoc": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) s += g[i][m - 1 - i]; const out = s;
return String(out);
    }
    case "lech-hai-cheo": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let d1 = 0n; let d2 = 0n; const lim = n < m ? n : m; for (let i = 0; i < lim; i++) { d1 += g[i][i]; d2 += g[i][m - 1 - i]; } const out = d1 > d2 ? d1 - d2 : d2 - d1;
return String(out);
    }
    case "tong-phia-tren": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (j > i) s += g[i][j]; const out = s;
return String(out);
    }
    case "tong-phia-duoi": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if (i > j) s += g[i][j]; const out = s;
return String(out);
    }
    case "dem-dong-tang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) { let ok = 1n; for (let j = 1; j < row.length; j++) if (row[j] <= row[j - 1]) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "dem-cot-tang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let j = 0; j < m; j++) { let ok = 1n; for (let i = 1; i < n; i++) if (g[i][j] <= g[i - 1][j]) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "dem-dong-doi-xung": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) { let ok = 1n; for (let j = 0; j < row.length; j++) if (row[j] !== row[row.length - 1 - j]) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "tong-bon-goc-bang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
const cells = [[0,0],[0,m-1],[n-1,0],[n-1,m-1]]; const seen = new Set(); let s = 0n; for (const p of cells) { const key = p[0] + ',' + p[1]; if (seen.has(key)) continue; seen.add(key); s += g[p[0]][p[1]]; } const out = s;
return String(out);
    }
    case "dem-duong-tren-vien": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) if ((i === 0 || j === 0 || i === n - 1 || j === m - 1) && g[i][j] > 0n) c++; const out = c;
return String(out);
    }
    case "vi-tri-o-to": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = g[0][0]; let pos = 1n; let idx = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { idx++; if (g[i][j] > best) { best = g[i][j]; pos = idx; } } const out = pos;
return String(out);
    }
    case "dem-o-bang-to": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = g[0][0]; for (const row of g) for (const x of row) if (x > best) best = x; let c = 0n; for (const row of g) for (const x of row) if (x === best) c++; const out = c;
return String(out);
    }
    case "hieu-o-to-be": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let hi = g[0][0]; let lo = g[0][0]; for (const row of g) for (const x of row) { if (x > hi) hi = x; if (x < lo) lo = x; } const out = hi - lo;
return String(out);
    }
    case "tong-tru-o-to": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let s = 0n; let best = g[0][0]; for (const row of g) for (const x of row) { s += x; if (x > best) best = x; } const out = s - best;
return String(out);
    }
    case "dem-dong-deu": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) { let ok = 1n; for (const x of row) if (x !== row[0]) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "so-o-vuong-con": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const side = a < b ? a : b; let s = 0n; for (let k = 1n; k <= side; k++) s += (a - k + 1n) * (b - k + 1n); const out = s;
return String(out);
    }
    case "quan-vua-chieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { for (const dr of [-1n, 0n, 1n]) for (const dc of [-1n, 0n, 1n]) { if (dr === 0n && dc === 0n) continue; const rr = b + dr; const cc = c + dc; if (rr >= 1n && rr <= a && cc >= 1n && cc <= a) cnt++; } } const out = cnt;
return String(out);
    }
    case "nuoc-nhay-cua-ma": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[1n,2n],[1n,-2n],[-1n,2n],[-1n,-2n],[2n,1n],[2n,-1n],[-2n,1n],[-2n,-1n]]; for (const d of ds) { const rr = b + d[0]; const cc = c + d[1]; if (rr >= 1n && rr <= a && cc >= 1n && cc <= a) cnt++; } } const out = cnt;
return String(out);
    }
    case "quan-tuong-chieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[-1n,-1n],[-1n,1n],[1n,-1n],[1n,1n]]; for (const d of ds) { let rr = b + d[0]; let cc = c + d[1]; while (rr >= 1n && rr <= a && cc >= 1n && cc <= a) { cnt++; rr += d[0]; cc += d[1]; } } } const out = cnt;
return String(out);
    }
    case "buoc-di-cua-vua": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2], d = ps[3];
const dr = a > c ? a - c : c - a; const dc = b > d ? b - d : d - b; const out = dr > dc ? dr : dc;
return String(out);
    }
    case "so-duong-di-xuong": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const A = Number(a); const B = Number(b); const dp = Array.from({length: A}, () => Array(B).fill(0n)); dp[0][0] = 1n; for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { if (i === 0 && j === 0) continue; if (i > 0) dp[i][j] += dp[i - 1][j]; if (j > 0) dp[i][j] += dp[i][j - 1]; } const out = dp[A - 1][B - 1];
return String(out);
    }
    case "so-o-lech-mau": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const want = (i + j) % 2 === 0 ? 1n : 0n; if (g[i][j] !== want) c++; } const out = c;
return String(out);
    }
    case "dem-dong-co-so-0": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) if (row.some((x) => x === 0n)) c++; const out = c;
return String(out);
    }
    case "vung-nghe-loa": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const side = 2n * n + 1n; const out = side * side;
return String(out);
    }
    case "tong-ghe-mot-cot": {
const ps = input.trim().split(/\s+/).map(BigInt); const n = ps[0], m = ps[1], x = ps[2];
const out = n * x + m * n * (n - 1n) / 2n;
return String(out);
    }
    case "vung-di-bo": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = 2n * n * (n + 1n) + 1n;
return String(out);
    }
    case "so-hinh-chu-nhat-con": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = (a * (a + 1n) / 2n) * (b * (b + 1n) / 2n);
return String(out);
    }
    case "o-mau-den": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const out = (a * b + 1n) / 2n;
return String(out);
    }
    case "duong-nho-nhat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
const dp = Array.from({length: n}, () => Array(m).fill(0n)); dp[0][0] = g[0][0]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (i === 0 && j === 0) continue; if (i === 0) dp[i][j] = dp[i][j - 1] + g[i][j]; else if (j === 0) dp[i][j] = dp[i - 1][j] + g[i][j]; else { const left = dp[i][j - 1]; const up = dp[i - 1][j]; dp[i][j] = (left < up ? left : up) + g[i][j]; } } const out = dp[n - 1][m - 1];
return String(out);
    }
    case "duong-lon-nhat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
const dp = Array.from({length: n}, () => Array(m).fill(0n)); dp[0][0] = g[0][0]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (i === 0 && j === 0) continue; if (i === 0) dp[i][j] = dp[i][j - 1] + g[i][j]; else if (j === 0) dp[i][j] = dp[i - 1][j] + g[i][j]; else { const left = dp[i][j - 1]; const up = dp[i - 1][j]; dp[i][j] = (left > up ? left : up) + g[i][j]; } } const out = dp[n - 1][m - 1];
return String(out);
    }
    case "so-manh-dat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
const seen = Array.from({length: n}, () => Array(m).fill(false)); let comp = 0n; const dirs = [[1,0],[-1,0],[0,1],[0,-1]]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (seen[i][j] || g[i][j] === 0n) continue; comp++; const stack = [[i, j]]; seen[i][j] = true; while (stack.length) { const cur = stack.pop(); const x = cur[0]; const y = cur[1]; for (const d of dirs) { const nx = x + d[0]; const ny = y + d[1]; if (nx >= 0 && ny >= 0 && nx < n && ny < m && !seen[nx][ny] && g[nx][ny] !== 0n) { seen[nx][ny] = true; stack.push([nx, ny]); } } } } const out = comp;
return String(out);
    }
    case "chu-vi-manh-dat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let per = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (g[i][j] === 0n) continue; per += 4n; if (i + 1 < n && g[i + 1][j] !== 0n) per -= 2n; if (j + 1 < m && g[i][j + 1] !== 0n) per -= 2n; } const out = per;
return String(out);
    }
    case "ly-gio-cat": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = 0n; if (n >= 3 && m >= 3) { for (let i = 0; i < n - 2; i++) for (let j = 0; j < m - 2; j++) { const s = g[i][j] + g[i][j + 1] + g[i][j + 2] + g[i + 1][j + 1] + g[i + 2][j] + g[i + 2][j + 1] + g[i + 2][j + 2]; if (s > best) best = s; } } const out = best;
return String(out);
    }
    case "quan-hau-chieu": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1], c = ps[2];
let cnt = 0n; if (b >= 1n && b <= a && c >= 1n && c <= a) { const ds = [[-1n,0n],[1n,0n],[0n,-1n],[0n,1n],[-1n,-1n],[-1n,1n],[1n,-1n],[1n,1n]]; for (const d of ds) { let rr = b + d[0]; let cc = c + d[1]; while (rr >= 1n && rr <= a && cc >= 1n && cc <= a) { cnt++; rr += d[0]; cc += d[1]; } } } const out = cnt;
return String(out);
    }
    case "o-yen-ngua": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { let rowOk = 1n; let colOk = 1n; for (let k = 0; k < m; k++) if (g[i][k] > g[i][j]) rowOk = 0n; for (let k = 0; k < n; k++) if (g[k][j] < g[i][j]) colOk = 0n; if (rowOk === 1n && colOk === 1n) c++; } const out = c;
return String(out);
    }
    case "dem-dong-giong-het": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; const same = (x, y) => x.length === y.length && x.every((v, t) => v === y[t]); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (same(g[i], g[j])) c++; const out = c;
return String(out);
    }
    case "dem-cot-giong-het": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) { let ok = 1n; for (let r = 0; r < n; r++) if (g[r][i] !== g[r][j]) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "bang-doi-xung-cheo": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let ok = n === m ? 1n : 0n; if (ok === 1n) { for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (g[i][j] !== g[j][i]) ok = 0n; } const out = ok;
return String(out);
    }
    case "ba-o-ngang": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; if (m >= 3) for (let i = 0; i < n; i++) for (let j = 0; j < m - 2; j++) if (g[i][j] > 0n && g[i][j + 1] > 0n && g[i][j + 2] > 0n) c++; const out = c;
return String(out);
    }
    case "ba-o-doc": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; if (n >= 3) for (let j = 0; j < m; j++) for (let i = 0; i < n - 2; i++) if (g[i][j] > 0n && g[i + 1][j] > 0n && g[i + 2][j] > 0n) c++; const out = c;
return String(out);
    }
    case "o-nhin-tu-trai": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) { let seen = 0n; let best = 0n; for (const x of row) if (seen === 0n || x > best) { c++; best = x; seen = 1n; } } const out = c;
return String(out);
    }
    case "tich-o-duong": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let p = 1n; let seen = 0n; for (const row of g) for (const x of row) if (x > 0n) { p *= x; seen = 1n; } const out = seen === 1n ? p : 0n;
return String(out);
    }
    case "dem-o-cuc-dai": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; const dirs = [[1,0],[-1,0],[0,1],[0,-1]]; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { let ok = 1n; for (const d of dirs) { const ni = i + d[0]; const nj = j + d[1]; if (ni >= 0 && nj >= 0 && ni < n && nj < m && g[ni][nj] >= g[i][j]) ok = 0n; } if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "dong-toan-duong": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (const row of g) if (row.every((x) => x > 0n)) c++; const out = c;
return String(out);
    }
    case "tong-hai-duong-cheo": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
const pos = new Set(); const lim = n < m ? n : m; for (let i = 0; i < lim; i++) { pos.add(i + ',' + i); pos.add(i + ',' + (m - 1 - i)); } let s = 0n; for (const key of pos) { const parts = key.split(','); s += g[Number(parts[0])][Number(parts[1])]; } const out = s;
return String(out);
    }
    case "dem-cot-toan-0": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let j = 0; j < m; j++) { let ok = 1n; for (let i = 0; i < n; i++) if (g[i][j] !== 0n) ok = 0n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "dem-cot-co-duong": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let c = 0n; for (let j = 0; j < m; j++) { let ok = 0n; for (let i = 0; i < n; i++) if (g[i][j] > 0n) ok = 1n; if (ok === 1n) c++; } const out = c;
return String(out);
    }
    case "tong-chu-dau-cuoi": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const t = n.toString(); const out = BigInt(t[0]) + BigInt(t[t.length - 1]);
return String(out);
    }
    case "tong-vuot-truoc": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let s = 0n; for (let i = 1; i < a.length; i++) if (a[i] > a[i - 1]) s += a[i]; const out = s;
return String(out);
    }
    case "vi-tri-bat-giam": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let ans = 0n; for (let i = 1; i < a.length; i++) { if (a[i] < a[i - 1]) { ans = BigInt(i + 1); break; } } const out = ans;
return String(out);
    }
    case "dem-xuat-hien-mot": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (const x of a) { let t = 0; for (const y of a) if (y === x) t++; if (t === 1) c++; } const out = c;
return String(out);
    }
    case "dem-doi-huong": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let i = 2; i < a.length; i++) { const d1 = a[i - 1] - a[i - 2]; const d2 = a[i] - a[i - 1]; if (d1 !== 0n && d2 !== 0n && ((d1 > 0n) !== (d2 > 0n))) c++; } const out = c;
return String(out);
    }
    case "so-cum-lien": {
const s = input.trim();
let c = 0n; let prev = ''; for (const ch of s) { if (ch !== prev) { c++; prev = ch; } } const out = c;
return String(out);
    }
    case "doan-khac-dai": {
const s = input.trim();
let best = 0n; for (let i = 0; i < s.length; i++) { let seen = ''; for (let j = i; j < s.length; j++) { if (seen.includes(s[j])) break; seen += s[j]; const L = BigInt(j - i + 1); if (L > best) best = L; } } const out = best;
return String(out);
    }
    case "tu-chu-kep": {
const s = input.trim();
let c = 0n; for (const w of s.split(' ')) { if (!w) continue; let ok = false; for (let i = 1; i < w.length; i++) if (w[i] === w[i - 1]) ok = true; if (ok) c++; } const out = c;
return String(out);
    }
    case "tong-chu-chan-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; let x = n; while (x > 0n) { const d = x % 10n; if (d % 2n === 0n) s += d; x /= 10n; } const out = s;
return String(out);
    }
    case "dem-chu-khac-n": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const out = BigInt(new Set(n.toString()).size);
return String(out);
    }
    case "uoc-le-lon": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; while (x % 2n === 0n) x /= 2n; const out = x;
return String(out);
    }
    case "chenh-chu-ke": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let s = 0n; let y = n; let prev = y % 10n; y /= 10n; while (y > 0n) { const d = y % 10n; const diff = d > prev ? d - prev : prev - d; s += diff; prev = d; y /= 10n; } const out = s;
return String(out);
    }
    case "so-lon-khong-lap": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
let x = n; while (x > 0n) { let y = x; let seen = 0n; let ok = 1n; while (y > 0n) { const d = y % 10n; const bit = 1n << d; if ((seen & bit) !== 0n) ok = 0n; seen |= bit; y /= 10n; } if (ok === 1n) break; x--; } const out = x;
return String(out);
    }
    case "chu-so-nhieu": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const t = n.toString(); let best = -1; let bd = 0n; for (let d = 0; d <= 9; d++) { let c = 0; for (const ch of t) if (ch === String(d)) c++; if (c > best) { best = c; bd = BigInt(d); } } const out = bd;
return String(out);
    }
    case "tong-chu-vi-le": {
const n = BigInt((input.trim().split(/\s+/)[0]) || '0');
const t = n.toString(); let s = 0n; for (let i = 0; i < t.length; i += 2) s += BigInt(t[i]); const out = s;
return String(out);
    }
    case "den-nhay-luot": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
const on = Array(Number(a)).fill(0); for (let t = 1n; t <= b; t++) { for (let x = t; x <= a; x += t) on[Number(x - 1n)] ^= 1; } const out = BigInt(on.reduce((s, v) => s + v, 0));
return String(out);
    }
    case "so-ngay-doc-them": {
const ps = input.trim().split(/\s+/).map(BigInt); const a = ps[0], b = ps[1];
let left = a; let day = 0n; let read = b; while (left > 0n) { left -= read; read += 1n; day++; } const out = day;
return String(out);
    }
    case "so-cap-cung-gia": {
const ls = input.trim().split(/\n/); const n = BigInt(ls[0]); const a = ls[1].trim().split(/\s+/).filter(Boolean).map(BigInt);
let c = 0n; for (let v = 1n; v <= 40n; v++) { let t = 0n; for (const x of a) if (x === v) t++; c += t / 2n; } const out = c;
return String(out);
    }
    case "lon-nhat-cheo": {
const ls = input.trim().split(/\n/); const nm = ls[0].trim().split(/\s+/).map(Number); const n = nm[0], m = nm[1]; const g = ls.slice(1, 1 + n).map(row => row.trim().split(/\s+/).filter(Boolean).map(BigInt));
let best = 0n; const t = n < m ? n : m; for (let i = 0; i < t; i++) if (g[i][i] > best) best = g[i][i]; const out = best;
return String(out);
    }
    default: return '0';
  }
}
