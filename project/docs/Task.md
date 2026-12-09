**Phân chia nhiệm vụ chi tiết** 

### **Thành viên 1 – Phân tích bài toán và nghiên cứu liên quan (2.1 – 2.2) (Vy)**

**Đọc:** Abstract, Introduction, Related Work (và phần mô tả baselines trong Experiments).

| Công việc  | Nội dung |
| :---- | :---- |
| 2.1 | Giải thích Knowledge Tracing là gì  |
| 2.1 | Phát biểu bài toán dạng hình thức: chuỗi tương tác → xác suất đúng ở bước tiếp theo  |
| 2.1 | Xác định Input (chuỗi (câu hỏi, concept, đúng/sai) theo thời gian) và Output (xác suất trả lời đúng câu kế tiếp)  |
| 2.1 | Phân biệt Concept-based KT và Question-based KT  |
| 2.1 | Tạo ví dụ minh hoạ một học sinh trả lời nhiều câu rồi dự đoán câu tiếp theo; nêu ý nghĩa ứng dụng (gợi ý bài tập, cá nhân hoá lộ trình học…)  **(Hình/bảng ví dụ)**  |
| 2.2 | Tìm hiểu BKT, DKT, DKVMN, LSTM/RNN, Transformer (attention), GNN (**Mỗi nhóm 3–5 dòng**) |
| 2.2 | So sánh ưu điểm, nhược điểm, hạn chế từng nhóm; chỉ rõ hạn chế mà paper muốn khắc phục  |
| 2.4a | Liệt kê 22 baseline models của paper và gom vào các nhóm đã phân tích ở 2.2 (**Bảng baseline theo nhóm**) |

**Thành viên 2 – Phân tích phương pháp ReKT và thực nghiệm (2.3 – 2.4)** (Minh)

**Đọc:** Method, Experiments, Conclusion.

| Công việc  | Nội dung |
| :---- | :---- |
| 2.3 | Nêu ý tưởng chính và động cơ của ReKT  |
| 2.3 | Giải thích 3 loại Knowledge State: Question (hiểu biết với từng câu hỏi), Concept (từng khái niệm), Domain (tổng thể) và cách ba loại phối hợp  |
| 2.3 | Giải thích kiến trúc FRU (các bước và vai trò từng thành phần)  |
| 2.3 | Vẽ sơ đồ tổng thể ReKT (luồng: input → biểu diễn → FRU → knowledge states → dự đoán)  |
| 2.3 | So sánh điểm mới với các mô hình ở 2.2 (đơn giản hơn ở đâu, nhìn bài toán khác ở đâu)  |
| 2.4b | Phân tích metric AUC, ACC (ý nghĩa, vì sao dùng cho KT)  |
| 2.4b | Phân tích bảng kết quả chính: ReKT so với baselines trên các dataset  |
| 2.4b | Phân tích Ablation Study và Conclusion của paper  |

**Ba thành phần quan trọng cần giải thích:**

* Question Knowledge State: Mức độ hiểu biết của học sinh đối với từng câu hỏi.  
* Concept Knowledge State: Mức độ hiểu biết đối với từng khái niệm.  
* Domain Knowledge State: Mức độ hiểu biết tổng thể của học sinh.

**Thành viên 3 – Thu thập và phân tích dữ liệu (3.1 – 3.2, 2.4c)** (Thiên)

