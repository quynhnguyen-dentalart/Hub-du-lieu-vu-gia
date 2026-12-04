# HỒ SƠ DNA — Concept "Review BĐS Luxury"

**Video tham chiếu:** `hongdang.mp4` · **Ngày phân tích:** 04/12/2026 · **Trạng thái:** Chờ duyệt Giai đoạn 1

**Quy ước độ tin cậy:**
- **[ĐO]**: số liệu đo bằng công cụ (FFmpeg, OpenCV, Whisper).
- **[QS]**: quan sát trực tiếp từng khung hình.
- **[SL]**: suy luận từ số đo, cần Anh xác nhận.
- **[GH]**: giới hạn, chưa đo được.

**Công cụ đã dùng:**
- `ffprobe` (metadata), `ebur128` (LUFS, True Peak), `scdet` và `select=scene` (điểm cắt), `silencedetect` (khoảng nghỉ).
- `faster-whisper medium` (lời thoại theo từ).
- OpenCV: đo 3.585/3.585 khung (màu chữ HSV, hộp chữ, khuôn mặt Haar, luma, saturation, vignette).
- FFT (phổ âm và nhịp BGM).
- Dữ liệu thô nằm trong `analysis/`.

---

## 0. Thông số kỹ thuật nguồn [ĐO]

| Thông số | Giá trị | Ghi chú |
|---|---|---|
| Thời lượng | **119,5 s** | |
| Độ phân giải | 576×1024 (9:16) | Bản tải về đã nén lại. Bản gốc gần như chắc chắn là 1080×1920 [SL] |
| FPS | **30/1** (CFR, 3.585 khung) | |
| Video | H.264 ~1,1 Mbps | |
| Âm thanh | AAC stereo 44,1 kHz, **32 kbps** | Bitrate thấp, nên phép đo âm thanh có sai số |

---

## 1. CẤU TRÚC & NHỊP ĐỘ

### 1.1 Cấu trúc 3 phần [ĐO + QS]

| Phần | Thời gian | Thời lượng | Nội dung | Hình thức |
|---|---|---|---|---|
| **HOOK** | 0,00–9,80 | 9,8 s (8,2%) | So sánh giá: "5 tỷ → chung cư nội đô **vs** liền kề mặt tiền 7m 5 tầng" + tên dự án | MC đứng một mình nói thẳng vào máy, 4 cụm chữ liên tiếp |
| **BODY** | 9,80–103,37 | 93,6 s (78,3%) | Hội thoại hỏi–đáp MC ↔ chuyên viên tư vấn; xen 3 đoạn bản đồ motion graphic | 2-shot wide ↔ close MC ↔ MAP |
| **CLOSE + CTA** | 103,37–119,50 | 16,1 s (13,5%) | Đổi bối cảnh ngoài trời (rừng tre): tổng kết giá trị → câu hỏi kéo comment (113,82–117,74) | MC một mình nói vào máy, có jump cut |

- **Kiểu Hook [QS]:** con số giá tiền đặt ở **giây 0**, không có intro hay logo. Từ đầu tiên bắt đầu ở **0,00 s** và chữ đầu tiên hiện ở **0,17 s**.
- **Kiểu CTA [ĐO]:** CTA bằng lời, mời comment ("Anh chị nghĩ sao… hãy comment cho Đăng biết nhé"). **Không có** hotline hay thẻ CTA bằng chữ. Sau từ cuối còn **1,76 s** đuôi (117,74 → 119,50).

### 1.2 Nhịp cắt [ĐO]
- **Có 28 cảnh** (27 điểm chuyển: 23 hard cut, 4 chuyển cảnh có hiệu ứng). Bảng cảnh đầy đủ ở mục 4.3.
- Trung bình **4,27 s/cảnh** trên toàn video. Nếu chỉ tính A-Roll: **3,18 s/cảnh** (25 cảnh).
- Cảnh A-Roll ngắn nhất **0,84 s**, dài nhất **9,80 s** (Hook). Đa số A-Roll trong Body dài **1,4–5,1 s**.
- Ba đoạn MAP dài 20,8 s, 5,8 s và 13,4 s. Bên trong mỗi đoạn, **cứ 1,5–2,5 s lại có một nhịp hoạt hình mới** (hiện nhãn, thẻ, đường viền), nên mắt luôn có điểm mới để nhìn [QS].

