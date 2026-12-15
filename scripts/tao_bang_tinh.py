"""Điền bài A vào workbook gốc bằng thư viện chuẩn; giữ nguyên ô tự kiểm.

Chạy từ bất kỳ thư mục nào: python -X utf8 scripts/tao_bang_tinh.py
Sau đó BẮT BUỘC tính lại và lưu bằng Excel/LibreOffice/Google Sheets.
Script không tự tạo giá trị cache hoặc thay đổi script chấm bài.
"""
from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "ngay-28/3-cost-price.xlsx"
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
ET.register_namespace("", NS)
COMPAT = "http://schemas.openxmlformats.org/markup-compatibility/2006"
EXCEL_NAMESPACES = {
    "mc": COMPAT,
    "x14ac": "http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac",
    "xr": "http://schemas.microsoft.com/office/spreadsheetml/2014/revision",
    "xr2": "http://schemas.microsoft.com/office/spreadsheetml/2015/revision2",
    "xr3": "http://schemas.microsoft.com/office/spreadsheetml/2016/revision3",
}
for prefix, uri in EXCEL_NAMESPACES.items():
    ET.register_namespace(prefix, uri)


def tag(name):
    return f"{{{NS}}}{name}"


def fill_sheet(raw, values):
    root = ET.fromstring(raw)
    data = root.find(tag("sheetData"))
    cells = {cell.get("r"): cell for cell in data.iter(tag("c"))}
    rows = {int(row.get("r")): row for row in data}
    for ref, value in values.items():
        cell = cells.get(ref)
        if cell is None:
            row_index = int("".join(c for c in ref if c.isdigit()))
            if row_index not in rows:
                rows[row_index] = ET.SubElement(data, tag("row"), r=str(row_index))
            cell = ET.SubElement(rows[row_index], tag("c"), r=ref)
            cells[ref] = cell
        if ref[0] in "GHIJKL":
            # Sao chép định dạng sẵn có: phần trăm không hiển thị thành số 0/1.
            source_ref = "A5" if isinstance(value, str) and not value.startswith("=") else "B8"
            if ref.endswith("3") and ref in {"G3", "H3", "J3"}:
                source_ref = "A3"
            elif ref.startswith("J") and isinstance(value, str) and not value.startswith("="):
                source_ref = "D5"
            if values is cost:
                if ref in {"H7", "H10"}:
                    source_ref = "B7"
                elif ref in {"H6", "H11"}:
                    source_ref = "B25"
            elif values is price:
                if source_ref == "B8":
                    source_ref = "B18" if isinstance(value, str) and value.startswith("=") else "B6"
                if ref in {"H8", "H10", "H14", "H16"} or ref in {f"J{i}" for i in range(18, 23)}:
                    source_ref = "B21"
                elif ref in {f"G{i}" for i in range(18, 23)}:
                    source_ref = "B33"
            elif values is channel and ref in {"H13", "H14", "H15", "H16"}:
                source_ref = "B15"
            if ref in {"H10", "H13"} and values is channel:
                # Payback và threshold giữ đủ chữ số khi đọc vùng nháp.
                source_ref = "B17" if ref == "H10" else "B15"
            cell.set("s", cells[source_ref].get("s", "0"))
            if (values is cost and ref == "H15") or (values is price and ref == "H12"):
                cell.set("s", "0")  # General: 7,5 giờ và 0,047 USD không làm tròn về số nguyên.
        for child in list(cell):
            cell.remove(child)
        cell.attrib.pop("t", None)
        if isinstance(value, str) and value.startswith("="):
            ET.SubElement(cell, tag("f")).text = value[1:]
        elif isinstance(value, (int, float)):
            ET.SubElement(cell, tag("v")).text = str(value)
        else:
            cell.set("t", "inlineStr")
            ET.SubElement(ET.SubElement(cell, tag("is")), tag("t")).text = value
    # Excel yêu cầu thứ tự hàng và cột tăng dần.
    def column_index(ref):
        result = 0
        for char in ref:
            if char.isalpha():
                result = result * 26 + ord(char) - ord("A") + 1
        return result
    for row in data:
        row[:] = sorted(row, key=lambda c: column_index(c.get("r")))
    data[:] = sorted(data, key=lambda row: int(row.get("r")))
    root.find(tag("dimension")).set("ref", "A1:L60")
    columns = root.find(tag("cols"))
    if columns is not None:
        for col in list(columns):
            if int(col.get("min")) >= 7:
                columns.remove(col)
        for index, width in ((7, 48), (8, 22), (9, 22), (10, 85), (11, 22), (12, 22)):
            ET.SubElement(columns, tag("col"), min=str(index), max=str(index),
                          width=str(width), customWidth="1")
    # ElementTree không giữ namespace chỉ được nhắc bằng tên trong mc:Ignorable.
    # Phải khôi phục chúng để workbook đã lưu bằng Excel vẫn tái tạo được.
    serialized = ET.tostring(root, encoding="unicode")
    for prefix in root.get(f"{{{COMPAT}}}Ignorable", "").split():
        if f'xmlns:{prefix}=' not in serialized:
            root.set(f"xmlns:{prefix}", EXCEL_NAMESPACES[prefix])
    # Xóa cache cũ, kể cả ô xanh lá, để không đọc nhầm trạng thái trước khi sửa.
    # Công thức tự kiểm được giữ nguyên.
    for cell in data.iter(tag("c")):
        if cell.find(tag("f")) is not None:
            cached = cell.find(tag("v"))
            if cached is not None:
                cell.remove(cached)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


