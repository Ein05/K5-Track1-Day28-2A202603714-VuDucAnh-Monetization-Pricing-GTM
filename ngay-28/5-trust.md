# Trạm 5 · Vì sao họ tin (ô 4)

Đây là hồ sơ đề xuất cho tình huống A. Repo không có sản phẩm triển khai, log khách thật hoặc bộ tài liệu Day 21–27 của sản phẩm này; chỉ đánh dấu đã có đối với tài liệu thật sự nằm trong repo. Các cam kết vận hành sau đây cần nghiệm thu trước khi dùng dữ liệu thật.

## Ba câu người duyệt mua luôn hỏi

### 1. AI có bịa không, nói sai với khách thì sao?

Có thể sai. Mức 70% của đề là tỷ lệ tự giải quyết, **không phải tỷ lệ câu trả lời đúng**. Thiết kế chỉ cho trả lời từ bảng học phí/lịch lớp đã được trung tâm duyệt, lưu nguồn và phiên bản; thiếu hoặc mâu thuẫn thì từ chối kết luận và chuyển người. Không cho tự đặt ưu đãi, duyệt hoàn phí hoặc cam kết kết quả học.

Cổng đề xuất: kiểm quyền → tra nguồn còn hiệu lực → kiểm quy tắc giá/lịch → chỉ ghi lịch khi công cụ xác nhận → đối soát việc hoàn thành. Yêu cầu gặp người phải vượt mọi logic tự động. Khi sai học phí/lộ dữ liệu: người vận hành dừng tự động, giữ log sự cố có phân quyền, trưởng tuyển sinh liên hệ đính chính, người sáng lập sửa và chạy lại eval trước bật lại. Không thu phí job bị xác nhận sai. Đây là quy trình đề xuất, chưa phải bằng chứng đã có kill switch hay đã vượt eval.

### 2. Dữ liệu có bị dùng để huấn luyện mô hình không?

Chưa thể xác nhận cho hệ thống này vì chưa chọn và kiểm hợp đồng nhà cung cấp API. **Điều kiện mua đề xuất:** không dùng nội dung của trung tâm để huấn luyện, không bật tùy chọn chia sẻ dữ liệu, có văn bản về lưu trữ, nhà xử lý phụ và xóa dữ liệu; chưa chứng minh được thì chỉ thử bằng dữ liệu tổng hợp, không đưa tin nhắn phụ huynh thật vào mô hình.

Dữ liệu dự kiến gồm tin nhắn, tên phụ huynh, nhu cầu, số liên hệ và lịch học thử; tránh thu thông tin trẻ em không cần thiết. Tách định danh khỏi nội dung gửi mô hình, che số liên hệ, giới hạn quyền theo trung tâm, mã hóa khi truyền/lưu và ghi nhật ký truy cập. Đề xuất giữ hội thoại 30 ngày để đối soát, sau đó xóa hoặc chỉ giữ thống kê ẩn danh; phải thỏa thuận với trung tâm và kiểm thử xóa cả bản sao lưu theo chính sách đã ký. Chưa có DPA, sơ đồ luồng dữ liệu, bằng chứng cấu hình hoặc kiểm thử phân quyền; Vũ Đức Anh phụ trách hoàn thiện trước 19/12/2026.

### 3. Công ty bạn ngừng hoạt động thì dữ liệu ở đâu, lấy lại thế nào?

Thiết kế để Zalo OA, fanpage và tài khoản lịch thuộc trung tâm; không giữ mật khẩu tài khoản khách. Trung tâm có quyền xuất hội thoại, trạng thái bàn giao, lịch học thử và phiên bản nội dung thành CSV/JSON, kèm mô tả trường dữ liệu. Hóa đơn chỉ chứa số job và mã đối soát ẩn danh.

Điều khoản đề xuất khi chấm dứt: thông báo trước 30 ngày nếu có thể, cung cấp bản xuất và hướng dẫn kiểm tra số bản ghi, bàn giao về hộp thư người thật, thu hồi token kết nối, xóa bản sao trong vòng 30 ngày sau bàn giao và xác nhận bằng văn bản. Không hứa truy cập dịch vụ tiếp tục tồn tại khi công ty đóng đột ngột: cần cơ chế xuất định kỳ sang kho của trung tâm và thử khôi phục độc lập. Chưa có công cụ xuất/khôi phục đã kiểm chứng; Vũ Đức Anh làm bản thử trước 20/12/2026, chỉ nghiệm thu sau khi khách tự mở được bản xuất.

