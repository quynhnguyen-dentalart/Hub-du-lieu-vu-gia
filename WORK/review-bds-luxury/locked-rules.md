# LOCKED RULES — Concept "Review BĐS Luxury" (bản khởi tạo v0)

- **Nguồn:** `dna.md` (đo từ `hongdang.mp4`). **Trạng thái:** Chờ duyệt Giai đoạn 1.
- **Đơn vị chuẩn:** khung xuất **1080×1920, 30 fps**. Tỷ lệ % tính theo chiều cao khung (**H**) hoặc chiều rộng khung (**W**).
- **Mức ràng buộc:**
  - **[BẮT BUỘC]**: không được vi phạm.
  - **[MỤC TIÊU]**: được lệch trong dung sai ghi kèm.
  - **[CẢI TIẾN]**: cố ý khác video mẫu, có lý do kỹ thuật.

---

## A. Định dạng & cấu trúc

- **R1 [BẮT BUỘC]** Xuất 1080×1920 (9:16), **30 fps CFR**, H.264 High, bitrate ≥ 12 Mbps, AAC 48 kHz ≥ 192 kbps.
- **R2 [MỤC TIÊU]** Thời lượng 60–120 s, chia 3 phần theo tỷ lệ dưới đây (dung sai ±3 điểm %).

  | Phần | Tỷ lệ | Mốc tham chiếu ở bản 119,5 s |
  |---|---|---|
  | HOOK | 8% | ≤ 10 s |
  | BODY | 78% | |
  | CLOSE + CTA | 14% | 12–17 s |

- **R3 [BẮT BUỘC]** Hook vào thẳng **lời nói ở 0–100 ms** và **chữ đầu tiên ở ≤ 200 ms**. Không intro, không logo mở đầu. Câu đầu phải chứa **con số giá hoặc so sánh giá**.
- **R4 [BẮT BUỘC]** Hook do MC một mình nói vào máy, có **3–4 cụm chữ liên tiếp**, mỗi cụm 1,5–2,7 s.
- **R5 [BẮT BUỘC]** Phần Close **đổi bối cảnh** so với Body. Câu CTA là lời mời comment hoặc tương tác, nằm trong **5 s cuối có lời**. Sau từ cuối giữ **1,5–2,0 s đuôi nhạc**.

## B. Nhịp cắt & lời nói

- **R6 [MỤC TIÊU]** Độ dài cảnh A-Roll: trung bình **3,2 s ±0,6**, tối thiểu **0,8 s**, tối đa **6 s**. Riêng Hook được dài tới 10 s nếu có push-in và chữ thay đổi liên tục.
- **R7 [BẮT BUỘC]** **Mọi khoảng lặng dài hơn 400 ms phải cắt xuống còn 150–350 ms.** Nhịp nói sau dựng đạt **≥ 4,5 âm tiết/giây**.
- **R8 [BẮT BUỘC]** **Điểm cắt nằm trong khoảng nghỉ.** Đệm **≥ 60 ms** trước âm đầu và **≥ 80 ms** sau âm cuối mỗi câu. Không cắt giữa âm tiết, không cụt phụ âm cuối. Kiểm tra bằng word timestamps cộng sóng âm.
- **R9 [MỤC TIÊU]** Trong hội thoại, **xen kẽ 2-shot wide ↔ close MC**. Không để 2 cảnh cùng cỡ đứng liền nhau, trừ jump cut có chủ đích (xem R20).

## C. Hệ thống chữ

- **R10 [BẮT BUỘC]** **Không dùng phụ đề chạy liên tục.** Chữ chỉ cho **từ khóa, con số, tên dự án, USP**. Mỗi cụm tối đa **4 từ ở tầng chính**.
- **R11 [MỤC TIÊU]** Mật độ chữ: **1 cụm mỗi 4,5–6 s A-Roll**. Chữ phủ **35–55% thời lượng A-Roll**. Mỗi cụm hiển thị **1,5–3,8 s**.
- **R12 [BẮT BUỘC] Cấu trúc tầng:**
  - Tầng chính: sans **Black/Heavy Italic**, IN HOA.
  - Tầng phụ: sans **Light/Regular**, cao bằng **35–50% tầng chính**, đặt sát trên hoặc dưới (khoảng cách ≤ 10% chiều cao chữ).
  - Cho phép kiểu 1 tầng, 2 tầng, 3 tầng và **trộn độ đậm** cho cụm giá ("Liền kề **5** tỷ").
