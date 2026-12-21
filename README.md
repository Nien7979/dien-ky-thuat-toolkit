# Điện Kỹ Thuật Toolkit

Thư viện + CLI tính toán điện cơ bản cho thợ điện, kỹ thuật PLC và học viên điện — viết gốc bằng Python, chỉ dùng thư viện chuẩn, không cần cài thêm gì.

## Tính năng
- **Định luật Ohm**: tính U/I/R/P từ 2 đại lượng đã biết.
- **Dòng động cơ**: 1 pha/3 pha, có hệ số công suất và hiệu suất.
- **Sụt áp dây dẫn**: dây đồng/nhôm, kiểm tra chuẩn ≤5%.
- **Chọn MCCB**: theo dòng tải × hệ số an toàn (mặc định 1,25).
- **Tụ bù**: dung lượng kVAr để nâng cosφ lên mục tiêu.

Mọi hàm kiểm tra đầu vào và báo lỗi rõ ràng thay vì trả số sai.

## Chạy thử
```bash
python3 -m src.cli motor --kw 15
python3 -m src.cli drop --a 32 --m 50 --mm2 10
python3 -m src.cli mccb --a 40
python3 -m src.cli bu --kw 100 --pf 0.8
```

## Kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## Lưu ý an toàn
Kết quả là tính toán tham khảo. Thiết kế/thi công điện thật phải đối chiếu tiêu chuẩn hiện hành, điều kiện lắp đặt thực tế và được người có chuyên môn kiểm tra.

## Giấy phép
MIT — xem file LICENSE.

## Tải ứng dụng (Windows / macOS / Android / iOS)
- **Windows**: file `dien-ky-thuat-toolkit-windows.exe` trong [Releases](https://github.com/Nien7979/dien-ky-thuat-toolkit/releases) — chạy trực tiếp.
- **macOS** (Apple Silicon): `dien-ky-thuat-toolkit-macos.zip` trong Releases — giải nén, chuột phải app → Mở lần đầu.
- **Android**: `dien-ky-thuat-toolkit-android.apk` trong Releases — cài trực tiếp.
- **iOS/iPhone**: mở https://nien7979.github.io/dien-ky-thuat-toolkit/ bằng Safari → Chia sẻ → **Thêm vào Màn hình chính** (PWA chạy offline). Không có IPA cài trực tiếp vì Apple yêu cầu ký bằng tài khoản Apple Developer trả phí.
- Chạy từ mã nguồn: `python3 app.py` (GUI) hoặc xem thư mục `web/` (PWA).