### 1.3 Khoảng nghỉ & nhịp thở [ĐO]
- Tốc độ nói: **568 âm tiết / 117,74 s ≈ 4,8 âm tiết/giây**, tức nói nhanh và liền mạch.
- Khoảng nghỉ đo bằng `silencedetect` (−35 dB, ≥150 ms): có **31 khoảng**, dài **152–395 ms**, thường gặp **160–290 ms**. **Không có khoảng nghỉ nào trên 400 ms.** Các khoảng lặng dài đã bị cắt bỏ hết.
- **Điểm cắt nằm trong khoảng nghỉ.** Ví dụ: cắt ở 9,80 (nghỉ 9,73–9,99), 47,00 (46,87–47,24), 76,87 (76,56–76,92), 83,03 (82,86–83,07), 102,53 (102,44–102,69), 113,70 (113,52–113,90). Cảnh mới bắt đầu trước từ kế tiếp khoảng **50–250 ms**, nên không bị cụt âm đầu.
- Đầu video: 0 ms trước từ đầu tiên (vào thẳng). Cuối video: 1,76 s đuôi chỉ còn nhạc.
- [GH] Whisper kéo dài mốc từ nên không đo được khoảng nghỉ giữa các từ trong cùng câu. Khoảng nghỉ chỉ đo được bằng mức năng lượng âm.

---

## 2. HỆ THỐNG CHỮ & HIỆU ỨNG CHỮ

### 2.1 Nguyên tắc nội dung chữ [QS]
- **Không có phụ đề chạy liên tục.** Chữ chỉ dùng cho **từ khóa, con số, tên dự án và lợi ích bán hàng (USP)**: "TỪ 5 TỶ", "MẶT TIỀN 5 TẦNG – 7M", "RỘNG 7-8M", "ĐỂ 2-3 XE", "ĐA DẠNG", "HỆ SINH THÁI ĐỒNG BỘ".
- **Mật độ [ĐO]:** khoảng **15 cụm chữ** trong 79,5 s A-Roll, trung bình **1 cụm mỗi 5,3 s**. Chữ có mặt khoảng **45% thời lượng A-Roll**.
- Mỗi cụm hiển thị **1,5–3,8 s**, trung vị **≈2,0 s**.

### 2.2 Cấu trúc cụm chữ [QS]

| Kiểu | Thành phần | Ví dụ |
|---|---|---|
| **2 tầng (phổ biến nhất)** | **Tầng chính**: chữ đậm nghiêng, chuyển màu. **Tầng phụ**: chữ mảnh, nhỏ, đặt **trên** (nhãn) hoặc **dưới** (giải thích) | "Mặt tiền / RỘNG 7-8M", "ĐA DẠNG / chức năng sử dụng", "Tại dự án / HÒA LẠC METRO CITY", "ĐỂ 2-3 XE / thoải mái" |
| **3 tầng** | Nhãn nhỏ, rồi dòng chính, rồi dòng thông số nhỏ | "DÒNG / BIỆT THỰ VEN HỒ / RỘNG 10-15M" (69,6 s) |
| **Trộn độ đậm** | Chữ mảnh, cạnh **con số rất đậm**, cạnh đơn vị nhỏ thấp hơn (kiểu chỉ số dưới) | "Liền kề **5** tỷ" (3,2 s) |
| **1 tầng 2 dòng** | Tên riêng chia 2 dòng | "HÒA LẠC / METRO CITY" (16,3 s) |

- **Không dùng** thanh nền Pill/Tag và không dùng hộp nền.
- Có **icon tĩnh nhỏ**: số trong vòng tròn "②" trước "MẶT ĐƯỜNG", và **gạch chân cong (swoosh)** dưới "THOẢI MÁI".

### 2.3 Font, cỡ, màu, hiệu ứng viền/bóng