- **R13 [BẮT BUỘC] Cỡ chữ** (trên 1920, có dấu):

  | Thành phần | Tỷ lệ theo H | Pixel |
  |---|---|---|
  | Tầng chính 1 dòng | **5,5–7,8%** | 105–150 px |
  | Tầng chính 2 dòng | 12–13% | |
  | Tầng phụ | 2,5–3,5% | 48–67 px |

  Chiều rộng cụm chính **55–75% W**.
- **R14 [BẮT BUỘC] Màu chữ:**
  - **Cyan chủ đạo:** chuyển màu dọc `#10EBFF` (trên) → `#02E0FE` → `#00ACF6` (dưới).
  - **Vàng gold:** `#FFFF57` → `#F6FC12` → `#DAA900`, **chỉ dùng cho giá tiền, tên dự án và con số quy mô**.
  - Tầng phụ dùng trắng `#FFFFFF`.
  - Tỷ lệ số cụm **cyan:vàng ≈ 4:1**.
- **R15 [BẮT BUỘC] Hiệu ứng viền:**
  - **Bóng đổ** màu `#000000`, độ mờ 50–60%, lệch (+4, +6) px, blur 6–10 px (trên khung 1080).
  - **Không viền, không glow, không hộp hay pill nền** trên A-Roll.
- **R16 [BẮT BUỘC] Vị trí:**
  - Căn giữa ngang (tâm X 50% ±2%).
  - Lề trái/phải ≥ **11% W** (≥ 120 px).
  - Chỉ dùng 2 dải Y: **TRÊN 11–31% H** hoặc **NGỰC 53–69% H**.
  - **Cấm đặt chữ ở 30–50% H** khi khung có mặt người, và **cấm dưới 70% H** (vùng giao diện TikTok/Reels/Shorts).
  - Hộp chữ **không được giao với hộp khuôn mặt** (kiểm tra tự động bằng nhận diện mặt).
- **R17 [BẮT BUỘC] Chọn dải theo cỡ cảnh:** close MC (mặt ≥ 12% H) thì dùng dải NGỰC hoặc dải TRÊN miễn là không chạm đỉnh đầu. 2-shot wide thì ưu tiên dải TRÊN.
- **R18 [BẮT BUỘC] Hiệu ứng vào:**
  - Kiểu mặc định: **quét sáng màu** (xanh đậm → cyan) trong 200–330 ms, kèm trượt lên hoặc ngang 2–4% và ease-out.
  - Kiểu phụ: **bật ngay** 1–2 khung, hoặc **hiện theo từng từ** (mờ + blur ~100 ms mỗi từ, khớp mốc từng từ).
  - **Hiệu ứng ra: tắt cứng trùng điểm cắt** (±1 khung) hoặc thay bằng cụm kế tiếp.
- **R19 [BẮT BUỘC] Đồng bộ:** chữ xuất hiện trong khoảng **−30 ms đến +100 ms** so với mốc bắt đầu của từ khóa (mục tiêu +30 ms). Không bao giờ hiện chữ **trước** khi người xem nghe được từ quá 1 khung.

## D. A-Roll & chuyển động máy

- **R20 [BẮT BUỘC] Khung người nói:**
  - **MC một mình nói vào máy:** trung cảnh, cao mặt **13–17% H**, tâm mặt Y **36–38% H**, tâm X 46–54%.
  - **Close trong hội thoại:** cao mặt 13–17% H, tâm X **59–72%** (chừa khoảng trống phía hướng nhìn).
  - **2-shot wide:** toàn thân, cao mặt 5–6% H.
- **R21 [MỤC TIÊU] Phân bổ A-Roll:** MC một mình nói vào máy ≈ 1/3, close hội thoại ≈ 1/3, 2-shot ≈ 1/3 (mỗi loại ±8 điểm %).
- **R22 [BẮT BUỘC] Chuyển động máy:**
  - Hội thoại: máy tĩnh.
  - **Nhấn ý bằng cắt 2-shot → close** (crop/punch +30% trở lên).
  - **Push-in chậm** ở Hook và Close: **+5–9%/s** (tính theo cỡ mặt), ease-in-out, không rung.
  - Close: **jump cut punch ±7–8%** giữa các câu.

## E. B-Roll & bố cục

