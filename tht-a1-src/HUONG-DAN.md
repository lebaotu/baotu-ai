# Mã nguồn kho đề Tin học trẻ bảng A1

Thư mục này là mã nguồn để sinh kho và đóng lại thành một file `index.html`. Không có `node_modules`. Mỗi bài gốc là một thuật toán. Đổi câu chuyện không được tính là bài mới.

## Số liệu đo trên bản này

Đếm từ `src/lib/tht/goc-molds.ts` sau lệnh `python3 scripts/gen_goc.py`:

- 525 bài gốc, 525 mã, 525 tên, 525 đoạn Python khác nhau (so khoảng trắng).
- Chuẩn hóa hằng số trong thân Python (`!=`/`<=`/`>=` gộp về `==`/`<`/`>`): 0 nhóm còn lại.
- Đã bỏ 19 bài chỉ đổi hằng số trong 17 nhóm cũ, và thay thêm `ma-chu-cuoi` (cùng thuật toán với `ma-chu-dau`, chỉ khác chỉ số 0 và -1) bằng `vi-tri-chu-lap`. `dem-co-chu-bay` (cùng dạng với đếm chữ 0, chỉ đổi chữ 7) được thay bằng `so-lon-khong-lap`.
- Dễ 189, Trung bình 237, Nâng cao 99.
- Câu chuyện: 525 đoạn, 4–6 câu, ít nhất 60 chữ, trung bình 73,0 chữ, nhiều nhất 116 chữ. 10 bài cờ được viết tay. Các bài còn lại do bộ soạn câu dựng từ quy tắc của bài, một câu nêu nơi chốn, và một ví dụ số nhỏ. Không còn 4 câu khung cũ (“đang giải bài”, “gặp bài”, “mở vở”, “cần làm xong”, “và đọc đề”).
- Bộ đối chiếu trong `gen_goc.py` chạy 2120 mẫu (4 mẫu nhỏ mỗi bài, cộng các ví dụ bắt buộc của 10 bài cờ): Python, Scratch và JavaScript lệch 0. Mẫu Scratch không chạy tới cận 60% của đề (n có thể tới 1 000 000).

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

Không đưa bài vẽ, tô màu, bút Scratch hay trò chơi di chuyển nhân vật. Python là lời giải được chấm. Scratch là đáp án chữ, không phải file `.sb3`, và thống nhất viết “xóa”.

## Mở bằng nhấp đúp

Trình duyệt chặn `Worker` khi địa chỉ là `file://`. Trang tạo Worker từ Blob. Nếu cạnh `index.html` có `pyodide/boot-data.js` thì Python chạy ngay trên trang, không cần mạng. File `boot-data.js` chỉ nằm trong `tht-a1-offline.zip`. Thư mục `tht-a1/pyodide` trên GitHub chỉ giữ `py-worker.js`.

## Cách chạy lại trang một file

Cần Node.js và Python 3. Trong kho gốc của ứng dụng (không phải thư mục này nếu thiếu `package.json`):

```bash
python3 scripts/gen_goc.py
npx vite build --config vite.pages.config.ts
node scripts/pack-offline.mjs
```

`gen_goc.py` ghi `src/lib/tht/goc-core.ts` và `goc-molds.ts`, rồi dừng nếu trùng thuật toán, Scratch lệch Python, hoặc JavaScript lệch Python.

Mỗi dạng giữ khoảng 10–20% kho. Dễ và Trung bình không vượt khoảng 1 000 000. Nâng cao mới dùng công thức hoặc số đến 10^12, và vẫn có subtest 40% với dữ liệu nhỏ hơn subtest 60%.

## Sao chép ra trang GitHub

Chép `dist-usb/index.html` đè lên `tht-a1/index.html`. Chép `public/tht-a1-offline.zip` đè lên `tht-a1/tht-a1-offline.zip`. Chép `dist-usb/HUONG-DAN.txt` đè lên `tht-a1/HUONG-DAN.txt`. Không thay thư mục `tht-a1/pyodide`.
