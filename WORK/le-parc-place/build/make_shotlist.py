from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d = Document()
s = d.sections[0]; s.page_width, s.page_height = Mm(210), Mm(297)
s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = Mm(20), Mm(20), Mm(30), Mm(15)
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(13)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.space_after = Pt(4); st.paragraph_format.line_spacing = 1.15
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
def h(text, size=13, align=None, color=NAVY, before=10):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = color
    p.paragraph_format.space_before = Pt(before)
    if align: p.alignment = align
    return p
def para(text, bold_prefix=None, size=13):
    p = d.add_paragraph()
    if bold_prefix: r = p.add_run(bold_prefix); r.bold = True; r.font.size = Pt(size)
    r = p.add_run(text); r.font.size = Pt(size); return p
def bullet(text, bold_prefix=None):
    p = d.add_paragraph(style="List Bullet")
    if bold_prefix: r = p.add_run(bold_prefix); r.bold = True
    p.add_run(text); return p
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), hexcolor); tcPr.append(sh)
def table(headers, rows, widths):
    t = d.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, x in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(x); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor(255,255,255); shade(c, "1F3A5F")
    for row in rows:
        cells = t.add_row().cells
        for i, x in enumerate(row):
            cells[i].text = ""; p = cells[i].paragraphs[0]
            r = p.add_run(x); r.font.size = Pt(10.5)
            if i == 0: r.bold = True
    t.autofit = False
    tblPr = t._tbl.tblPr; lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(int(widths[i] * 56.7)))
    for i, w in enumerate(widths): t.columns[i].width = Mm(w)
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); trPr.append(cs)
        for i, w in enumerate(widths): row.cells[i].width = Mm(w)
    d.add_paragraph()
    return t

h("SHOT LIST QUAY BỔ SUNG", 16, WD_ALIGN_PARAGRAPH.CENTER, before=0)
h("VIDEO LE PARC PLACE — SLOT ĐỖ XE ĐỊNH DANH (bản dựng v2)", 13, WD_ALIGN_PARAGRAPH.CENTER, before=0)
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Concept: Review BĐS Luxury · Trạng thái: Chờ duyệt · Ngày soạn: 04/12/2026"); r.italic = True; r.font.size = Pt(11)

h("1. MỤC TIÊU")
para("Bổ sung nguyên liệu quay để bản v2 đạt độ tương đồng ≥ 90% với DNA video mẫu. Bản v1 bị giới hạn bởi source:")
bullet(" 16,7% (DNA: 66%) do 6/9 cảnh là voice.", "Tỷ lệ MC nói trực tiếp (A-Roll):")
bullet(" chưa có (DNA: 1/3 thời lượng A-Roll).", "Hội thoại 2 người (2-shot):")
bullet(" chưa có sa bàn, hợp đồng, bãi đỗ xe, mặt bằng dự án.", "B-Roll minh chứng:")
para("Sau khi quay đủ danh sách dưới đây, tỷ lệ A-Roll dự kiến đạt khoảng 60–67%.", "Kết quả kỳ vọng: ")

h("2. THÔNG SỐ QUAY CHUNG (áp dụng mọi cảnh)")
table(["Hạng mục", "Yêu cầu"], [
 ["Định dạng", "Quay dọc 9:16, độ phân giải cao nhất của máy (DJI hiện dùng: 1728×3072 là đạt), 30 hoặc 60 fps, giữ nguyên một tốc độ khung cho cả buổi."],
 ["Khung hình MC", "Trung cảnh, từ đầu xuống đùi; mắt MC ở khoảng 1/3 trên khung. Không cắt sát đầu: chừa khoảng trống phía trên đầu bằng khoảng 1 chiều cao mặt (để đặt chữ)."],
 ["Máy", "Chân máy cố định (tripod), không lia hay zoom khi MC đang nói. Push-in và punch-in sẽ làm ở hậu kỳ."],
 ["Ánh sáng, màu", "Khóa phơi sáng và cân bằng trắng (khoảng 5.600K ngoài trời, 4.000–4.500K trong nhà). Ưu tiên nền xóa phông, nền ít chi tiết sau đầu MC."],
 ["Âm thanh", "Mic cài áo cho từng người nói; thu thêm 10 giây tiếng nền (room tone) ở mỗi bối cảnh."],
 ["Mỗi câu thoại", "Bấm máy trước 2 giây, dừng sau 2 giây; tối thiểu 2 take đạt; nói đúng nguyên văn kịch bản (đã chốt)."],
 ["Trang phục", "Giữ nguyên trang phục như các cảnh đã quay (áo sơ mi xanh nhạt, quần tối) để nối cảnh liền mạch."],
], [40, 125])