**Font [QS]:**
- **Tầng chính:** geometric sans-serif, độ đậm **Black/Heavy**, **nghiêng ~8–12°**, chữ IN HOA. Nhìn giống họ Gilroy/Montserrat Black Italic. [GH] Không nhận diện được chính xác tên font.
- **Tầng phụ:** sans-serif **Light/Regular**, chữ thường hoặc IN HOA nhỏ, không nghiêng. Có biến thể **nghiêng mảnh** cho nhãn ("Mặt tiền", "Tại dự án").

**Cỡ chữ [ĐO]** (theo hộp chữ, có tính dấu tiếng Việt):
- Tầng chính 1 dòng cao **5,4–7,8% chiều cao khung**, tức 55–80 px trên 1024, tương đương **104–150 px trên 1920**.
- Tầng chính 2 dòng cao **12–13%**.
- Tầng phụ ≈ **2,5–3,5%** chiều cao khung [ước lượng theo QS].
- Chiều rộng cụm chính chiếm **55–75% chiều ngang**.

**Màu [ĐO, trung vị pixel]:**

| Hệ màu | Sáng (P90) | Giữa (trung vị) | Tối (P10) | Dùng cho |
|---|---|---|---|---|
| **Cyan → xanh dương (màu chủ đạo)** | `#10EBFF` / `#27EAFF` | `#02E0FE` | `#00ACF6` / `#0098E8` | Từ khóa, USP (khoảng 80% số cụm) |
| **Vàng → vàng gold** | `#FFFF57` | `#F6FC12` / `#EDCC0C` | `#DAA900` | **Giá tiền và tên dự án** ("5 tỷ", "HÒA LẠC METRO CITY", "192 căn thấp tầng") |
| Xanh teal trầm | `#42C5DF` | `#30BAD6` | `#147FCF` | Biến thể "BIỆT THỰ VEN HỒ" |
| Trắng | `#FFFFFF` | | | Tầng phụ / nhãn |

- **Chuyển màu [QS]:** dọc, **sáng ở trên, đậm ở dưới**: cyan sáng xuống xanh dương; vàng chanh xuống vàng cam.
- **Viền:** không có [QS].
- **Bóng đổ [QS]:** **bóng đổ tối, mềm**, lệch xuống-phải khoảng **2–4 px trên khung 576** (≈0,5% chiều rộng), độ mờ ~50–60%.
- **Glow:** không có trên A-Roll. Chỉ có **glow neon** trên đồ họa bản đồ.
- **Giãn dòng:** khoảng cách giữa tầng chính và tầng phụ rất sát, tầng phụ **lồng vào hoặc chạm** tầng chính (≈0–10% chiều cao chữ).

### 2.4 Vị trí đặt chữ [ĐO]
- **Căn giữa ngang:** tâm X = **49–50%** chiều rộng.
- **Lề an toàn trên A-Roll:** lề trái ≥ **11,6%** (67 px / 576), lề phải ≥ **14%**. Chỉ nhãn trên bản đồ mới ra sát mép.
- **Hai dải Y được dùng:**
  - **Dải TRÊN 11,7–31%:** trên đỉnh đầu, đè lên vùng tán cây hoặc nền. Dùng cho Hook, tên dự án và câu tổng kết.
  - **Dải GIỮA-NGỰC 53–69%:** trên áo, ngay dưới cằm. Dùng cho USP trong hội thoại.
- **Vùng không đặt chữ:**
  - **30–50%:** vùng mặt; tâm mặt MC đo được ở 36–43%.
  - **Dưới 70%:** vùng giao diện nền tảng và watermark.
- **Quy tắc né mặt [QS]:** khi mặt MC to (close shot), chữ chuyển xuống dải ngực. Khi 2-shot (mặt nhỏ, nằm thấp), chữ có thể ở dải trên.
- **Watermark kênh [ĐO+QS]:**
  - Chữ "Hồng Đăng / BĐS hàng hiệu", trắng mờ ~50%, ở góc dưới-trái (X 8–22%, Y 77–81%), hiển thị suốt video.
  - Dòng "Video hợp tác cùng KITA Group" nghiêng, xuất hiện 0–~3 s, Y ≈ 76%.

