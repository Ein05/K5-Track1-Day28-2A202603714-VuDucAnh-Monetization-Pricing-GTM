# Trạm 1 · Ai trả tiền (ô 1)

**Bài A · Trợ lý tư vấn buổi tối cho trung tâm tiếng Anh.** Số liệu là tình huống trong [đề bài A](../docs/02-ba-bai.md), không phải kết quả triển khai thực tế. Các quy tắc vận hành dưới đây là thiết kế đề xuất.

## Hai câu định vị

| Kiểu | Câu định vị | Túi tiền (phần mềm / nhân sự / vận hành) | Ai duyệt chi | Khách đem bạn ra so với |
|---|---|---|---|---|
| Câu A · công cụ, nền tảng | Nền tảng chatbot AI trả lời học phí, lịch khai giảng và đặt học thử trên Zalo OA, fanpage. | Phần mềm | Giám đốc trung tâm, tham vấn phụ trách IT | Phần mềm chatbot và hộp thư chăm sóc khách hàng đang dùng |
| Câu B · nhận một phần việc đang có người làm | Trợ lý nhận phần tư vấn lặp lại trong ca tối và cuối tuần, chuyển ca khó về tư vấn viên của trung tâm. | Nhân sự | Giám đốc trung tâm, trưởng tuyển sinh xác nhận hiệu quả | Công trực ca tối và cuối tuần của hai tư vấn viên |

## Câu được chọn

- Chọn: B
- Lý do theo túi tiền: Túi nhân sự đang có khoản chi 18.000.000đ/tháng cho hai tư vấn viên; giám đốc có thể so chi phí và khối lượng việc ngay. Bán phần việc có thể giao, đồng thời nói rõ trung tâm vẫn giữ người cho ca khó; không cam kết cắt toàn bộ hai vị trí.

## Lần ngược 4 bước

| Bước | Câu trả lời |
|---|---|
| 1. Việc nào | Trả lời học phí, lịch lớp, kiểm tra trình độ và ghi nhận lịch học thử trong hộp thư của trung tâm. |
| 2. Hôm nay ai làm | Hai tư vấn viên trực ca tối và cuối tuần; trưởng tuyển sinh xử lý ngoại lệ. |
| 3. Đang tốn bao nhiêu (tiền, giờ công, khách mất) | Đề A: 2 × 9.000.000 = 18.000.000đ/tháng; 3.000 hội thoại, 45% ngoài giờ tức 1.350 hội thoại. Chưa có dữ liệu quy đổi khách mất thành tiền. |
| 4. Ai duyệt khoản đó | Giám đốc trung tâm ký từ ngân sách nhân sự sau khi trưởng tuyển sinh đối soát việc hoàn thành. |

## Phạm vi: nói thật

| Việc người đang làm | Sản phẩm nhận / Vẫn để người | Ghi chú |
|---|---|---|
| Trả lời học phí và lịch khai giảng chuẩn | Sản phẩm nhận | Chỉ dùng bảng đã được trung tâm duyệt, có phiên bản và ngày hiệu lực. |
| Giới thiệu kiểm tra trình độ và đặt lịch học thử | Sản phẩm nhận | Chỉ xác nhận khi ghi lịch thành công; không tự đánh giá trình độ. |
| Phân loại nhu cầu, ghi ngữ cảnh bàn giao | Sản phẩm nhận | Không tính phí hoàn thành nếu đã chuyển người. |
| Tư vấn chuyên sâu, ưu đãi, chốt khóa học | Vẫn để người | Không quy doanh thu đăng ký khóa cho AI. |
| Khiếu nại, hoàn phí, yêu cầu gặp người | Vẫn để người | Dừng tự động; ngoài giờ thông báo thời điểm người phụ trách tiếp nhận. |

Mô hình tháng tính **toàn bộ 3.000 hội thoại trên hộp thư**, có hỗ trợ ngoài giờ. Không lấy riêng 1.350 hội thoại ngoài giờ làm mẫu số rồi giữ doanh thu cả tháng. Tỷ lệ 70% là dữ kiện trên tập 3.000 của đề, chưa có tỷ lệ riêng cho ca tối.

## Định nghĩa một job

- Một job là: Một hội thoại tư vấn được AI tự giải quyết trong phạm vi đã duyệt, trả lời đủ yêu cầu hoặc ghi lịch thành công, không có người tham gia và khách xác nhận xong hoặc không hỏi lại cùng vấn đề trong 24 giờ sau câu trả lời cuối.

| Phép kiểm | Trả lời |
|---|---|
| Khách có coi đó là giá trị không (không phải "một lần gọi API")? | Có: một nhu cầu tư vấn được giải quyết mà tư vấn viên không phải tiếp nhận; lịch đặt chỉ là một loại nhu cầu, không thu thêm lần nữa. |
| Đếm tự động được không? Đếm bằng gì? | Thiết kế bộ đếm theo conversation_id, intent, phiên bản nội dung, booking_status, human_handoff, resolved_at. Ghi một resolved_event sau cửa sổ 24 giờ, loại retry, spam, bản trùng. |
| Viết thành câu chặt được không? | Mỗi conversation_id tính tối đa một job trong một kỳ xử lý; mở lại cùng vấn đề trong cửa sổ đối soát thì hủy job, đã xuất hóa đơn thì ghi giảm kỳ sau. Tranh chấp đối chiếu log ẩn danh và mẫu QA. |

**Giả định cần kiểm chứng:** cửa sổ 24 giờ hạn chế tính nhầm im lặng thành thành công. QA đọc lại 5% tổng hội thoại và kiểm riêng nhóm im lặng; tỷ lệ hoàn thành theo định nghĩa này phải đo lại trước khi bán thật.