cost = {
    "B5": 26000, "B6": 3000, "B7": 0.7, "B8": "=B6*B7",
    "B10": 8, "B11": 5000, "B12": 4000, "B13": 250,
    "B14": 1, "B15": 1.25, "B16": 0.1, "B17": 5, "B18": 0,
    "B19": "=(B10*B11*B14+B10*B13*B17)/1000000+B18",
    "B20": "=(B12*B15+(B10-1)*B12*B16+B10*(B11-B12)*B14+B10*B13*B17)/1000000+B18",
    "B21": "=1-B20/B19", "B22": "=B20*B5",
    "B24": 0.08, "B25": 1200000, "B26": 0.05, "B27": 3,
    "B28": 0, "B29": 60000, "B30": 6, "B31": "A",
    "B32": "=B6*B22", "B33": "=B32*B24", "B34": "=B25",
    "B35": "=B6*B26*B27/60*B29+B28",
    "B36": "=(B6-B8)*B30/60*B29", "B37": '=IF(B31="B",B36,0)',
    "B38": "=SUM(B32:B35)+B37", "B39": "=B38/B6", "B40": "=B38/B8",
    "B41": "=1-B39/B40",
    "G3": "Đầu vào bổ sung / đối soát", "H3": "Giá trị", "J3": "Nguồn / lý do",
    "G5": "Số tư vấn viên ca tối", "H5": 2, "J5": "Đề A: hai tư vấn viên",
    "G6": "Lương mỗi tư vấn viên / tháng", "H6": 9000000, "J6": "Đề A: 9 triệu mỗi người",
    "G7": "Tỷ trọng ngoài giờ", "H7": 0.45, "J7": "Đề A: 45% tổng hội thoại",
    "G8": "Hội thoại ngoài giờ", "H8": "=B6*H7",
    "G9": "Lịch học thử", "H9": 180, "J9": "Đề A: 180 lịch; chưa chứng minh tăng thêm nhờ AI",
    "G10": "Tỷ lệ học thử thành đăng ký", "H10": 0.3, "J10": "Đề A: 30% đăng ký khóa",
    "G11": "Học phí trung bình", "H11": 6000000, "J11": "Đề A: 6 triệu một khóa",
    "G12": "Đăng ký kỳ vọng (không quy cho AI)", "H12": "=H9*H10",
    "G13": "Ca chuyển người tại trung tâm", "H13": "=B6-B8",
    "G14": "Mẫu QA mỗi tháng", "H14": "=B6*B26",
    "G15": "Giờ QA mỗi tháng", "H15": "=H14*B27/60",
}
cost_sources = {
    5: "Giả định chung của đề: 26.000 đồng mỗi USD; không phải tỷ giá thị trường",
    6: "Đề bài A: 3.000 hội thoại toàn hộp thư một tháng, gồm trong và ngoài giờ",
    7: "Đề bài A: 70% tự hoàn thành; dữ kiện tình huống, chưa có eval thực tế",
    10: "Đề bài A: tám lượt mô hình mỗi hội thoại",
    11: "Đề bài A: 5.000 token đầu vào mỗi lượt",
    12: "Đề bài A: 4.000 token lặp lại mỗi lượt, có thể cache",
    13: "Đề bài A: 250 token đầu ra mỗi lượt",
    14: "Đề bài A: giá tham khảo đầu vào 1 USD / triệu token; không phải báo giá nhà cung cấp",
    15: "Đề bài A: ghi cache 1,25 USD / triệu token, một lần mỗi hội thoại",
    16: "Đề bài A: đọc cache 0,10 USD / triệu token, từ lượt thứ hai",
    17: "Đề bài A: đầu ra 5 USD / triệu token; không gán tên mô hình thật",
    18: "Đề bài A: bằng không vì chỉ tư vấn văn bản, không có OCR hoặc giọng nói",
    24: "Đề bài A: retry bằng 8% chi phí mô hình; cần đo lại trong pilot",
    25: "Đề bài A: 1.200.000 đồng cho máy chủ, kết nối hai kênh và log",
    26: "Đề bài A: QA đọc lại 5% tổng hội thoại, cả ca không hoàn thành",
    27: "Đề bài A: ba phút đọc mỗi hội thoại QA",
    28: "Đề bài A: bằng không vì đã tính công QA theo tỷ lệ, không cộng khoán lần nữa",
    29: "Đề bài A: 60.000 đồng mỗi giờ công nội bộ",
    30: "Đề bài A: sáu phút mỗi ca chuyển, vẫn tính để so biến thể B",
    31: "Chọn A: trung tâm xử lý mọi ca chuyển; outcome chỉ gồm AI tự giải quyết, không bán dịch vụ trọn gói",
}
cost.update({f"D{row}": reason for row, reason in cost_sources.items()})

