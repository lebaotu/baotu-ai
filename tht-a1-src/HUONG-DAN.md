# Mã nguồn kho đề Tin học trẻ bảng A1

Thư mục này là mã nguồn để sinh kho và đóng lại thành một file `index.html`. Không có `node_modules`. Mỗi bài gốc là một thuật toán. Đổi câu chuyện không được tính là một bài mới.

## Số liệu đang đóng trong bản này

Đếm trực tiếp từ `src/lib/tht/goc-molds.ts`:

- 525 bài gốc, 525 mã bài, 525 tên, 525 đoạn chương trình Python khác nhau.
- 0 bài chỉ đổi cốt truyện.
- Dễ 189, Trung bình 237, Nâng cao 99.

| Dạng | Dễ | Trung bình | Nâng cao | Tổng | Tỷ lệ |
|---|---:|---:|---:|---:|---:|
| Số học | 29 | 24 | 11 | 64 | 12,2% |
| Tính toán đời sống | 34 | 22 | 8 | 64 | 12,2% |
| Dãy số và mảng | 30 | 33 | 8 | 71 | 13,5% |
| Xâu ký tự | 29 | 30 | 8 | 67 | 12,8% |
| Đếm và quy luật | 11 | 42 | 14 | 67 | 12,8% |
| Mô phỏng | 25 | 24 | 15 | 64 | 12,2% |
| Tham lam đơn giản | 14 | 38 | 12 | 64 | 12,2% |
| Lưới và bảng | 17 | 24 | 23 | 64 | 12,2% |

Không đưa bài vẽ, tô màu, bút Scratch hay trò chơi di chuyển nhân vật. Python là lời giải được chấm. Scratch chỉ là đáp án chữ, không phải file `.sb3`.

## Cách chạy lại trang một file

Cần Node.js và Python 3.

```bash
cd tht-a1-src
npm install
npm run build:html
```

File thành phẩm là `tht-a1-src/dist/index.html`. Mở bằng trình duyệt. Chấm Python trên mạng dùng Pyodide tải từ internet. Bản USB nằm ở `../tht-a1/tht-a1-offline.zip`: giải nén rồi nhấp đúp `index.html`, và giữ nguyên thư mục `pyodide` cạnh file.

## Cách thêm một bài gốc

1. Mở file dạng tương ứng trong `scripts/`: `goc_fill.py` (số học), `goc_doisong.py`, `goc_dayso.py`, `goc_xau.py`, `goc_dem.py`, `goc_mo.py`, `goc_tham.py`, `goc_hinh.py`.
2. Thêm một lời gọi cùng kiểu các bài sẵn có. Mỗi bài cần mã riêng, tên riêng, một đoạn Python chưa dùng, một đoạn JavaScript ra cùng kết quả, và Scratch bắt đầu bằng `khi bấm vào lá cờ xanh`.
3. Không thêm bài vẽ. Không dùng số âm trong dữ liệu và kết quả.
4. Chạy:

```bash
python3 scripts/gen_goc.py
npm run build:html
```

Lệnh sinh kho ghi lại `src/lib/tht/goc-core.ts` và `src/lib/tht/goc-molds.ts`, rồi đối chiếu Python với JavaScript. Nếu trùng thuật toán hoặc lệch kết quả, lệnh dừng và không ghi đè thành công.

Mỗi dạng nên giữ khoảng 10–20% kho. Dễ và Trung bình giữ giới hạn khoảng không quá 1 000 000. Nâng cao mới dùng công thức hoặc số đến 10^12, và vẫn có subtest 40% với dữ liệu nhỏ.

## Sao chép ra trang GitHub

Sau khi có `dist/index.html`, chép đè lên `tht-a1/index.html`. Không thay thư mục `tht-a1/pyodide`. Ảnh `tht-a1/og.jpg` giữ nguyên nếu không vẽ ảnh mới.