### 2.5 Hiệu ứng chữ & đồng bộ với giọng [ĐO + QS]

**Hiệu ứng vào (4 kiểu):**
1. **Quét sáng màu (color light-up):** chữ hiện với màu xanh đậm rồi sáng dần lên cyan trong **200–330 ms**, kèm dịch nhẹ. Đây là kiểu chủ đạo ("ĐỂ 2-3 XE" 74,80 → 75,03; "HÒA LẠC" 16,30 → 16,53).
2. **Bật ngay (pop/hard-in)** trong **33–67 ms** (1–2 khung): 5,97 s, 59,30 s, 112,17 s.
3. **Hiện theo từng từ (word-by-word)**, mỗi từ mờ + nhòe dần vào trong **~100 ms**, khớp với nhịp nói: "CHUYÊN · GIA, · TRÍ THỨC" (103,80 → 104,03+).
4. **Trôi ngang chậm:** chữ mảnh "Liền kề" dịch phải ~6% chiều rộng trong 240 ms đầu.

**Hiệu ứng ra:**
- **Tắt cứng, trùng điểm cắt**: 18,40/18,43; 62,03/62,07; 66,53/66,57; 71,63/71,67; 78,23/78,27; 113,67/113,70.
- Hoặc **thay bằng cụm kế tiếp** (2,80 → 3,20).

**Đổi màu tại chỗ:** "HÒA LẠC METRO CITY" chuyển **vàng → cyan** ở 112,17 s.

**Độ trễ so với lúc bắt đầu từ khóa [ĐO]:**

| Cụm chữ | Lệch so với từ khóa |
|---|---|
| "5" | 0 ms |
| "mặt" | +87 ms |
| "Hòa Lạc" | −7 ms |
| "All-in-one" | +87 ms |
| "ai" | 0 ms |
| "căn" | +27 ms |
| "thì" | −7 ms |
| "những" | +67 ms |
| "2" | −27 ms |
| "Khi" | +147 ms |
| "sinh" | +53 ms |
| "là" | +27 ms |

Trung vị là **+27 ms**, dải dao động **−27 đến +207 ms**. Nghĩa là chữ xuất hiện **cùng lúc hoặc trễ tối đa ~100 ms** sau khi giọng bắt đầu nói từ khóa.

---

## 3. A-ROLL & CHUYỂN ĐỘNG MÁY

**Phân bổ thời lượng [ĐO]:**

| Loại A-Roll | Thời lượng | Tỷ lệ |
|---|---|---|
| A-Roll tổng | 79,5 s | **66,5%** |
| MC một mình nói vào máy (Hook + Close) | 25,9 s | 21,7% |
| Close MC trong hội thoại | 26,8 s | 22,4% |
| 2-shot wide | 26,8 s | 22,4% |

**Khung hình theo loại cảnh [ĐO, khuôn mặt Haar]:**

| Loại cảnh | Cao mặt / H | Tâm mặt Y | Tâm mặt X | Cỡ cảnh |
|---|---|---|---|---|
| MC một mình nói vào máy | 13–15% (Hook) → 15–17% (Close) | **36–38%** | **46–53%** (giữa) | Trung cảnh: đầu → đùi |
| Close MC trong hội thoại | 13–17% | 33–38% | **59–72%** (lệch phải 1/3, nhìn sang trái về phía người đối diện) | Cận trung: đầu → bụng |
| 2-shot wide | 5–6% | 41–44% | Cả hai người, MC bên trái | Toàn thân, máy đứng yên |