## Bộ bằng chứng

| Tài sản | Trả lời câu gì | Nguồn trong khóa | Trạng thái | Nội dung cụ thể, hoặc người làm + deadline |
|---|---|---|---|---|
| Báo cáo eval | Đúng bao nhiêu %, ca nào chuyển người | Day 21 | Chưa có | Vũ Đức Anh · 18/12/2026: bộ 100 ca tổng hợp gồm hỏi giá/lịch, yêu cầu gặp người, nội dung ngoài phạm vi, prompt injection và ghi lịch lỗi; báo cáo đúng/sai, containment cùng định nghĩa job; không biến 70% đề bài thành kết quả chạy thật. |
| Rủi ro và trách nhiệm | Ai chịu khi sai, quyền dừng ở đâu | Day 22 | Chưa có | Vũ Đức Anh · 19/12/2026: sổ rủi ro sai học phí, lộ dữ liệu, mất kết nối; ma trận ai duyệt, ai dừng, ai đính chính; DPA và sơ đồ dữ liệu cho người duyệt mua. Phần trả lời phía trên mới là bản phác. |
| Chuỗi cổng, luật dừng | Sai thì rút lại thế nào | Day 23 | Chưa có | Vũ Đức Anh · 19/12/2026: hiện thực và ghi bằng chứng thử cổng nguồn, kiểm lịch, chuyển người, kill switch và rollback; diễn tập lỗi học phí trước khi mở pilot. |
| Kinh tế đơn vị | Bạn có sống đủ lâu để phục vụ tôi không | Day 24, Trạm 3 hôm nay | Đã có | [Bảng tính](3-cost-price.xlsx) cost/price/channel và [giải thích](3-cost-price.md): đủ bốn lớp, job hoàn thành, ngưỡng, cache và stress test; toàn bộ là tình huống A, chưa phải chi phí vận hành đo được. |
| Operating dashboard | Bạn có biết mình đang tốt hay xấu không | Day 27 | Chưa có | Vũ Đức Anh · 20/12/2026: dashboard số thử/hoàn thành, chi phí, số lượt, cache, QA, bàn giao, CAC và công nợ; đèn containment 65%, cổng giá sàn 63,72%, biên 60%; [Trạm 4](4-channel.md) mới có đặc tả. |
| Báo cáo cho người giữ tiền | Họ thấy giá trị bằng ngôn ngữ của họ | Hôm nay | Đã có | Bảng mẫu ngay dưới và [One-Pager](ONE-PAGER.md): số việc tự xử lý, ca còn phải giao người, lịch học thử, tiền phải trả; chỉ là mẫu dựa đề A, không gắn tên khách hoặc tuyên bố tiết kiệm thực tế. |

Không lấy tài liệu không có trong repo để giả vờ đã hoàn thành Day 21–27. Deadline là kế hoạch trách nhiệm của bài tập, không phải lịch hẹn hay nhắc việc đã tạo bên ngoài.

## Báo cáo tháng gửi người giữ tiền

Giá trị mẫu, không phải kết quả kinh doanh. Các số truy về vùng nháp của workbook.

| Con số | Giá trị mẫu một tháng | Vì sao người giữ tiền quan tâm |
|---|---|---|
| Hội thoại tự giải quyết | 2.100 cuộc, cost!B8 | Khối lượng không cần tư vấn viên tiếp nhận, có danh sách job đối soát. |
| Ca chuyển trung tâm | 900 cuộc, cost!H13 | Biết phần nhân lực còn phải bố trí; không tuyên bố thay toàn bộ đội tư vấn. |
| Lịch học thử ghi nhận | 180 lịch, cost!H9 | Đầu ra tuyển sinh gần nhu cầu kinh doanh; chưa quy 54 đăng ký kỳ vọng thành doanh thu tăng thêm nhờ AI. |
| Tiền dịch vụ phải trả | 12.600.000đ = 2.100 × 6.000, price!B18 | So với ngân sách nhân sự 18 triệu và công xử lý ca khó; không gọi phần chênh là tiết kiệm chắc chắn. |