price = {
    "B5": "Outcome: một hội thoại AI tự giải quyết", "B6": 6000,
    "B7": "=cost!B8", "B8": 0.6,
    "B10": "=cost!H5*cost!H6", "B11": "=cost!H9*cost!H10*cost!H11",
    "B12": 0.5, "B13": 0.7, "B14": 0.1, "B15": 0.25,
    "B16": "Nhân công", "B18": "=B6*B7", "B19": "=cost!B38",
    "B20": "=B18-B19", "B21": "=B20/B18", "B22": "=cost!B40",
    "B23": "=3*B22", "B24": "=3*B19/B7", "B25": "=B10*B12",
    "B26": "=B10*B13", "B27": "=B11*B14", "B28": "=B11*B15",
    "B29": '=IF(B16="Nhân công",B26,B28)', "B30": "=B29/B7",
    "B32": "Containment (biến thể A)", "B33": "=cost!B7",
    "B34": "=B19/(B6*cost!B6*(1-B8))",
    "G3": "Đối soát / giới hạn mô hình", "H3": "Giá trị", "J3": "Nguồn / lý do",
    "G5": "Lãi gộp mỗi job", "H5": "=B20/B7",
    "G6": "Chi phí chuyển người nếu nhận về", "H6": "=cost!B36",
    "G7": "Tổng chi phí nếu nhận trọn gói", "H7": "=B19+H6",
    "G8": "Biên nếu nhận trọn gói, giữ giá", "H8": "=1-H7/B18",
    "G9": "Thất thoát nếu dùng job thử làm mẫu số", "H9": "=B22-cost!B39",
    "G10": "Biên nếu không có cache", "H10": "=1-(cost!B6*cost!B19*cost!B5*(1+cost!B24)+cost!B34+cost!B35)/B18",
    "G11": "Tăng số lượt gấp đôi", "H11": "=cost!B10*2",
    "J11": "Giả định stress test: 16 lượt, cùng số token và giá mỗi lượt",
    "G12": "AI USD / job nếu số lượt gấp đôi",
    "H12": "=(cost!B12*cost!B15+(H11-1)*cost!B12*cost!B16+H11*(cost!B11-cost!B12)*cost!B14+H11*cost!B13*cost!B17)/1000000+cost!B18",
    "G13": "Tổng chi phí khi số lượt gấp đôi",
    "H13": "=cost!B6*H12*cost!B5*(1+cost!B24)+cost!B34+cost!B35",
    "G14": "Biên khi số lượt gấp đôi", "H14": "=1-H13/B18",
    "G15": "Giá sàn khi số lượt gấp đôi", "H15": "=3*H13/B7",
    "G16": "Containment tối thiểu giữ giá sàn 3 x", "H16": "=3*B19/(B6*cost!B6)",
    "G17": "Containment", "H17": "Job hoàn thành", "I17": "Doanh thu",
    "J17": "Biên gộp", "K17": "Giá sàn", "L17": "Chi phí / job",
    "G25": "Các mốc stress test là giả định, giữ 3.000 job thử và chi phí tháng không đổi (A).",
}
for row, rate in enumerate((0.5, 0.6, 0.7, 0.8, 0.9), 18):
    price.update({f"G{row}": rate, f"H{row}": f"=cost!B6*G{row}",
                  f"I{row}": f"=$B$6*H{row}", f"J{row}": f"=1-$B$19/I{row}",
                  f"K{row}": f"=3*$B$19/H{row}", f"L{row}": f"=$B$19/H{row}"})
