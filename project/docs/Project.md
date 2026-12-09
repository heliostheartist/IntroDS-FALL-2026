**Paper: *Revisiting Knowledge Tracing: A Simple and Powerful Model* (ACM Multimedia 2024).**

**GitHub: [https\://github.com/lilstrawberry/ReKT](https://github.com/lilstrawberry/ReKT?utm_source=chatgpt.com)**

**Yêu cầu đồ án:**  
1\. Đọc toàn bộ paper (Abstract, Introduction, Related Work, Method, Experiments, Conclusion).   
2.1 Phát biểu bài toán paper giải quyết. Input là gì (dạng dữ liệu), output là gì. Có ví dụ minh hoạ 1 mẫu input → output và ý nghĩa ứng dụng.  
2.2 Các cách người ta thường dùng để giải bài toán này; ưu/nhược điểm và hạn chế mà paper muốn khắc phục.  
2.3 Ý tưởng chính của paper; sơ đồ / các bước của phương pháp; điểm mới so với các công trình ở 2.2.  
2.4 Tác giả đánh giá thế nào: dữ liệu thử nghiệm, độ đo (metric), phương pháp so sánh (baseline), kết quả chính và kết luận.  
3.1 Dữ liệu được thu thập thế nào, từ nguồn nào; gồm bao nhiêu mẫu, bao nhiêu thuộc tính/cột, kiểu dữ liệu; chia train/test (nếu có).  
3.2 Thống kê mô tả (min, max, trung bình, trung vị…); mẫu dài/ngắn thế nào (văn bản, chuỗi thời gian…); phân bố giá trị/nhãn; dữ liệu thiếu, ngoại lai.  
3.3 Vẽ đồ thị phù hợp (histogram, boxplot, bar chart theo nhãn, line chart cho chuỗi thời gian…), mỗi đồ thị có nhận xét.  
**Sản phẩm báo cáo:**  
Slide báo cáo (2.1-2.4)  
Report báo cáo (2.1-2.4 và 3.1-3.3)

## **Nguyên tắc chung**

1. Phân biệt hai dạng bài toán (cả nhóm dùng thống nhất thuật ngữ):  
   * Concept-based KT: dự đoán khả năng trả lời đúng một concept.  
   * Question-based KT: dự đoán khả năng trả lời đúng một câu hỏi cụ thể.  
2. Ranh giới 2.4 và 3.x: số liệu lấy từ bảng trong paper ghi ở 2.4; số liệu nhóm tự tính ghi ở 3.1–3.2. Nếu hai bên lệch nhau (do sampling, lọc dữ liệu) thì phải giải thích lý do lệch trong report.  
3. Mọi con số lấy từ paper phải ghi rõ bảng/mục nguồn; chỉ phát biểu những gì paper thực sự nêu.

**Thành viên 1 – Paper & Problem Analysis**

2.1 – 2.2, 2.4a

* Đọc và phân tích Abstract, Introduction, Related Work.  
* Phát biểu bài toán Knowledge Tracing.  
* Xác định Input, Output.  
* Tạo ví dụ Input → Output.  
* Phân tích các phương pháp truyền thống và hạn chế.

**Thành viên 2 – Method & Experiments**

2.3 – 2.4b

* Đọc và phân tích Method, Experiments, Conclusion.  
* Giải thích kiến trúc ReKT và FRU.  
* Vẽ sơ đồ hoạt động của mô hình.  
* Phân tích điểm mới so với các phương pháp cũ.  
* Phân tích dataset, baseline, metric và kết quả thực nghiệm.

**Thành viên 3 – Data Collection & Statistics**

3.1 – 3.2, 2.4c

* Tìm hiểu dữ liệu trong GitHub và các dataset gốc.  
* Thu thập, đọc và tiền xử lý dữ liệu.  
* Thống kê số mẫu, số cột, kiểu dữ liệu.  
* Phân tích min, max, mean, median.  
* Phân tích dữ liệu thiếu, ngoại lai, phân bố nhãn.

**Thành viên 4 – Data Visualization & Integration**  
3.3 \+ Tổng hợp

* Thiết kế histogram, boxplot, bar chart, line chart phù hợp.  
* Nhận xét và giải thích từng biểu đồ.  
* Kiểm tra tính hợp lý của kết quả thống kê.  
* Tổng hợp report và slide.  
* Kiểm tra tính thống nhất nội dung toàn bài.

