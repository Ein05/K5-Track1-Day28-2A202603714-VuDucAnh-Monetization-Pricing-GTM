# Trạm 2 · Đếm cái gì (ô 2)

## Chấm hai trục

| Trục | Mức (Thấp / Trung bình / Cao) | Bằng chứng (eval Day 21, log, …) |
|---|---|---|
| Attribution: đo được việc xong là nhờ AI không? | Cao, trong phạm vi hội thoại của tình huống A | Đề A mô tả 2.100/3.000 hội thoại AI tự xử lý, 900 chuyển người. Thiết kế log Trạm 1 cho phép kiểm người tham gia và lịch có được ghi. Đây là dữ kiện tình huống, chưa phải eval đã chạy; attribution đối với đăng ký khóa vẫn thấp. |
| Autonomy: AI tự làm từ đầu tới cuối, hay cần người? | Trung bình | Theo đề A, 70% tự hoàn thành, 30% cần trung tâm xử lý. AI chỉ có quyền với nội dung đã duyệt và đặt lịch, chưa được thương lượng hoặc xử lý khiếu nại. |

## Hai sản phẩm thật để so

Mở trực tiếp trang giá ngày **15/12/2026**; giá USD, giữ cách hiển thị của nhà cung cấp, chưa cộng thuế hay phần bổ sung.

| Sản phẩm | Làm việc gì giống bạn | Đơn vị đếm | Giá | Link trang giá | Ngày tra |
|---|---|---|---|---|---|
| Intercom Fin AI Agent | Trả lời khách và chuyển người khi cần | Outcome, tối đa một outcome/hội thoại; dùng với helpdesk sẵn có có cam kết tối thiểu | 0,99 USD/outcome; ghế helpdesk là thành phần riêng khi dùng Intercom helpdesk | [Intercom pricing](https://www.intercom.com/pricing) | 15/12/2026 |
| Tidio Lyro, Starter AI | Trả lời chat/email đơn giản và bàn giao đội người | Gói tháng có hạn mức chung cho hội thoại AI và người | Hiển thị 33 USD/tháng, thanh toán năm 390 USD/năm, gồm 50 hội thoại AI + người; không phải 50 outcome thành công | [Tidio pricing](https://www.tidio.com/pricing/) | 15/12/2026 |

Fin minh họa thu theo việc AI xử lý; Lyro minh họa mua hạn mức hội thoại. Không chia giá gói cho hạn mức rồi gọi là giá/job thành công, và không giả định hai sản phẩm này hỗ trợ Zalo OA như bài A.

## Decision Note (3 câu)

1. Đơn vị chọn: Outcome, một hội thoại AI tự giải quyết theo định nghĩa Trạm 1, giá 6.000đ/job, không tính phí ca chuyển người và không thu theo học viên đăng ký khóa.
2. Attribution và autonomy, bằng chứng: Attribution cao ở việc hoàn thành hội thoại theo tình huống A nhưng autonomy trung bình 70%, vì vậy chỉ thu cho nhánh tự hoàn thành và yêu cầu eval cùng log đối soát trước khi xác nhận giả định.
3. Lệch khỏi gợi ý của ma trận, lý do thị trường: Không áp outcome cho toàn bộ tuyển sinh cần người, chỉ cho nhánh hội thoại tự giải quyết có dấu vết tương tự Fin, với điều khoản hủy job khi mở lại hoặc tranh chấp.

## Nếu chọn hybrid

- Phần nền cố định mua được: Không chọn hybrid; không có phí nền hoặc ghế ẩn. Trung tâm đặt trần ngân sách 12.600.000đ/tháng; chạm trần thì yêu cầu duyệt thêm hoặc chuyển người, không tiếp tục chạy miễn phí.

**Rủi ro hành vi:** hội thoại rất dài nhưng không hoàn thành tăng chi phí mà không tạo doanh thu. Giới hạn thời gian và độ dài là thiết kế cần thử, không bảo đảm mọi hội thoại chỉ có 8 lượt. Theo dõi chi phí/job, containment, dừng mở rộng khi mất hành lang giá; kịch bản 16 lượt trong Excel kiểm tra rủi ro này. Nếu eval chưa chứng minh được resolved_event, chưa đủ điều kiện bán outcome.
