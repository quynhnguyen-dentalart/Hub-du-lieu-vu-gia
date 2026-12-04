# BÁO CÁO BÀN GIAO v1 — Le Parc Place (concept "Review BĐS Luxury")

**Trạng thái:** Chờ duyệt bản v1.
**File giao:** `v1.mp4`, `QA_CONTACT_SHEET_v1.jpg`, `QA_report_v1.json` (số đo đầy đủ).

## 1. Thông số kỹ thuật thực đo

| Chỉ số | Giá trị | Quy tắc |
|---|---|---|
| Thời lượng | 92,46 s | R2 ✅ |
| Độ phân giải / FPS | 1080×1920 / 30 fps CFR | R1 ✅ |
| Video | H.264 High, 12,8 Mbps | R1 ✅ |
| Âm thanh | AAC 48 kHz, 263 kbps | R1 ✅ |
| Độ to | **−14,1 LUFS**, True Peak −1,8 dBTP, LRA 1,7 LU | R31 ✅ |
| Giọng vs nhạc nền | 9,9 LU | R32 ✅ |

## 2. Self-QA theo locked-rules

| Quy tắc | Kết quả đo | Đạt |
|---|---|---|
| R3 | Lời nói ở 0 ms, chữ đầu tiên ở 30 ms | ✅ |
| R7 | 50 khoảng nghỉ, dài nhất 370 ms, 0 khoảng > 400 ms | ✅ |
| R8 | Mọi điểm cắt đặt giữa khoảng nghỉ, đệm ≥ 60/80 ms | ✅ |
| R13–R16 | Chữ ở 17–66% H, lề ≥ 15%, **0 khung chữ chạm mặt** | ✅ |
| R19 | Lệch chữ so với giọng: trung vị +20 ms (0 → +60 ms) | ✅ |
| R20 | Cỡ mặt 13,9–15,8% (P10–P90), tâm Y 37%, tâm X 51% | ✅ |
| R22 | Push-in ở Hook; jump punch +8% (cảnh 3), +7% (cảnh 5) | ✅ |
| R28 | Hard cut 82,6% (19/23), 4 chuyển cảnh có hiệu ứng | ✅ |
| R29 | Page Peel 0,27 s · Spin 0,17 s · Flash light-leak 0,43 s · Blur + Flash 0,37 s | ✅ |
| R33 | 9 SFX: 5 cho chuyển cảnh, 3 pop cho đồ họa, 1 sting kết | ✅ |
| R35 | A-Roll: sat 40,1%, R−B +39,7, P2/P98 35/204, cháy sáng 0,1% | ✅ |
| R37 | Không vignette, không scrim dưới chữ | ✅ |

## 3. Điểm lệch so với DNA (do source/kịch bản), cần Anh quyết định

1. **Tỷ lệ A-Roll chỉ 16,7%** (DNA là 66%). Kịch bản có 6/9 cảnh là voice, và source chỉ có 3 cảnh MC nói trực tiếp. B-Roll căn hộ chiếm 44,2%, motion graphic chiếm 39,1%.
2. **Không có bản đồ vệ tinh, sa bàn, hợp đồng thật hay cảnh bãi đỗ xe** trong source. Cảnh 4, 7, 8 được dựng bằng thẻ thông tin trên nền tối. Sơ đồ 4 tầng đỗ xe có ghi "Hình minh họa". Cảnh 5 nói "nhìn rõ tên văn bản" nhưng MC không cầm hợp đồng, nên tên văn bản được thể hiện bằng chữ.
3. **Take cảnh 3 (DJI_0127)** nói "slot đỗ **xe**", trong khi kịch bản ghi "slot đỗ **ô tô**". Không take nào khớp 100%. Em chọn take nói đúng "hợp đồng mua bán **để xe** riêng".
4. **Nhạc nền là nhạc gốc em tự tổng hợp** (78 BPM, không vướng bản quyền). Nếu Anh có nhạc bản quyền, em sẽ thay.
5. **Không có watermark kênh** (R39), vì chưa có file logo hoặc watermark.
6. **Số điện thoại 0986 254 566** lấy từ kịch bản, nơi số này đang để trong ngoặc vuông. Anh xác nhận giúp em đây là số thật.

## 4. Công cụ dùng
FFmpeg, OpenCV, faster-whisper medium (nhận diện giọng nói theo từ), HyperFrames 0.10.14 (chữ và motion graphic), font Be Vietnam Pro (OFL).