h("3. A-ROLL: MC NÓI TRỰC TIẾP (thay cho các file voice)")
para("Bối cảnh: BODY quay trong căn hộ mẫu (bối cảnh 1). CLOSE/CTA quay ngoài công viên (bối cảnh 2), đúng cấu trúc DNA đổi bối cảnh ở phần kết.", size=12)
rows = [
 ["C2", "“Đi mua chung cư, anh chị thường hỏi tầng đẹp không, view thoáng không, tiện ích có gì.” / “Nhưng với gia đình có ô tô, còn một điều cần hỏi ngay từ đầu: Mua nhà rồi, xe của mình sẽ đỗ ở đâu?”", "Căn hộ mẫu, phòng khách", "Quay 2 đoạn tách theo dấu “/”"],
 ["C3", "“Tại Le Parc Place, ParkCity, điểm em muốn anh chị chú ý chính là slot đỗ ô tô định danh, cùng hợp đồng mua bán chỗ để xe riêng.”", "Công viên (như cũ)", "QUAY LẠI: các take cũ nói “slot đỗ xe”, “gửi xe” chưa khớp kịch bản"],
 ["C4", "“Định danh nghĩa là chỗ đỗ được xác định cụ thể. Ngay trên mẫu hợp đồng, anh chị có thể thấy phần ghi căn hộ, tầng để xe và số lốt.”", "Căn hộ mẫu, bàn ăn", "Cầm hợp đồng mẫu; chỉ tay vào từng mục khi nói"],
 ["C5", "“Đây, anh chị nhìn rõ tên văn bản: Hợp đồng mua bán chỗ để xe.”", "Căn hộ mẫu", "QUAY LẠI: cầm hợp đồng ngang ngực, bìa hướng về máy; thêm 1 cảnh cận tiêu đề hợp đồng"],
 ["C6", "“Với căn hộ hình thành trong tương lai, sự rõ ràng này rất đáng giá.” / “Ngay khi chọn mua, anh chị có thể đối chiếu vị trí chỗ đỗ, thời hạn, chi phí và các điều kiện sử dụng trong hợp đồng.” / “Gia đình có một hay nhiều ô tô cũng cần tính phương án phù hợp ngay từ lúc chọn căn.”", "Căn hộ mẫu", "Quay 3 đoạn"],
 ["C7", "“Bên cạnh phương án đỗ xe, Le Parc Place còn nằm trong khu đô thị ParkCity Hanoi rộng 77,4 hecta, trên đường Lê Trọng Tấn, phường Dương Nội, Hà Nội.” / “Dự án có các lựa chọn căn hộ từ hai đến bốn phòng ngủ và biệt thự trên không, cùng lợi thế tầm nhìn hướng công viên, hồ trung tâm.” / “Ngay trong khu đô thị là Trường Quốc tế ParkCity Hanoi, ParkCity Club và trung tâm thương mại The Linc, thuận tiện cho việc học của con, rèn luyện sức khỏe và mua sắm của gia đình.”", "Ban công hoặc cửa kính nhìn ra công viên", "Quay 3 đoạn; đoạn 2 đứng cạnh cửa kính có view"],
 ["C8", "“Trở lại với câu chuyện đỗ xe, dự án bố trí bốn tầng đỗ xe nổi, từ tầng một đến tầng bốn, tận dụng ánh sáng và thông gió tự nhiên.” / “Khi chọn căn, em sẽ cùng anh chị xem cả vị trí đỗ xe và lối di chuyển tới thang máy. Vì sự thuận tiện ấy là điều gia đình mình sử dụng mỗi ngày.”", "Bãi đỗ xe nổi (nếu được phép); dự phòng: sảnh thang máy", "Quay 2 đoạn"],
 ["C9", "“Anh chị quan tâm căn hộ tại Le Parc Place, để lại số điện thoại em gửi mặt bằng căn hộ và mẫu hợp đồng mua bán chỗ để xe.” / “Em sẽ cùng anh chị làm rõ các điều khoản và chọn phương án phù hợp với nhu cầu gia đình nhé.”", "Công viên (bối cảnh 2)", "Nhìn thẳng máy; giữ yên 2 giây cuối để ghép end card"],
]
table(["Cảnh", "Lời thoại (nguyên văn kịch bản)", "Bối cảnh", "Ghi chú"], rows, [13, 100, 27, 25])