- **R23 [MỤC TIÊU]** B-Roll chiếm **30–38%** thời lượng. **Video mẫu dùng 100% motion graphic bản đồ, tràn khung.** Nếu source có cảnh quay thực địa, đưa vào cùng nhóm B-Roll và vẫn để tràn khung.
- **R24 [BẮT BUỘC]** Không dùng chia khung 50/50, ⅓ hay PiP. Ảnh sản phẩm chỉ hiện dưới dạng **thẻ nhỏ bo góc, viền trắng, có leader line** trên nền B-Roll.
- **R25 [BẮT BUỘC]** Chỉ chèn B-Roll khi lời thoại nói **thông tin định lượng hoặc địa lý** (vị trí, diện tích, số căn, loại sản phẩm, tiện ích). Quay lại A-Roll khi có **câu hỏi hoặc cảm xúc**.
- **R26 [BẮT BUỘC]** Trong một đoạn B-Roll, **cứ 1,5–2,5 s phải có một nhịp hoạt hình mới** khớp cụm từ đang nói. Máy ảo zoom/pan chậm liên tục.
- **R27 [MỤC TIÊU] Ngữ pháp đồ họa bản đồ:**
  - Nền vệ tinh tối (luma 25–55).
  - Ranh giới **vàng neon có glow**, lô dự án **cyan có glow**, hồ nước teal.
  - Callout là hộp vàng kèm leader line. Số lớn màu cyan, chữ vàng.

## F. Chuyển cảnh & VFX

- **R28 [BẮT BUỘC]** **Hard cut chiếm ≥ 80%** số điểm chuyển. Hiệu ứng chuyển cảnh **chỉ dùng ở ranh giới phần lớn**, mật độ **1 lần mỗi 25–35 s**, tối đa 4–5 lần cho video ~2 phút.
- **R29 [BẮT BUỘC] Bộ chuyển cảnh được phép:**

  | Kiểu | Thời lượng | Dùng khi |
  |---|---|---|
  | Page Peel | 0,27 s | Vào đoạn B-Roll lớn đầu tiên |
  | Flash light-leak trắng → đỏ-cam | 0,43 s | Đổi chủ đề trong hội thoại |
  | Mirror-spin zoom | 0,17 s | Vào B-Roll |
  | Directional blur + white flash | 0,37 s | Đổi bối cảnh sang phần Close |

  **Cấm** cross-dissolve.
- **R30 [BẮT BUỘC]** Từ B-Roll quay về A-Roll dùng **hard cut**.

## G. Âm thanh

- **R31 [CẢI TIẾN – BẮT BUỘC] Độ to:** master **−14 LUFS ±1** integrated, **True Peak ≤ −1,0 dBTP**, LRA ≤ 9 LU. Video mẫu chỉ có −27,4 LUFS (bản tải về đã bị hạ mức); không sao chép mức này.
- **R32 [BẮT BUỘC] Nhạc nền:**
  - Nhịp chậm **70–85 BPM** (tham chiếu ≈78), nặng bass, nền mỏng, không có lời.
  - **Thấp hơn giọng 8–12 LU** khi đang nói (ducking).
  - Khi không có giọng (đuôi video, đoạn bản đồ không thoại): BGM được lên ở **mức −6 đến −8 LU so với giọng**.
- **R33 [MỤC TIÊU] SFX:**
  - Khoảng **5–8 SFX cho video ~2 phút**.
  - Gắn với: **mỗi chuyển cảnh có hiệu ứng** (whoosh/swish/impact) và **phần tử đồ họa bản đồ bật ra** (pop/click).
  - Thêm **1 sting kết** trong 1 s cuối.
  - **Không gắn SFX cho mọi lần chữ hiện trên A-Roll.**
  - SFX đỉnh thấp hơn giọng ≥ 3 dB.
- **R34 [BẮT BUỘC]** Giọng sạch: lọc ồn nền, giữ đều mức giọng (LRA giọng ≤ 6 LU), không clip.

## H. Màu & ánh sáng

- **R35 [BẮT BUỘC] Grade A-Roll:**
  - Cân bằng trắng **ấm**: (R − B) trung bình **+25 đến +40** trên thang 0–255.
  - Saturation HSV trung bình **35–45%**, không đẩy bão hòa da.
  - **Đen nâng nhẹ** (P2 luma 25–40), **sáng nén mềm** (P98 200–220, cháy sáng < 1%).
  - Std luma 48–58.