price_sources = {
    5: "Chọn outcome cho nhánh tự giải quyết, không thu theo đăng ký khóa; xem Trạm 2",
    6: "Giả định giá thử 6.000 đồng/job vì nằm giữa sàn và trần nhân công tại 70%; cần kiểm chứng willingness to pay",
    7: "Một đơn vị là job hoàn thành, lấy trực tiếp cost B8, không tính ca chuyển người",
    8: "Mốc đề bài: biên gộp mục tiêu ít nhất 60%, trước CAC và chi phí cố định công ty",
    10: "Đề bài A: hai tư vấn viên nhân chín triệu đồng một tháng",
    11: "Đề bài A: 180 lịch nhân 30% nhân sáu triệu, là giá trị liên quan, chưa phải tăng thêm nhờ AI",
    12: "Mốc đề bài: 50% chi phí nhân công cũ",
    13: "Mốc đề bài: 70% chi phí nhân công cũ",
    14: "Mốc đề bài: 10% giá trị tạo ra",
    15: "Mốc đề bài: 25% giá trị tạo ra",
    16: "Chọn nhân công: khách kiểm được ngân sách 18 triệu; không có attribution cho doanh thu khóa học",
    32: "Chọn containment: A có chi phí tháng cố định theo job thử, doanh thu chỉ theo job hoàn thành",
    33: "Đề bài A: containment 70%, dữ kiện tình huống chưa phải báo cáo eval riêng",
}
price.update({f"D{row}": reason for row, reason in price_sources.items()})