**Chuyển động máy:**
- **Hội thoại:** máy **đứng yên (locked-off)**. Độ đổi cỡ mặt trong cảnh chỉ −0,5 đến −2,8%/s, nằm trong sai số đo [ĐO].
- **Phóng to nhấn ý:** thực hiện bằng **cắt từ 2-shot sang close cùng góc máy** (mặt to lên +237% ở 13,5 s, +30% ở 78,27 s) thay vì zoom mượt [ĐO]. Có thể đây là crop kỹ thuật số từ bản quay độ phân giải cao [SL].
- **Push-in chậm:** cỡ mặt tăng dần ở Hook (0–9,8 s) và Close (103,7–109,3 s), khoảng **+5–9%/s** [ĐO, Haar có sai số ±10%]. Có thể là zoom kỹ thuật số hoặc MC bước lại gần máy [SL]. Đường cong easing không đo được [GH]. Đề xuất dùng ease-in-out tuyến tính chậm.
- **Jump cut ở đoạn Close:** 109,33 s **+7%** (punch-in), 113,70 s **−8%** (punch-out). Cắt giữa hai câu nói.
- **Theo dõi mặt (face tracking):** không có (máy tĩnh) [QS].

---

## 4. B-ROLL & BỐ CỤC

### 4.1 Tỷ lệ [ĐO]
- **B-Roll = 33,5% (40,0 s), 100% là motion graphic bản đồ vệ tinh.** Không có cảnh quay thực địa nào.
- **Tất cả B-Roll đều tràn khung.** Không có chia khung 50/50, ⅓, PiP hay thẻ tài liệu.
- Hình ảnh sản phẩm (shophouse, biệt thự) chỉ xuất hiện dưới dạng **thẻ ảnh nhỏ bo góc, viền trắng, có đường dẫn (leader line)** gắn lên bản đồ.

### 4.2 Ngữ pháp motion graphic bản đồ [QS]
1. Nền **ảnh vệ tinh tối** (luma trung bình 25–53/255, ~25% pixel gần đen), độ bão hòa thấp.
2. Tên khu vực bằng chữ **cyan đậm nghiêng**, đặt ở 17–25% chiều cao → **đường viền ranh giới vàng neon phát sáng** được vẽ dần.
3. **Pin logo dự án** → zoom vào lô đất → **lô đất phát sáng cyan**.
4. **Callout** (hộp vàng + đường dẫn) cho tiện ích → **con số lớn** ("8.3HA", "192 CĂN THẤP TẦNG": số cyan, chữ vàng).
5. **Thẻ ảnh sản phẩm** bung ra theo leader line → hồ nước tô **teal**, nhãn tiện ích (Trường học, TTTM, Clubhouse).

- Mỗi phần tử hoạt hình **khớp với cụm từ đang nói**, mỗi nhịp 1,5–2,5 s.
- Máy ảo **zoom/pan chậm liên tục**.

### 4.3 Bảng cảnh [ĐO điểm cắt; QS phân loại]

| # | Thời gian (s) | Thời lượng | Loại | Vào bằng |
|---|---|---|---|---|
| 1 | 0,00–9,80 | 9,80 | MC một mình nói vào máy (Hook, push-in) | — |
| 2 | 9,80–13,50 | 3,70 | 2-shot wide (đi bộ) | Cut |
| 3 | 13,50–16,10 | 2,60 | Close MC | Cut |
| 4 | 16,10–18,43 | 2,33 | 2-shot wide | Cut |
| 5 | 18,43–22,17 | 3,73 | Close MC | Cut |
| 6 | 22,17–23,93 | 1,77 | 2-shot wide | Cut |
| 7 | 23,93–26,17 | 2,24 | Close MC | Cut |
| 8 | 26,17–47,00 | 20,83 | **MAP** (vị trí, quy mô) | **Page Peel 0,27 s** |
| 9 | 47,00–48,90 | 1,90 | 2-shot wide | Cut |
| 10 | 48,90–50,67 | 1,77 | Close MC | Cut |
| 11 | 50,67–51,73 | 1,06 | 2-shot wide | Cut |
| 12 | 51,73–57,53 | 5,80 | **MAP** (sản phẩm) | Cut |
| 13 | 57,53–59,23 | 1,70 | 2-shot wide | Cut |
| 14 | 59,23–62,07 | 2,84 | Close MC | Cut |
| 15 | 62,07–66,57 | 4,50 | 2-shot wide | Cut |
| 16 | 66,57–71,67 | 5,10 | Close MC | Cut |
| 17 | 71,67–74,13 | 2,46 | 2-shot wide | Cut |
| 18 | 74,13–76,87 | 2,74 | Close MC | Cut |
| 19 | 76,87–78,27 | 1,40 | 2-shot wide | Cut |
| 20 | 78,27–81,47 | 3,20 | Close MC | **Flash light-leak 0,43 s** |
| 21 | 81,47–83,03 | 1,56 | 2-shot wide | Cut |
| 22 | 83,03–85,60 | 2,57 | Close MC | Cut |
| 23 | 85,60–89,13 | 3,53 | 2-shot wide | Cut |
| 24 | 89,13–102,53 | 13,40 | **MAP** (hệ sinh thái, hồ, tiện ích) | **Mirror-spin 0,17 s** |
| 25 | 102,53–103,37 | 0,84 | 2-shot wide | Cut |
| 26 | 103,37–109,33 | 5,96 | MC một mình nói vào máy, **bối cảnh 2** | **Blur + Flash 0,37 s** |
| 27 | 109,33–113,70 | 4,37 | MC một mình nói vào máy | Jump cut +7% |
| 28 | 113,70–119,50 | 5,80 | MC một mình nói vào máy (CTA) | Jump cut −8% |

