# Trạm 4 · Gặp khách ở đâu (ô 3)

## Pain moment

| Phần | Của bạn |
|---|---|
| Mấy giờ | 21h30 tối hoặc cuối tuần, nằm trong ca 18h–23h của tình huống A. |
| Khách đang làm gì | Phụ huynh hỏi học phí, còn chỗ học thử không; trưởng tuyển sinh thấy tin chưa trả lời và phải gọi người trực. Người mua là giám đốc trung tâm, người chạm nỗi đau hằng ngày là trưởng tuyển sinh. |
| Đang nhìn vào app, kênh nào | Phụ huynh ở Zalo hoặc Facebook Messenger; trưởng tuyển sinh ở hộp thư Zalo OA/fanpage của chính trung tâm. |

## Điểm nhúng

- Sản phẩm nằm ở: Trực tiếp trong luồng tin nhắn Zalo OA và fanpage đang có, có nút yêu cầu tư vấn viên, chỉ báo AI và hàng chờ bàn giao; người đi bán demo ngay trên hộp thư mẫu theo bảng học phí của trung tâm.

Đây là thiết kế tích hợp, chưa tuyên bố đã có kết nối production hoặc quyền truy cập OA. Mặt tích hợp là nơi dùng sản phẩm; kênh thu hút người mua trong 90 ngày là Sales-led.

## Tiền nuôi kênh

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Doanh thu một khách mỗi tháng | 12.600.000đ | channel, B13 |
| Doanh thu một khách mỗi tháng (USD) | 484,62 USD theo tỷ giá giả định 26.000đ | channel, B14 |
| Ngân sách CAC | 105.319.296đ = 8.776.608 × 12 | channel, B16 |
| Chi phí thật để có một khách bằng người đi bán | 25.000.000đ theo đề A, không phải CAC đã đo | channel, B6 |
| Ngân sách CAC ÷ chi phí thật (lần) | 4,21 lần | channel, B17 |
| Biên lãi gộp nếu chia doanh thu cho đối tác | 56,65%, chia 30% doanh thu cho EduManager | channel, B18 |

- Kết luận vùng chết: 484,62 USD/khách/tháng nằm trong khoảng kinh nghiệm 50–1.000 USD của bài, cảnh báo khách khó tự mua nhưng doanh thu có thể chưa nuôi được bán hàng nặng; phép tính riêng lại cho CAC budget gấp 4,21 lần chi phí chốt, nên cần đo thời gian hoàn vốn và giữ phạm vi bán hàng gọn thay vì coi vùng chết là lệnh cấm.

Lãi gộp tháng 8.776.608đ; hoàn CAC lý thuyết 2,85 tháng (`channel!H10`), tính từ khi bắt đầu thu tiền. Budget 105,32 triệu giả định khách duy trì volume và trả đủ 12 tháng; chưa có churn, công nợ, độ trễ bán hoặc discount. Đó là mức trần theo bài, **không phải ngân sách được phép tiêu ngay**; dùng CAC thực 25 triệu và cổng hoàn vốn tối đa 6 tháng.

Nếu chia 30% cho EduManager: doanh thu giữ lại 8.820.000đ, lãi gộp 4.996.608đ, biên 56,65% trên doanh thu giữ lại; trên hóa đơn khách là 39,66%. Không nhầm hai mẫu số. Muốn đạt biên 60% sau chia cần containment 75,86%, cao hơn tình huống 70% (`channel!H13`). Vì vậy không chọn đối tác trong 90 ngày này.

## Kênh 90 ngày

Đúng 1 kênh cho toàn bộ kế hoạch.

- Kênh: Sales-led
- Lý do bằng số: Tại 12,6 triệu/khách/tháng, budget CAC 105.319.296đ vượt chi phí chốt 25 triệu khoảng 4,21 lần; bán có tư vấn giúp giám đốc duyệt quyền dữ liệu và phạm vi bàn giao, còn demo trên chính hộp thư giải quyết pain moment 21h30.
- Tên công ty đối tác: Không áp dụng.
- Đối tác được gì ngoài hoa hồng: Không áp dụng.
- Nếu họ bỏ mình ngày mai, họ mất gì: Không áp dụng.

## Kế hoạch 90 ngày

Các mục tiêu là giả định kế hoạch, không phải kết quả đã đạt. Vũ Đức Anh chịu trách nhiệm trong vai người sáng lập; trưởng tuyển sinh tại khách là vai trò cần thống nhất trước pilot.

| Chặng | Mục tiêu bằng số | Người chịu trách nhiệm | Làm gì, thu dữ liệu hay chỉ số gì |
|---|---|---|---|
| Tháng 1 · học sâu với ít khách, làm tận tay | 3 trung tâm pilot, 30 giờ hỗ trợ/trung tâm; trần công học 9.000.000đ, nằm trong CAC | Vũ Đức Anh trực tiếp gặp và vận hành; trưởng tuyển sinh duyệt nội dung | Phỏng vấn giám đốc, quan sát ca 21h30, ghi log ẩn danh, đo resolved_event, số lượt, cache, QA và công bàn giao. Xác nhận giá 6.000đ/job và quyền xử lý dữ liệu. |
| Tháng 2–3 · nhân rộng qua kênh đã chọn | 10 khách trả phí lũy kế cuối ngày 90; CAC mỗi khách ≤25.000.000đ, hoàn vốn ≤6 tháng | Vũ Đức Anh phụ trách bán và chi phí; người vận hành tại khách xác nhận đối soát | Demo trực tiếp cùng một ngách trung tâm; chuẩn hóa onboarding sau pilot, không mở thêm kênh. Mỗi tuần xem containment, chi phí/job, công hỗ trợ, tranh chấp; cảnh báo dưới 65%, dừng thêm khách nếu dưới 60% biên hoặc mất sàn 3 ×. |
| Tháng 4 trở đi · chỉ mở rộng sau khi thắng rõ một ngách | Chỉ nâng trần lên 20 khách nếu nhóm đầu đạt containment ≥68%, biên ≥60%, hoàn CAC ≤6 tháng trong 30 ngày và không có sự cố nghiêm trọng chưa xử lý | Vũ Đức Anh quyết định cổng; trưởng tuyển sinh xác nhận bàn giao | Giữ một ngách và quy trình bán đã kiểm chứng. Không đủ cổng thì sửa chất lượng/chi phí/giá trước, không tuyển thêm đội bán. |

Nguồn chỉ tiêu: `channel!H5:H17`; 65% là cảnh báo sớm cao hơn cổng giá sàn 63,72%, 68% dành khoảng đệm vận hành. Dashboard Day 27 chưa có trong repo; đây là đặc tả chỉ số và cổng cần dựng, không phải dashboard đang hoạt động.