| Công việc  | Nội dung |
| :---- | :---- |
| 2.4c | Tóm tắt 7 dataset trong paper: tên, nguồn, số học sinh/câu hỏi/concept/tương tác (theo bảng của paper); ghi chú việc lấy mẫu ngẫu nhiên 5.000 học sinh với ASSIST12, EdNet, Eedi do giới hạn tài nguyên  |
| 3.1 | Xác định nguồn gốc dữ liệu (dataset công khai nào, của ai, trang nào)  |
| 3.1 | Đọc load\_data.py, assist09\_data.py trong repo để hiểu cách tiền xử lý và cách chia train/test của tác giả  |
| 3.1 | Tải dataset đã chọn (xem mục 3), đọc bằng Pandas  |
| 3.1 | Xác định số dòng, số cột, kiểu dữ liệu, ý nghĩa từng thuộc tính  |
| 3.2 | Thống kê min, max, mean, median, std (đặc biệt: độ dài chuỗi tương tác/học sinh, số lần xuất hiện của câu hỏi/concept)  |
| 3.2 | Kiểm tra missing values và dữ liệu ngoại lai (nêu cách phát hiện, ví dụ IQR)  |
| 3.2 | Phân tích phân bố nhãn đúng/sai  |
| 3.2 | Phân tích độ dài chuỗi tương tác của học sinh (chuỗi ngắn/dài ra sao)  |

Thuộc tính cần tìm hiểu (ví dụ điển hình, không phải dataset nào cũng có đủ hoặc cùng tên cột): user\_id, question\_id, concept\_id, timestamp (hoặc thứ tự order\_id), correct / isCorrect.

Bàn giao cho Thành viên 4: file dữ liệu đã làm sạch (CSV/Parquet), file bảng thống kê, và danh sách cột đã xác nhận (kể cả có timestamp hay không).

**Thành viên 4 – Trực quan hóa dữ liệu và tổng hợp (3.3)** (Long)

| Công việc  | Nội dung |
| :---- | :---- |
| 3.3 | Histogram – phân bố số lần tương tác/học sinh  |
| 3.3 | Boxplot – phân bố độ dài chuỗi, chỉ ra học sinh bất thường  |
| 3.3 | Bar chart – số lượng và tỉ lệ đúng/sai  |
| 3.3 | Line chart – tỉ lệ đúng theo thời gian nếu có timestamp; nếu không có thì vẽ tỉ lệ đúng theo vị trí trong chuỗi (lượt thứ 1, 2, 3…)  |
| 3.3 | *(Tuỳ chọn)* Heatmap tương quan hoặc heatmap tỉ lệ đúng theo concept, chỉ khi có đủ thuộc tính số phù hợp  |
| 3.3 | Mỗi biểu đồ có tiêu đề, nhãn trục, đơn vị và ít nhất 2–3 câu nhận xét (xu hướng, ngoại lệ, ý nghĩa với KT)  |
| Tổng hợp | Kiểm tra tính hợp lý của số liệu Thành viên 3 (tổng đúng+sai \= số dòng, tỉ lệ cộng đủ 100%, số liệu khớp giữa bảng và hình)  |

## Phạm vi dữ liệu

* Paper dùng 7 dataset; không cần phân tích sâu cả 7\.  
* Chọn 1 dataset chính để phân tích đầy đủ 3.1–3.3. Gợi ý: ASSIST09, vì repo có sẵn assist09\_data.py và assist09\_utils.py nên dễ đối chiếu cách tiền xử lý của tác giả.  
* Có thể thêm 1 dataset thứ hai để so sánh nếu còn thời gian.  
* Các dataset còn lại chỉ có bảng tóm tắt ở 2.4c (số liệu lấy từ paper).  
* Với dataset lớn (ASSIST12, EdNet, Eedi): nếu tự tải thì áp dụng cách lấy mẫu 5.000 học sinh giống paper và ghi rõ trong report.

## Tiêu chí hoàn thành 

* Mỗi mục 2.1–3.3 có đoạn report và (với 2.x) slide tương ứng.  
* Số liệu lấy từ paper có ghi nguồn (bảng/mục); số liệu tự tính có thể chạy lại bằng script/notebook.  
* Mỗi biểu đồ có nhận xét; mỗi bảng có chú thích.  
* Thuật ngữ và ký hiệu thống nhất toàn bài; phân biệt rõ Concept-based và Question-based KT.  
* Không có chỗ phát biểu mọi dataset đều có cùng tên cột hoặc cùng cấu trúc.