**Quy tắc chọn B-Roll [SL từ bảng trên]:**
- Chuyển sang MAP **khi lời thoại chứa thông tin định lượng hoặc địa lý**: vị trí, diện tích, số căn, loại sản phẩm, tiện ích.
- Quay lại A-Roll **khi có câu hỏi hoặc cảm xúc** ("192 căn… cũng không phải nhiều đúng không?").

---

## 5. CHUYỂN CẢNH & VFX [ĐO + QS]

| Kiểu | Số lần | Thời lượng | Vị trí dùng |
|---|---|---|---|
| **Hard cut** | 23 | 0 | Chuyển câu nhỏ, đổi góc 2-shot ↔ close, MAP → A-Roll |
| **Page Peel** (góc trang cuộn trắng, từ dưới-phải lên trên-trái) | 1 | **0,27 s** (8 khung) | A-Roll → MAP lần đầu (**chuyển ý lớn**) |
| **Flash light-leak** (lóa trắng, luma 253, rồi vệt đỏ-cam, cắt ngay đỉnh lóa) | 1 | **0,43 s** (13 khung) | Giữa hội thoại, chuyển sang chủ đề "hệ sinh thái" |
| **Mirror spin zoom** (punch-in + phản chiếu + xoay 180°) | 1 | **0,17 s** (5 khung) | A-Roll → MAP lần 3 |
| **Directional blur + white flash** | 1 | **0,37 s** (11 khung) | **Đổi bối cảnh** sang phần Close/CTA |

- **Mật độ:** 4 hiệu ứng / 119,5 s, khoảng **1 hiệu ứng mỗi 30 s**. Chỉ dùng ở **ranh giới giữa các phần lớn**.
- **Không dùng** cross-dissolve.

---

## 6. ÂM THANH

**Độ to (bản tải về, AAC 32 kbps) [ĐO]:**

| Chỉ số | Giá trị |
|---|---|
| Integrated | **−27,4 LUFS** |
| True Peak | **−7,9 dBTP** |
| LRA | **8,6 LU** (−32,6 → −24,0) |
| RMS vùng có lời | −27,0 dBFS |
| RMS vùng không lời | −31,2 dBFS |

- **[SL]** −27,4 LUFS **thấp hơn nhiều** so với chuẩn nền tảng (−14 LUFS). Có thể bản gốc đã bị chuẩn hóa hoặc giảm khi tải về. **Không nên sao chép mức này.**