- **R36 [MỤC TIÊU]** Phần Close ở bối cảnh khác được phép giảm saturation còn **28–32%**.
- **R37 [BẮT BUỘC]** **Không dùng vignette nhân tạo, không dùng gradient scrim dưới chữ.** Độ đọc của chữ dựa vào bóng đổ (R15) và vị trí đặt chữ (R16).
- **R38 [MỤC TIÊU]** Ưu tiên cảnh A-Roll có **nền xóa phông**. Loại cảnh có nền rối ngay sau vùng đặt chữ.

## I. Thương hiệu & pháp lý

- **R39 [BẮT BUỘC]**
  - **Không sao chép** watermark, tên kênh, logo hay câu "hợp tác" của video mẫu.
  - Watermark dùng của **chủ sở hữu source**, đặt ở vị trí tương đương: góc dưới-trái, X 8–22%, Y 77–81%, trắng mờ 50%.
  - Chỉ đưa thông tin dự án (giá, diện tích, số căn) **lấy từ kịch bản hoặc source đã được duyệt**. Không lấy số liệu của dự án trong video mẫu.

---

## Bảng kiểm Self-QA (dùng ở Giai đoạn 2)

| Mã | Phép kiểm | Công cụ | Ngưỡng đạt |
|---|---|---|---|
| R1 | ffprobe | ffprobe | 1080×1920, 30/1 |
| R7, R8 | Khoảng lặng, cụt âm | silencedetect + word timestamps | Không có khoảng > 400 ms, đệm ≥ 60/80 ms |
| R13, R16, R17 | Hộp chữ vs hộp mặt | OpenCV | 0 giao nhau, chữ trong dải Y quy định, lề ≥ 11% |
| R19 | Lệch giữa chữ và từ khóa | Log dựng vs word timestamps | −30 → +100 ms |
| R28 | Tỷ lệ hard cut | Danh sách cảnh | ≥ 80% |
| R31 | Độ to | ebur128 | −14 ±1 LUFS, TP ≤ −1 dBTP |
| R32 | Giọng vs nhạc | Đo trên từng stem | 8–12 LU |
| R35 | Màu | Thống kê RGB/HSV | Trong ngưỡng |

---

## J. Quy tắc bổ sung từ thực chiến (dự án Le Parc Place, v1 → v2)

Định dạng: **[Lỗi cũ cần tránh] → [Quy chuẩn mới khóa cứng]**. Nguồn: các lỗi tự phát hiện khi dựng và QA v1 (chưa có góp ý trực tiếp của Sếp).

- **R40 [BẮT BUỘC] Dấu tiếng Việt chồng tầng.**
  - *Lỗi cũ:* chữ tô chuyển màu (`background-clip:text`) làm mất dấu thanh nằm trên mũ: "ĐỒNG" hiện thành "ĐÔNG", "CHỖ ĐỂ" thành "CHÔ ĐÊ". Dấu nặng dưới chữ cũng mất ("TẾ" hiện thành "TÊ").
  - *Quy chuẩn mới:* mọi khối chữ tô chuyển màu phải có **đệm trên ≥ 0,34 em** và **đệm dưới ≥ 0,14 em** (bù lại bằng margin âm). Trước khi render, **bắt buộc soi phóng to** ít nhất 1 cụm có "Ồ/Ỗ/Ể/Ặ/Ệ".
- **R41 [BẮT BUỘC] Không để cảnh A-Roll ngắn hơn 0,8 s khi cắt bỏ khoảng lặng đầu câu.**
  - *Lỗi cũ:* cắt bỏ khoảng lặng 475 ms sau từ "Đây," tạo ra mẩu A-Roll chỉ 0,6 s (vi phạm R6).
  - *Quy chuẩn mới:* nếu mẩu A-Roll trước điểm cắt < 0,8 s thì dùng **J-cut**: cho tiếng nói đè lên cuối cảnh trước, hình chuyển sang người nói ngay tại khoảng lặng đã rút.
- **R42 [BẮT BUỘC] Hook phải có đủ 3–4 cụm chữ.**
  - *Lỗi cũ:* gộp cụm chữ đầu cho dễ đọc, khiến Hook chỉ còn 2 cụm (vi phạm R4).
  - *Quy chuẩn mới:* Hook ≤ 5 s thì chia **3 cụm, mỗi cụm 1,5–1,6 s**. Từ khóa nói đầu tiên làm tầng chính của cụm 1, phần lời tiếp theo xuống tầng phụ. Không được dồn tầng chính xuất hiện sớm hơn lời nói (R19).
