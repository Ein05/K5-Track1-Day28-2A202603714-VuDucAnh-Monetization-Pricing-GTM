# Nhật ký hỗ trợ AI

Ngày 15/12/2026 · Công cụ: Codex (OpenAI), trong cùng phiên làm việc.

Người dùng yêu cầu **“Lab 28. Hoàn thành lab và push”**, sau đó **“làm tiếp và push”**. AI đã đọc đề và rubric, chọn tình huống A, soạn nội dung, tạo công thức bằng script, dùng Microsoft Excel tính lại/lưu, tra trực tiếp hai trang giá và chạy kiểm tra. Không có dữ liệu khách hàng thật. Các lượt dưới gồm yêu cầu gốc và các bước tự phản biện trong cùng phiên; không giả vờ đã có những cuộc chat hoặc ý kiến của người khác.

“Quyết định” là quyết định giữ/bỏ phương án trong bản bài làm do Codex thực hiện theo yêu cầu; người học cần đọc lại trước khi nộp, không mặc định đã tự kiểm chứng mọi luận điểm.

| Prompt | AI nói | Quyết định | Vì sao |
|---|---|---|---|
| Yêu cầu gốc: hoàn thành Lab 28 và push | Chọn bài A vì repo chỉ có khung, đề cung cấp đủ dữ kiện để làm mô hình minh bạch. | Chấp nhận | Dùng thống nhất một tình huống; nguồn mỗi đầu vào được ghi cột D. AI soạn toàn bộ bản nháp, không chỉ sửa văn phong. |
| Tự phản biện Trạm 1: câu định vị và phần việc nào thực sự nhận? | Định vị như phần việc trực tin nhắn; trung tâm vẫn xử lý ca khó, không tuyên bố thay cả hai nhân viên. | Chấp nhận | Ngân sách 18 triệu từ đề không chứng minh cắt được 18 triệu; đã ghi phạm vi toàn 3.000 hội thoại và phần ngoài giờ riêng. |
| Tự phản biện Trạm 2: có nên tính tiền theo lịch học thử hoặc đăng ký khóa? | Phương án outcome theo đăng ký dễ gắn tiền, nhưng attribution doanh thu chưa chứng minh; chuyển sang hội thoại AI tự giải quyết. | Một phần | Giữ outcome trong phạm vi có dấu vết, loại suy luận 180 lịch và 54 đăng ký là thành quả tăng thêm do AI. Hai trang giá được mở trực tiếp, không lấy trí nhớ của AI làm nguồn. |
| Tự phản biện CFO: mẫu số và cache đúng chưa? | API phát sinh trên 3.000 job thử, chi phí/job chia 2.100 job hoàn thành; cache ghi một lần và đọc bảy lần. | Chấp nhận | Excel cost B19:B22 cho 0,0500 / 0,0258 USD, tiết kiệm 48,4%; B38/B8 = 1.820,66đ. Chia 3.000 làm thấp hơn 30%, không nhầm với tỷ lệ tăng 42,86%. |
| Tự phản biện giá trần: có nên lấy 10–25% của 324 triệu làm trần bán? | Phương án trần giá trị cho 32,4–81 triệu nhưng thiếu quan hệ nhân quả với AI. | Từ chối | Chọn trần nhân công 12,6 triệu mà khách tự kiểm; không dùng doanh thu học phí để biện hộ giá cao hoặc gọi phần chênh là tiết kiệm tiền thật. |
| Tự phản biện ngưỡng: đạt biên 60% đã đủ chưa? | Ngưỡng containment 53,10% giữ biên 60%, nhưng quy tắc sàn 3 × đòi 63,72%. | Chấp nhận | Hai điều kiện khác nhau; thêm price H16 và cổng cảnh báo 65%, không gọi kịch bản containment 60% là đạt toàn bộ yêu cầu. |
| Tự phản biện kỹ sư: số đầu vào nào tăng gấp đôi làm gãy mô hình? | Tăng 8 lên 16 lượt cho biên 55,48%, sàn 8.013,26đ cao hơn trần 6.000đ. | Chấp nhận | Đối chiếu price H11:H15 sau khi Excel tính, ghi rõ giả định giữ token/lượt và containment. Không nhân đôi tùy tiện toàn bộ hóa đơn API. |
| Tự phản biện kênh: chọn đối tác vì có 1.200 khách sẵn hay dùng người bán? | Phương án EduManager có tập khách nhưng chia 30% kéo biên giữ lại xuống 56,65%; Sales-led đủ CAC budget 4,21 lần. | Từ chối | Không chọn đối tác cho 90 ngày; giữ đúng Sales-led, mô tả vùng chết và giả định 12 tháng doanh thu. Không tuyên bố đã ký với EduManager. |
| Tự phản biện người duyệt mua: có thể hứa dữ liệu không dùng huấn luyện và đã có Day 21–27? | Chỉ có bảng tính và báo cáo mẫu; còn thiếu eval, DPA, luật dừng, dashboard và thử xuất dữ liệu. | Chấp nhận | Liệt kê Chưa có, chủ trách nhiệm và deadline; không suy chính sách nhà cung cấp khi chưa chọn API và kiểm văn bản. |
| Tự rà One-Pager: có thể thay test người lạ bằng tự đọc hoặc viết tên bạn cùng lớp? | AI chỉ tự rà khả năng đọc; không có phản hồi từ người đọc độc lập. | Từ chối | README ghi rõ chưa thực hiện test người lạ; câu hỏi tự rà không được ghi thành phản hồi của người thật. Trạng thái kiểm hình thức không chứng nhận bước này. |

Kiểm chứng số bằng Excel thật, script gốc `scripts/tom_tat.py`, `scripts/kiem_nop_bai.py` và đối chiếu số học độc lập; giữ nguyên các script chấm bài. Giá API trong tình huống A giữ nguyên theo đề, không coi là báo giá hiện hành. Nguồn thị trường: [Intercom](https://www.intercom.com/pricing), [Tidio](https://www.tidio.com/pricing/), tra 15/12/2026.