**Nhạc nền (BGM):**
- **Có nhạc nền [ĐO]:** trong các khoảng nghỉ, năng lượng tập trung ở **dải bass 60–85 Hz** (bass < 150 Hz: 39,1 dB, cao hơn dải 150 Hz–2 kHz: 30,6 dB). Độ phẳng phổ 0,185, tức có tính nhạc (tonal), không phải tạp âm.
- **Nhịp ước tính ≈ 78 BPM** [ĐO]: tự tương quan onset cho kết quả trùng nhau ở cả dải bass và dải cao (có thể là 156 BPM nếu tính nhịp kép).
- **Mức BGM:** đoạn đuôi chỉ có nhạc (117,9–119,5 s) đo được **−34,4 LUFS** (RMS −35 dBFS). Trong khoảng nghỉ: −31 đến −34 dBFS.
- **Chênh lệch giọng/nhạc ≈ 8–10 LU** [ĐO gián tiếp].
- [GH] Không tách được BGM khỏi giọng nên không đo được mức ducking chính xác theo dB.
- **Tính chất [SL]:** nhịp chậm, nặng bass, nền mỏng, nằm dưới giọng; hướng chill/ambient corporate. **Cần Anh nghe xác nhận.**

**SFX [ĐO: đỉnh năng lượng >4 kHz so với trung vị cục bộ]:**

| Thời điểm | Mức tăng | Gắn với | Độ tin cậy |
|---|---|---|---|
| 77,96–78,11 | +21 đến +24 dB | Flash light-leak → **whoosh/impact** | Cao (nằm trong khoảng nghỉ) |
| 26,26–26,56 | +12 đến +19 dB | Page Peel → **swish/paper** | Trung bình (có giọng chồng lên) |
| 103,31–103,36 | +12 dB | Blur-flash → **whoosh** | Trung bình |
| 35,46 | +12,9 dB | Callout hiện ra trên bản đồ → **pop/click** | Trung bình |
| 52,31 | +12,3 dB | Thẻ sản phẩm bung ra → **pop** | Trung bình |
| 118,66 | +23,6 dB | Kết video → **sting/click** | Trung bình |
| 89,16–89,26 | +6 đến +10 dB | Mirror spin | Thấp |

- **Mật độ SFX:** khoảng **6 lần / 119,5 s**, gắn với **chuyển cảnh và phần tử đồ họa bản đồ**.
- **Không thấy SFX đều đặn mỗi khi chữ hiện trên A-Roll** [ĐO]: không có đỉnh nhất quán tại 15 thời điểm chữ xuất hiện.
- [GH] Âm 32 kbps và giọng chồng lên làm giảm độ chính xác. **Cần Anh nghe xác nhận.**

---

## 7. MÀU SẮC & ÁNH SÁNG [ĐO]

| Chỉ số | A-Roll (bối cảnh 1: sân vườn) | Bối cảnh 2 (rừng tre) | MAP |
|---|---|---|---|
| Luma trung bình | 105–129 | 117–122 | 25–53 |
| Độ tương phản (std luma) | 50–58 | 51 | 30–43 |
| Saturation trung bình (HSV) | 93–110 (≈38–43%) | **73–75 (≈29%)** | 97–108 |
| RGB trung bình | **128 / 116 / 95** | | 32 / 37 / 28 |
| P2 / P98 luma | **32 / 211** | | 5 / 146 |
| Cháy sáng / bệt đen | 0,43% / 0,13% | | 0,13% / 24,7% |

- **Tông:** cân bằng trắng **ấm** (R − B = +33): da và áo be ấm, gạch đỏ ướt, đèn bokeh vàng. Màu tự nhiên, không đẩy bão hòa.
- **Tương phản:** mềm. **Vùng đen được nâng nhẹ** (P2 = 32) và **vùng sáng được nén mềm** (P98 = 211, gần như không cháy). Kiểu màu filmic sang trọng.
- **Vignette:** không phát hiện vignette nhân tạo (tỷ lệ góc/tâm ở 2-shot ≈ 1,00).
- **Scrim dưới chữ:** không có gradient phủ tối. Chữ nổi được nhờ **bóng đổ, màu bão hòa cao** và **đặt trên vùng nền ít chi tiết** (tán cây mờ bokeh, áo be trơn).
- **Độ sâu trường ảnh [QS]:** nền **xóa phông** rõ ở close và Hook (ống tele/khẩu lớn).
