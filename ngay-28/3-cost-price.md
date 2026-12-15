# Trạm 3 · Chi phí và giá (ô 2, phần số)

Nguồn số: [workbook đã tính và lưu bằng Microsoft Excel](3-cost-price.xlsx), tình huống A. Tiền VND, một trung tâm trong một tháng; số hiển thị làm tròn, công thức giữ độ chính xác đầy đủ. Giá API là tham khảo của đề, không gán cho mô hình thương mại cụ thể.

## Sáu con số

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi job (chia cho job hoàn thành) | 1.820,66đ/job hoàn thành | cost, B40 |
| Giá sàn (3 ×) | 5.461,99đ/job, làm tròn lên 5.462đ | price, B23 và B24 |
| Giá trần (cách bạn chọn) | 12.600.000đ/tháng; 6.000đ/job tại 2.100 job | price, B29 và B30 |
| Giá bán đề xuất | 6.000đ/job tự giải quyết | price, B6 |
| Biên lãi gộp | 69,66% | price, B21 |
| Ngưỡng sống còn | Containment tối thiểu 53,10% để biên đạt 60% | price, B34 |
| Eval hiện tại | 70% theo tình huống A, chưa có eval thực tế trong repo | price, B33 |

## Số đi kèm

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí AI một job, không cache (USD) | 0,0500 USD | cost, B19 |
| Chi phí AI một job, có cache (USD) | 0,0258 USD | cost, B20 |
| Cache tiết kiệm | 48,4% chi phí AI | cost, B21 |
| Tổng chi phí một tháng | 3.823.392đ | cost, B38 |
| Chi phí mỗi job thử | 1.274,46đ, chỉ để so sánh | cost, B39 |

## Biến thể HITL

- Chọn: A
- Lý do (một câu): Trung tâm tự xử lý 900 ca chuyển người nên startup chỉ chịu QA nội bộ, còn hợp đồng outcome chỉ nhận phần AI tự giải quyết và không bao gồm hoàn thành ca chuyển.

Không nhận xử lý trọn gói rồi bỏ chi phí người ra ngoài. Nếu startup nhận ca chuyển, phải dùng B: thêm 5.400.000đ/tháng, tổng 9.223.392đ, biên chỉ 26,80% tại giá cũ (`price!H6:H8`). Trung tâm vẫn chịu công của 900 ca chuyển; khoản này phải có trong đánh giá tổng chi phí mua của họ.

## Giá trần: chọn cách nào

- Lý do chọn: Theo nhân công, 18.000.000 × 50–70% cho hành lang 9.000.000–12.600.000đ/tháng; theo giá trị, 180 × 30% × 6.000.000 = 324.000.000đ, lấy 10–25% ra 32.400.000–81.000.000đ/tháng, cao hơn mốc nhân công tương ứng 23.400.000–68.400.000đ; chọn nhân công vì khách kiểm được ngân sách đang chi và chưa có attribution cho doanh thu học phí.

Chọn mốc cao 70% theo quy ước bài tập vì tình huống giao được 70% hội thoại; giá 6.000đ chạm trần, cần kiểm chứng khả năng trả tiền trong pilot. Đây là **trần đàm phán giả định**, không phải tiền lương chắc chắn tiết kiệm. Ca khó có thể tốn nhiều công hơn ca thường, nên không được mặc định 70% hội thoại bằng 70% giờ công hoặc cắt được hai nhân viên. Nếu khách xác định trần thực tế dưới 5.462đ/job, dừng bán giá hiện tại, giảm chi phí hoặc đổi phạm vi trước.

## Ngưỡng sống còn

- Một câu: Với biến thể A, giá 6.000đ và 3.000 hội thoại thử, containment phải đạt 53,10% để biên gộp đạt 60%; tình huống hiện tại 70% cao hơn ngưỡng 16,90 điểm phần trăm, nhưng phải đạt 63,72% để đồng thời giữ quy tắc giá sàn 3 × chi phí.

Đặt c là containment và C = 3.823.392đ. Với số hội thoại thử và chi phí/tháng giữ nguyên, doanh thu = 6.000 × 3.000 × c. Giải `1 − C / (6.000 × 3.000 × c) ≥ 60%` được `c ≥ C / (6.000 × 3.000 × 40%) = 53,1027%` (`price!B34`). Cổng giá sàn mạnh hơn: `6.000 ≥ 3C/(3.000c)`, tức `c ≥ 63,7232%` (`price!H16`). Ngưỡng không áp dụng nguyên trạng khi số lượt, volume hoặc chi phí QA thay đổi.

| Containment giả định | Job hoàn thành | Doanh thu | Biên gộp | Đánh giá |
|---|---:|---:|---:|---|
| 50% | 1.500 | 9.000.000đ | 57,52% | Dưới mục tiêu 60% |
| 60% | 1.800 | 10.800.000đ | 64,60% | Đạt biên mục tiêu, chưa giữ sàn 3 × |
| 70% | 2.100 | 12.600.000đ | 69,66% | Kịch bản cơ sở |
| 80% | 2.400 | 14.400.000đ | 73,45% | Vượt trần ngân sách tháng 12,6 triệu; cần duyệt thêm hoặc dừng tự động |
| 90% | 2.700 | 16.200.000đ | 76,40% | Tương tự: doanh thu lý thuyết trước trần ngân sách |

Nguồn công thức: `price!G18:L22`. Bảng stress test chưa áp trần chi tiêu, không phải dự báo doanh thu thực nhận.

## Đối chiếu bốn lớp và rủi ro chính

| Lớp | Phép tính tháng | Thành tiền |
|---|---|---:|
| API | 3.000 × 0,0258 × 26.000 | 2.012.400đ |
| Retry | 8% × 2.012.400 | 160.992đ |
| Hạ tầng | Theo đề, gồm máy chủ, kết nối và log | 1.200.000đ |
| HITL nội bộ | 3.000 × 5% × 3/60 × 60.000, tức 150 ca và 7,5 giờ QA | 450.000đ |

Cache tính đúng một lần ghi: `(4.000 × 1,25 + 7 × 4.000 × 0,1 + 8 × 1.000 × 1 + 8 × 250 × 5) / 1.000.000 = 0,0258 USD`. Không cache: `8 × (5.000 × 1 + 250 × 5) / 1.000.000 = 0,05 USD`. Chia nhầm 3.000 job thử làm chi phí/job thấp hơn đúng 30%, hay chi phí đúng cao hơn số sai 42,86%.

**Biến có thể giết mô hình:** số lượt trung bình tăng từ 8 lên 16, giữ nguyên các đầu vào còn lại. Excel cho API/job 0,0470 USD, tổng 5.609.280đ, biên 55,48%, sàn 8.013,26đ/job cao hơn trần 6.000đ (`price!H11:H15`). Mất cache hoàn toàn cũng kéo biên xuống 53,48% (`price!H10`). Cần đo token thực, cache hit, số lượt và billable jobs, không chỉ nhìn containment.

Biên gộp chưa trừ CAC, nghiên cứu sản phẩm, quản trị, thuế và chi phí cố định chung; không gọi đây là lợi nhuận ròng. QA và hạ tầng dùng số đề bài; trước bán thật phải đo chi phí vận hành, onboarding và giám sát phát sinh. Các ô tự kiểm gốc đều giữ công thức, không chỉnh script chấm bài để đạt.