channel = {
    "B5": 12, "B6": 25000000, "B7": 0.3, "B8": 50, "B9": 1000,
    "B10": "Sales-led", "B11": "Không áp dụng; EduManager chỉ là phương án so sánh",
    "B13": "=price!B18", "B14": "=B13/cost!B5", "B15": "=price!B21",
    "B16": "=B13*B15*B5", "B17": "=B16/B6",
    "B18": "=(B13*(1-B7)-price!B19)/(B13*(1-B7))",
    "G3": "Kế hoạch / kiểm tra kênh", "H3": "Giá trị", "J3": "Nguồn / lý do",
    "G5": "Trung tâm pilot tháng 1", "H5": 3,
    "J5": "Giả định: ba pilot để người sáng lập làm tận tay, đủ ba cấu hình học phí",
    "G6": "Khách trả phí lũy kế cuối tháng 3", "H6": 10,
    "J6": "Giả định: mười khách là mục tiêu, không phải dự báo hoặc hợp đồng đã có",
    "G7": "Trần thử mở rộng từ tháng 4", "H7": 20,
    "J7": "Giả định: chỉ gấp đôi sau khi nhóm đầu đạt cổng chất lượng và kinh tế",
    "G8": "Công hỗ trợ pilot mỗi trung tâm", "H8": 3000000,
    "J8": "Giả định: 30 giờ nhân 100.000 đồng, đã nằm trong CAC 25 triệu, không cộng trùng",
    "G9": "Giới hạn tổng chi học 3 pilot", "H9": "=H5*H8",
    "G10": "Hoàn CAC theo tháng lãi gộp", "H10": "=B6/(B13*B15)",
    "G11": "Phần dư ngân sách CAC lý thuyết", "H11": "=B16-B6",
    "G12": "CAC budget sau chia đối tác", "H12": "=B13*(1-B7)*B18*B5",
    "G13": "Ngưỡng containment sau chia đối tác", "H13": "=price!B34/(1-B7)",
    "G14": "Đèn cảnh báo containment", "H14": 0.65,
    "J14": "Giả định: cảnh báo 65%, sớm hơn ngưỡng mất mục tiêu 53,10%",
    "G15": "Cổng containment để mở rộng", "H15": 0.68,
    "J15": "Giả định: tối thiểu 68% theo trung bình 30 ngày, kiểm cả hội thoại im lặng",
    "G16": "Cổng biên gộp để mở rộng", "H16": "=price!B8",
    "G17": "Cổng hoàn CAC theo tháng", "H17": 6,
    "J17": "Giả định: sáu tháng, chặt hơn mốc ngân sách 12 tháng để giữ tiền mặt",
    "G18": "Hóa đơn khách mẫu", "H18": "=B13",
}
channel_sources = {
    5: "Mốc công thức của đề: 12 tháng, chưa tính churn hoặc giá trị thời gian của tiền",
    6: "Đề bài A: chi phí chốt một trung tâm bằng người bán khoảng 25 triệu, gồm demo và pilot",
    7: "Đề bài A: EduManager đề nghị 30% doanh thu, chỉ dùng so sánh, không chọn đối tác",
    8: "Mốc kinh nghiệm đề bài: vùng chết từ 50 USD mỗi khách mỗi tháng",
    9: "Mốc kinh nghiệm đề bài: vùng chết tới 1.000 USD mỗi khách mỗi tháng",
    10: "Chọn Sales-led: CAC budget gấp 4,21 lần chi phí chốt, cần bán có tư vấn và phê duyệt dữ liệu",
    11: "Không chọn đối tác; EduManager là tên giả từ đề A để kiểm biên sau chia",
}
channel.update({f"D{row}": reason for row, reason in channel_sources.items()})


def main():
    with ZipFile(FILE) as archive:
        members = [(deepcopy(info), archive.read(info.filename)) for info in archive.infolist()]
    edits = {f"xl/worksheets/sheet{i}.xml": values
             for i, values in enumerate((cost, price, channel), 1)}
    temp = FILE.with_suffix(".building.xlsx")
    try:
        with ZipFile(temp, "w") as archive:
            for info, raw in members:
                if info.filename in edits:
                    raw = fill_sheet(raw, edits[info.filename])
                archive.writestr(info, raw)
        temp.replace(FILE)
    finally:
        temp.unlink(missing_ok=True)
    print("Đã điền đầu vào, nguồn và công thức; chưa tính lại giá trị cache.")
    print("Mở/lưu/đóng bằng Excel hoặc chạy scripts/tinh_lai_excel.ps1 trên Windows.")


if __name__ == "__main__":
    main()