- **R43 [BẮT BUỘC] Chữ không được đè lên đỉnh đầu khi MC tiến lại gần máy.**
  - *Lỗi cũ:* cụm 2–3 dòng ở dải TRÊN chạm tóc hoặc đỉnh đầu (giây 14,6 và 30,0 của v1).
  - *Quy chuẩn mới:* với cảnh A-Roll, nếu cụm chữ cao **> 12% H** (từ 2 dòng chính trở lên) hoặc MC di chuyển trong cảnh, đặt ở **dải NGỰC (bắt đầu từ 52,6% H)**. Đáy cụm chữ ở dải TRÊN phải cách đỉnh tóc ≥ 2% H.
- **R44 [BẮT BUỘC] Cỡ mặt đo trên bản xuất, không đo trên source.**
  - *Lỗi cũ:* hệ số hiệu chỉnh ước lượng sai khiến mặt lúc 11% (quá nhỏ), lúc 19% (quá to).
  - *Quy chuẩn mới:* zoom theo **cỡ mặt thực đo từng khung** (Haar, làm mượt 1,2 s). Sau render, đo lại trên `base.mp4` ở ≥ 15 mốc. Chỉ chấp nhận khi P10–P90 nằm trong **13–17% H**.
- **R45 [BẮT BUỘC] Self-QA phải lọc nhận diện mặt sai.**
  - *Lỗi cũ:* bộ nhận diện bắt nhầm cụm chữ trên áo thành "mặt", báo chồng lấn giả.
  - *Quy chuẩn mới:* chỉ tính mặt có tâm nằm ở **nửa trên khung (< 50% H)**. Mọi cảnh báo chồng lấn phải được **xác nhận bằng ảnh khung** trước khi sửa.
- **R46 [BẮT BUỘC] Không để khung motion graphic trống chữ quá 1,5 s.**
  - *Lỗi cũ:* đầu cảnh bản đồ 7 và 8 có khoảng 1,6 s nền tối không có chữ.
  - *Quy chuẩn mới:* mọi đoạn nền motion graphic phải có **nhãn đầu tiên trong vòng ≤ 0,3 s** kể từ lúc lời nói bắt đầu, lấy đúng cụm lời đang nói.
- **R47 [BẮT BUỘC] Thẻ hoặc khối đồ họa không được chồng lên nhau.**
  - *Lỗi cũ:* dòng "HỌC TẬP · SỨC KHỎE · MUA SẮM" đè lên thẻ thứ 3; tên "NGUYỄN NAM" bị số điện thoại đè.
  - *Quy chuẩn mới:* các khối đặt tuyệt đối phải **cách nhau ≥ 24 px** theo trục Y. Trước khi render, kiểm tra bằng ảnh tại thời điểm **tất cả phần tử của cụm đã hiện đủ**.
- **R48 [BẮT BUỘC] Self-QA tự động cho mọi quy tắc BẮT BUỘC có thể đo.**
  - *Lỗi cũ:* QA v1 không kiểm R4 và R6, nên lọt lỗi.
  - *Quy chuẩn mới:* `qa.py` phải xuất kết quả **đạt/không đạt** cho R1, R3, R4, R6, R7, R16, R19, R20, R28, R31, R32, R35. Thiếu một mục thì không được bàn giao.
- **R49 [BẮT BUỘC] Lời nói thu bằng mic mono khi đo độ to.**
  - *Lỗi cũ:* đo giọng mono rồi so với nhạc stereo, lệch 3 LU, khiến nhạc nền thấp hơn giọng 13 LU.
  - *Quy chuẩn mới:* so mức giọng/nhạc **trên cùng định dạng kênh** (cùng stereo). Mục tiêu chênh **10 ± 2 LU**.

- **R50 [BẮT BUỘC] Mọi cụm chữ phải hiển thị thật trên bản xuất.**
  - *Lỗi cũ:* cụm "TIN ĐƯỢC KHÔNG?" (Hook, giây 3,16–4,77) bị co về 0 px và không hiện ở v1. Kiểu chữ "pop" thiếu khung giữ kích thước, và QA khi đó không phát hiện.
  - *Quy chuẩn mới:* sau khi render lớp chữ, chạy `qa_overlay.py`. Tại thời điểm cụm đã hiện đủ, **mỗi cụm phải có ≥ 300 px² vùng chữ (tính trên khung 270×480) cho mỗi phần tử**. Có cụm nào không đạt thì không được ghép video.

**Tổng số Locked Rules hiện hành: 50 (R1–R50).**