h("4. HỘI THOẠI 2 NGƯỜI (2-SHOT): AN và NAM")
para("DNA video mẫu là hỏi–đáp giữa người dẫn và tư vấn viên, chiếm khoảng 1/3 thời lượng A-Roll. Đề xuất phân vai (cần Anh duyệt, không đổi lời thoại):", size=12)
table(["Cảnh", "Người nói", "Cách quay"], [
 ["C2", "An (người dẫn) nói với Nam", "2-shot toàn thân: An bên trái, Nam bên phải, máy cố định. Đi bộ chậm vào khung giống video mẫu (2–3 bước)."],
 ["C4, C6, C8", "Nam (tư vấn viên) trả lời; An gật đầu, phản ứng", "Cùng góc 2-shot; quay thêm khung trung cảnh Nam. Cận cảnh sẽ crop ở hậu kỳ từ bản 4K."],
 ["Phản ứng", "An nghe, gật đầu, hỏi ngắn (không thoại)", "Mỗi người 3–4 đoạn 5 giây để chèn khi đổi ý"],
], [25, 55, 85])

h("5. B-ROLL MINH CHỨNG (mỗi cú máy 6–10 giây, gimbal chậm, không rung)")
table(["Nhóm", "Cú máy cần có", "Dùng cho"], [
 ["Sa bàn", "Toàn sa bàn; lia chậm theo tay chỉ; cận khối đế tầng 1–4", "C2, C8"],
 ["Hợp đồng mẫu", "Cận bìa “Hợp đồng mua bán chỗ để xe”; cận các mục: căn hộ, tầng để xe, số lốt; tay lật trang", "C4, C5, C6"],
 ["Bãi đỗ xe nổi", "Toàn tầng đỗ; cận số slot sơn trên sàn; lối đi từ chỗ đỗ tới thang máy (đi theo người, gimbal)", "C8"],
 ["Mặt bằng", "Cận bản vẽ mặt bằng tầng đỗ xe (bản in hoặc màn hình)", "C6, C8"],
 ["Khu đô thị", "Công viên, hồ trung tâm; cổng Trường Quốc tế ParkCity Hanoi, ParkCity Club, The Linc (quay từ ngoài, không quay người lạ cận mặt)", "C7"],
 ["Flycam (nếu được phép bay)", "Toàn cảnh ParkCity; vị trí Le Parc Place", "C7"],
], [32, 98, 35])

h("6. TƯ LIỆU CẦN XIN (để dựng B-Roll bản đồ đúng DNA)")
bullet(" mặt bằng tổng thể ParkCity Hanoi, vị trí Le Parc Place, mặt bằng tầng đỗ xe (bản chính thức của chủ đầu tư).", "Chủ đầu tư:")
bullet(" logo dự án (kèm xác nhận được phép sử dụng); logo hoặc watermark kênh.", "Nhận diện:")
bullet(" xác nhận số điện thoại CTA 0986 254 566 và tên hiển thị “NGUYỄN NAM”.", "CTA:")
bullet(" file nhạc bản quyền nếu muốn thay nhạc nền do em tự tạo.", "Nhạc (tùy chọn):")

h("7. LƯU Ý PHÁP LÝ, AN TOÀN")
bullet(" che hoặc làm mờ mọi thông tin cá nhân, mã căn, giá trên hợp đồng khi quay cận.", "Hợp đồng mẫu:")
bullet(" cần giấy phép bay theo quy định hiện hành; không có phép thì bỏ cú máy này.", "Flycam:")
bullet(" xin phép ban quản lý trước khi quay bãi xe, trường học, khu thương mại.", "Quay tại khu đô thị:")
bullet(" số liệu (77,4 ha; 2–4 phòng ngủ; 4 tầng đỗ xe) cần đối chiếu với tài liệu chính thức của chủ đầu tư trước khi đăng.", "Số liệu dự án:")

h("8. ƯỚC TÍNH THỜI LƯỢNG QUAY")
table(["Hạng mục", "Số đoạn", "Ước tính"], [
 ["A-Roll MC nói trực tiếp (C2–C9)", "16 đoạn × 2 take", "60–75 phút"],
 ["Hội thoại 2-shot và phản ứng", "8–10 đoạn", "30–40 phút"],
 ["B-Roll minh chứng", "15–20 cú máy", "45–60 phút"],
 ["Tổng", "", "khoảng 2,5–3 giờ (một buổi)"],
], [80, 45, 40])
d.save("SHOT_LIST_QUAY_BO_SUNG_v2.docx"); print("ok")
