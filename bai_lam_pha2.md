# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:Ngô Thiên Thạch**
- **Lớp:CNTT7**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:https://chatgpt.com/c/6b20a7a4-a9b4-83ec-873d-530f49ad0318**

## 4.6. Bệnh nhân rời hàng chờ

> Chấm trực tiếp trên file smilecare/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file smilecare/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.04s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("HS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có HS-111, bệnh nhân đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444
   roi_hang trả True; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm HS-444: to_list() = ['HS-111', 'HS-222', 'HS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng HS-111, HS-222; gọi roi_hang("HS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 bệnh nhân, bệnh nhân đó rời hàng | Đúng| |
| TH3. Bệnh nhân cuối rời hàng, sau đó thêm 1 bệnh nhân mới | Đúng| |
| TH4. Mã hồ sơ không có trong hàng |Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Có thể phải duyệt toàn bộ danh sách để tìm node cần xóa |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) |Chỉ cần thay đổi các liên kết next, không cần duyệt danh sách |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là O(n) vì vẫn phải tìm node có giá trị value. Danh sách liên kết đôi chỉ giúp việc gỡ node nhanh hơn khi đã biết node cần xóa, chứ không làm giảm thời gian tìm kiếm
