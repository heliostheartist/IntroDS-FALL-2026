# Khảo sát dataset trong `data/`

Tất cả dataset `.csv` trong thư mục `data/` được đọc trực tiếp bằng `pandas.read_csv()` (môi trường `/home/hthien/EduTech_Research/SIC26_CapstoneProject/.venv/bin/python`). Lưu ý: `ASSIST09.csv` sử dụng `encoding='latin1'`, các file còn lại sử dụng `utf-8`.

## Hướng dẫn đọc nhanh (dành cho bàn giao)

Báo cáo này khảo sát cấu trúc và chất lượng dữ liệu trước khi dùng cho mô hình Knowledge Tracing (KT). Mỗi dòng thường tương ứng với một bản ghi tương tác của học sinh; độ dài chuỗi của một học sinh là số bản ghi được gán cho học sinh đó. Hai file có hậu tố `sample_5000` chỉ là mẫu 5,000 dòng, vì vậy các thống kê của chúng mô tả mẫu đang có, không đại diện chắc chắn cho toàn bộ dataset gốc.

### Bản đồ các mục

| Mục | Nội dung | Cách dùng khi đọc |
| :--- | :--- | :--- |
| **Tổng quan** | Số dòng, số cột, đường dẫn và encoding của từng file | Dùng để nhận diện quy mô và cách đọc file; `ASSIST09` cần `latin1`, các file còn lại dùng `utf-8`. |
| **1–5. Mô tả từng dataset** | Danh sách cột, kiểu dữ liệu, số giá trị có mặt/duy nhất, ví dụ và ý nghĩa | Tra schema trước khi chọn cột cho mô hình. `Non-null` là số giá trị không thiếu; `nunique` là số giá trị khác nhau. Tên cột và cách ghi nhãn có thể khác nhau giữa các dataset. |
| **6. Thống kê mô tả** | Quy mô chuỗi theo học sinh, tần suất câu hỏi/kỹ năng và một số cột số | Đọc để hiểu mức điển hình và độ phân tán. `mean` là trung bình, `median` là trung vị, `std` là độ lệch chuẩn; mean lớn hơn median thường gợi ý một số giá trị lớn kéo trung bình lên. Dấu `—` nghĩa là không có cột phù hợp để tính. |
| **7. Missing values và outliers** | Giá trị thiếu, mã sentinel và điểm bất thường theo quy tắc IQR/kiểm tra miền | Đây là bước rà soát chất lượng, không phải kết luận rằng mọi giá trị bị gắn cờ đều là lỗi cần xóa. IQR đánh dấu giá trị xa phân bố; cần xem ghi chú và ý nghĩa cột trước khi xử lý. |
| **8. Phân bố `correct`** | Tỷ lệ đúng/sai toàn bộ và mức chính xác trung bình theo học sinh | Dùng để nhận biết mất cân bằng nhãn và khác biệt cách ghi nhận giữa dataset. `correct` có thể là điểm từng phần; EdNet-KT1 mẫu chưa có nhãn đúng/sai trong file này. |
| **9. Độ dài chuỗi tương tác** | Các phân vị và tỷ lệ học sinh/tương tác theo nhóm độ dài | Dùng để đánh giá chuỗi ngắn/dài và cân nhắc lọc hoặc chia đoạn khi tiền xử lý KT. Xem giải thích `HS / Tương tác` ngay dưới bảng phân nhóm. |

### Lưu ý khi so sánh

- Các dataset không nhất thiết dùng cùng định nghĩa cho một dòng tương tác, cùng cột học sinh/câu hỏi, hay cùng cách ghi nhãn. So sánh tỷ lệ giữa chúng cần tính đến khác biệt schema và cách thu thập.
- `ASSIST12_sample_5000` lấy 5,000 dòng đầu nên nhiều học sinh chỉ xuất hiện vài lần trong mẫu; không diễn giải các chuỗi ngắn đó thành hành vi thật của học sinh trong toàn bộ dataset.
- `EdNet-KT1_sample_5000` trong báo cáo gồm dữ liệu của 11 học sinh. Tỷ lệ theo học sinh vì thế rất nhạy với từng học sinh và không đại diện cho EdNet-KT1 nói chung.
- Outlier là cờ để điều tra thêm. Ví dụ `MCAS = -999` là mã thiếu đã biết; một thời lượng lớn hoặc chuỗi dài có thể là đặc điểm dữ liệu hợp lệ. Không nên tự động xóa chỉ dựa trên IQR.

## Tổng quan

| Dataset | Đường dẫn | Encoding | Số dòng | Số cột |
| :--- | :--- | :---: | :---: | :---: |
| `ASSIST09.csv` | `data/ASSIST09.csv` | `latin1` | 525,534 | 30 |
| `ASSIST15.csv` | `data/ASSIST15.csv` | `utf-8` | 708,631 | 4 |
| `ASSIST17.csv` | `data/ASSIST17.csv` | `utf-8` | 942,816 | 82 |
| `ASSIST12_sample_5000.csv` | `data/samples_5000/ASSIST12_sample_5000.csv` | `utf-8` | 5,000 | 35 |
| `EdNet-KT1_sample_5000.csv` | `data/samples_5000/EdNet-KT1_sample_5000.csv` | `utf-8` | 5,000 | 6 |

---

## 1. `ASSIST09.csv`

- **Số dòng:** 525,534 | **Số cột:** 30

| STT | Thuộc tính | Kiểu dữ liệu (`dtype`) | Non-null | `nunique` | Ví dụ | Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `order_id` | `int64` | 525,534 | 346,860 | `33022537, 33022709, 35450204` | ID thứ tự/log tương tác (xác định trình tự làm bài) |
| 2 | `assignment_id` | `int64` | 525,534 | 3,521 | `277618, 220674, 277453` | ID bài tập được giáo viên giao |
| 3 | `user_id` | `int64` | 525,534 | 4,217 | `64525, 70363, 70677` | ID học sinh |
| 4 | `assistment_id` | `int64` | 525,534 | 17,725 | `33139, 33150, 33159` | ID bài toán gốc (ASSISTment) |
| 5 | `problem_id` | `int64` | 525,534 | 26,688 | `51424, 51435, 51444` | ID câu hỏi/bước con cụ thể |
| 6 | `original` | `int64` | 525,534 | 2 | `1, 0` | `1`: câu hỏi chính, `0`: câu hỏi gợi ý/scaffolding |
| 7 | `correct` | `int64` | 525,534 | 2 | `1, 0` | Kết quả đúng/sai ở lần thử đầu (`1`: đúng, `0`: sai) |
| 8 | `attempt_count` | `int64` | 525,534 | 200 | `1, 2, 14` | Số lần thử trả lời câu hỏi |
| 9 | `ms_first_response` | `int64` | 525,534 | 87,721 | `32454, 4922, 25390` | Thời gian tới phản hồi đầu tiên (mili-giây) |
| 10 | `tutor_mode` | `str` | 525,534 | 2 | `tutor, test` | Chế độ hệ thống (`tutor` hoặc `test`) |
| 11 | `answer_type` | `str` | 525,534 | 5 | `algebra, fill_in_1, choose_1` | Định dạng câu trả lời |
| 12 | `sequence_id` | `int64` | 525,534 | 677 | `5948, 9879, 9875` | ID chuỗi/bộ câu hỏi (`problem set`) |
| 13 | `student_class_id` | `int64` | 525,534 | 250 | `13241, 11816, 12473` | ID lớp học của học sinh |
| 14 | `position` | `int64` | 525,534 | 283 | `126, 22, 246` | Vị trí bài tập trong `assignment` |
| 15 | `type` | `str` | 525,534 | 1 | `MasterySection` | Loại section của chuỗi bài tập |
| 16 | `base_sequence_id` | `int64` | 525,534 | 366 | `5948, 9879, 9875` | ID chuỗi câu hỏi gốc |
| 17 | `skill_id` | `float64` | 459,208 | 123 | `1.0, 2.0, 4.0` | ID kỹ năng/khái niệm (có giá trị null) |
| 18 | `skill_name` | `str` | 446,844 | 110 | `Box and Whisker, Circle Graph` | Tên kỹ năng/khái niệm |
| 19 | `teacher_id` | `int64` | 525,534 | 153 | `22763, 24116, 43007` | ID giáo viên |
| 20 | `school_id` | `int64` | 525,534 | 75 | `73, 76, 5402` | ID trường học |
| 21 | `hint_count` | `int64` | 525,534 | 9 | `0, 3, 2` | Số gợi ý học sinh đã dùng |
| 22 | `hint_total` | `int64` | 525,534 | 10 | `3, 4, 2` | Tổng số gợi ý có sẵn của câu hỏi |
| 23 | `overlap_time` | `int64` | 525,534 | 101,182 | `32454, 4922, 42000` | Tổng thời gian tương tác trên câu hỏi (mili-giây) |
| 24 | `template_id` | `int64` | 525,534 | 816 | `30799, 30059, 30060` | ID mẫu câu hỏi (sinh biến thể câu hỏi) |
| 25 | `answer_id` | `float64` | 48,678 | 8,313 | `158182.0, 158102.0` | ID đáp án được chọn (với câu trắc nghiệm) |
| 26 | `answer_text` | `str` | 430,750 | 17,231 | `26, 55, 88` | Nội dung câu trả lời học sinh nhập |
| 27 | `first_action` | `int64` | 525,534 | 3 | `0, 1, 2` | Hành động đầu tiên (`0`: trả lời, `1`: xin gợi ý, `2`: scaffolding) |
| 28 | `bottom_hint` | `float64` | 79,907 | 2 | `0.0, 1.0` | Cờ cho biết có xem gợi ý cuối cùng (đáp án) hay không |
| 29 | `opportunity` | `int64` | 525,534 | 3,585 | `1, 2, 3` | Số cơ hội/lần thực hành tích lũy trên kỹ năng |
| 30 | `opportunity_original` | `float64` | 449,220 | 3,585 | `1.0, 2.0, 3.0` | Số cơ hội tích lũy chỉ tính trên câu hỏi chính (`original=1`) |

---

## 2. `ASSIST15.csv`

- **Số dòng:** 708,631 | **Số cột:** 4

| STT | Thuộc tính | Kiểu dữ liệu (`dtype`) | Non-null | `nunique` | Ví dụ | Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `user_id` | `int64` | 708,631 | 19,917 | `50121, 50964, 52189` | ID học sinh |
| 2 | `log_id` | `int64` | 708,631 | 708,631 | `167478035, 167478043, 167478053` | ID duy nhất của bản ghi tương tác |
| 3 | `sequence_id` | `int64` | 708,631 | 100 | `7014, 7196, 37570` | ID bộ câu hỏi / kỹ năng |
| 4 | `correct` | `float64` | 708,631 | 11 | `0.0, 1.0, 0.666666667` | Độ chính xác (`0.0`, `1.0` và các giá trị trung gian khi chấm từng phần) |

---

## 3. `ASSIST17.csv`

- **Số dòng:** 942,816 | **Số cột:** 82

| STT | Thuộc tính | Kiểu dữ liệu (`dtype`) | Non-null | `nunique` | Ví dụ | Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `studentId` | `int64` | 942,816 | 1,709 | `8, 35, 39` | ID học sinh |
| 2 | `MiddleSchoolId` | `int64` | 942,816 | 4 | `2, 4, 1` | ID trường trung học cơ sở |
| 3 | `InferredGender` | `str` | 769,160 | 2 | `Male, Female` | Giới tính suy luận của học sinh |
| 4 | `SY ASSISTments Usage` | `str` | 942,816 | 2 | `2004-2005, 2005-2006` | Niên khóa sử dụng hệ thống ASSISTments |
| 5 | `AveKnow` | `float64` | 942,816 | 1,709 | `0.3524, 0.2552, 0.2817` | Mức độ hiểu biết trung bình ước lượng của học sinh |
| 6 | `AveCarelessness` | `float64` | 942,816 | 1,709 | `0.1833, 0.1588, 0.1522` | Mức độ bất cẩn (trượt câu dễ) trung bình của học sinh |
| 7 | `AveCorrect` | `float64` | 942,816 | 1,598 | `0.4839, 0.3797, 0.4545` | Tỷ lệ trả lời đúng trung bình của học sinh |
| 8 | `NumActions` | `int64` | 942,816 | 921 | `1056, 993, 418` | Tổng số hành động của học sinh |
| 9 | `AveResBored` | `float64` | 942,816 | 1,709 | `0.2084, 0.2228, 0.2747` | Mức độ chán nản trung bình (tái chuẩn hóa) |
| 10 | `AveResEngcon` | `float64` | 942,816 | 1,709 | `0.6791, 0.6501, 0.6281` | Mức độ tập trung/gắn kết trung bình (tái chuẩn hóa) |
| 11 | `AveResConf` | `float64` | 942,816 | 1,709 | `0.1159, 0.0700, 0.1164` | Mức độ bối rối/nhầm lẫn trung bình (tái chuẩn hóa) |
| 12 | `AveResFrust` | `float64` | 942,816 | 1,709 | `0.1124, 0.1643, 0.1438` | Mức độ thất vọng/nản lòng trung bình (tái chuẩn hóa) |
| 13 | `AveResOfftask` | `float64` | 942,816 | 1,709 | `0.1565, 0.1531, 0.2219` | Tỷ lệ hành vi xao nhãng trung bình (tái chuẩn hóa) |
| 14 | `AveResGaming` | `float64` | 942,816 | 1,709 | `0.1966, 0.2368, 0.0198` | Tỷ lệ hành vi đối phó/gaming system trung bình |
| 15 | `action_num` | `int64` | 942,816 | 942,816 | `9950, 9951, 9952` | Số thứ tự hành động (duy nhất cho từng dòng) |
| 16 | `skill` | `str` | 942,816 | 102 | `properties-of-geometric-figures` | Tên kỹ năng/khái niệm |
| 17 | `problemId` | `int64` | 942,816 | 3,162 | `1118, 1119, 1120` | ID câu hỏi |
| 18 | `problemType` | `str` | 942,816 | 16 | `textfieldquestion, radioquestion` | Loại câu hỏi |
| 19 | `assignmentId` | `int64` | 942,816 | 268 | `20405010, 20405169, 20405122` | ID bài tập được giao |
| 20 | `assistmentId` | `int64` | 942,816 | 2,286 | `104051118, 104051119` | ID bài toán gốc (ASSISTment) |
| 21 | `startTime` | `int64` | 942,816 | 665,163 | `1096470301, 1096470350` | Thời điểm bắt đầu hành động (Unix timestamp, giây) |
| 22 | `endTime` | `int64` | 942,816 | 663,889 | `1096470350, 1096470354` | Thời điểm kết thúc hành động (Unix timestamp, giây) |
| 23 | `timeTaken` | `float64` | 942,816 | 9,632 | `49.0, 4.0, 6.0` | Thời gian thực hiện hành động (giây) |
| 24 | `correct` | `int64` | 942,816 | 2 | `0, 1` | Kết quả đúng/sai (`1`: đúng, `0`: sai) |
| 25 | `original` | `int64` | 942,816 | 2 | `1, 0` | `1`: câu hỏi chính, `0`: câu hỏi phụ/scaffolding |
| 26 | `hint` | `int64` | 942,816 | 2 | `1, 0` | Cờ có yêu cầu gợi ý trong hành động này hay không |
| 27 | `hintCount` | `int64` | 942,816 | 57 | `1, 0, 2` | Số gợi ý đã dùng trên câu hỏi |
| 28 | `hintTotal` | `int64` | 942,816 | 41 | `1, 0, 2` | Tổng số gợi ý có sẵn của câu hỏi |
| 29 | `scaffold` | `int64` | 942,816 | 2 | `0, 1` | Cờ cho biết đây có phải bước scaffolding hay không |
| 30 | `bottomHint` | `int64` | 942,816 | 2 | `0, 1` | Cờ cho biết có dùng tới gợi ý cuối cùng hay không |
| 31 | `attemptCount` | `int64` | 942,816 | 91 | `1, 2, 3` | Số lần thử trả lời trên câu hỏi |
| 32 | `frIsHelpRequest` | `int64` | 942,816 | 2 | `1, 0` | Hành động đầu tiên là xin trợ giúp (`1`) hay không (`0`) |
| 33 | `frPast5HelpRequest` | `int64` | 942,816 | 6 | `0, 1, 2` | Số lần xin trợ giúp trong 5 hành động trước đó |
| 34 | `frPast8HelpRequest` | `int64` | 942,816 | 9 | `0, 1, 2` | Số lần xin trợ giúp trong 8 hành động trước đó |
| 35 | `stlHintUsed` | `int64` | 942,816 | 2 | `0, 1` | Cờ có sử dụng gợi ý thứ hai tới cuối hay không |
| 36 | `past8BottomOut` | `int64` | 942,816 | 9 | `0, 1, 2` | Số lần xem tới gợi ý cuối (bottom-out) trong 8 hành động trước |
| 37 | `totalFrPercentPastWrong` | `float64` | 942,816 | 1,717 | `0.0, 1.0, 0.5` | Tỷ lệ phần trăm trả lời sai ở lần đầu trong quá khứ |
| 38 | `totalFrPastWrongCount` | `int64` | 942,816 | 74 | `0, 1, 2` | Tổng số lần trả lời sai ở lần đầu trong quá khứ |
| 39 | `frPast5WrongCount` | `int64` | 942,816 | 6 | `0, 1, 2` | Số lần sai ở lần đầu trong 5 hành động trước |
| 40 | `frPast8WrongCount` | `int64` | 942,816 | 9 | `0, 1, 2` | Số lần sai ở lần đầu trong 8 hành động trước |
| 41 | `totalFrTimeOnSkill` | `float64` | 942,816 | 9,251 | `0.0, 49.0, 6.0` | Tổng thời gian tích lũy trên kỹ năng (tính theo lần đầu) |
| 42 | `timeSinceSkill` | `float64` | 942,816 | 52,844 | `0.0, 40.0, 36.0` | Thời gian trôi qua kể từ lần gần nhất làm kỹ năng này |
| 43 | `frWorkingInSchool` | `int64` | 942,816 | 2 | `1, 0` | Cờ làm bài trong giờ học ở trường (`1`) hay ngoài giờ (`0`) |
| 44 | `totalFrAttempted` | `int64` | 942,816 | 1,379 | `0, 1, 2` | Tổng số câu đã thử (tính lần đầu) |
| 45 | `totalFrSkillOpportunities` | `int64` | 942,816 | 222 | `0, 1, 2` | Tổng số cơ hội thực hành trên kỹ năng hiện tại |
| 46 | `responseIsFillIn` | `int64` | 942,816 | 2 | `0, 1` | Cờ câu trả lời dạng điền khuyết/nhập liệu |
| 47 | `responseIsChosen` | `int64` | 942,816 | 1 | `0` | Cờ câu trả lời dạng chọn đáp án |
| 48 | `endsWithScaffolding` | `int64` | 942,816 | 2 | `0, 1` | Cờ câu kết thúc bằng bước scaffolding |
| 49 | `endsWithAutoScaffolding` | `int64` | 942,816 | 2 | `0, 1` | Cờ câu kết thúc bằng auto-scaffolding |
| 50 | `frTimeTakenOnScaffolding` | `float64` | 942,816 | 3,511 | `0.0, 4.0, 6.0` | Thời gian làm trên bước scaffolding |
| 51 | `frTotalSkillOpportunitiesScaffolding` | `int64` | 942,816 | 106 | `0, 1, 2` | Tổng số cơ hội trên kỹ năng ở các bước scaffolding |
| 52 | `totalFrSkillOpportunitiesByScaffolding` | `float64` | 942,816 | 1,462 | `0.0, 1.0, 2.0` | Tỷ lệ/chỉ số cơ hội kỹ năng theo scaffolding |
| 53 | `frIsHelpRequestScaffolding` | `int64` | 942,816 | 2 | `0, 1` | Cờ xin trợ giúp trong bước scaffolding |
| 54 | `timeGreater5Secprev2wrong` | `int64` | 942,816 | 2 | `0, 1` | Thời gian > 5 giây sau 2 lần sai trước đó |
| 55 | `sumRight` | `int64` | 942,816 | 963 | `0, 1, 2` | Tổng số câu trả lời đúng tích lũy |
| 56 | `helpAccessUnder2Sec` | `int64` | 942,816 | 2 | `0, 1` | Cờ xin gợi ý rất nhanh (< 2 giây) |
| 57 | `timeGreater10SecAndNextActionRight` | `int64` | 942,816 | 2 | `0, 1` | Thời gian > 10 giây và hành động kế tiếp đúng |
| 58 | `consecutiveErrorsInRow` | `int64` | 942,816 | 57 | `0, 1, 2` | Số lần trả lời sai liên tiếp |
| 59 | `sumTime3SDWhen3RowRight` | `float64` | 942,731 | 86,477 | `0.0, -0.0585, -1.7871` | Tổng thời gian chuẩn hóa (Z-score) khi đúng 3 lần liên tiếp |
| 60 | `sumTimePerSkill` | `float64` | 942,816 | 57,028 | `49.0, 53.0, 6.0` | Tổng thời gian tích lũy cho mỗi kỹ năng |
| 61 | `totalTimeByPercentCorrectForskill` | `float64` | 942,816 | 378,746 | `0.0, 106.0, 78.0` | Tổng thời gian chia cho tỷ lệ đúng trên kỹ năng |
| 62 | `Prev5count` | `int64` | 942,816 | 6 | `0, 1, 2` | Số hành động đúng/liên quan trong 5 hành động trước |
| 63 | `timeOver80` | `int64` | 942,816 | 2 | `0, 1` | Cờ thời gian thực hiện vượt quá 80 giây |
| 64 | `manywrong` | `int64` | 942,816 | 2 | `0, 1` | Cờ có nhiều lần trả lời sai |
| 65 | `confidence(BORED)` | `float64` | 942,816 | 3 | `0.5979, 0.3557, 0.6810` | Độ tin cậy mô hình dự đoán trạng thái chán nản |
| 66 | `confidence(CONCENTRATING)` | `float64` | 942,816 | 46,575 | `0.2343, 0.9926, 0.6171` | Độ tin cậy mô hình dự đoán trạng thái tập trung |
| 67 | `confidence(CONFUSED)` | `float64` | 942,816 | 13 | `0.0, 0.9375, 0.3782` | Độ tin cậy mô hình dự đoán trạng thái bối rối |
| 68 | `confidence(FRUSTRATED)` | `float64` | 942,816 | 15 | `0.0, 1.0, 0.0915` | Độ tin cậy mô hình dự đoán trạng thái thất vọng |
| 69 | `confidence(OFF TASK)` | `float64` | 942,816 | 19 | `0.8387, 0.6, 0.2041` | Độ tin cậy mô hình dự đoán hành vi xao nhãng |
| 70 | `confidence(GAMING)` | `float64` | 942,816 | 5,736 | `0.0085, 0.0478, 0.3440` | Độ tin cậy mô hình dự đoán hành vi đối phó (gaming) |
| 71 | `RES_BORED` | `float64` | 942,816 | 4 | `0.3764, 0.1560, 0.5053` | Giá trị tái chuẩn hóa trạng thái chán nản |
| 72 | `RES_CONCENTRATING` | `float64` | 942,816 | 48,944 | `0.3203, 0.9951, 0.7445` | Giá trị tái chuẩn hóa trạng thái tập trung |
| 73 | `RES_CONFUSED` | `float64` | 942,816 | 16 | `0.0, 0.8875, 0.0608` | Giá trị tái chuẩn hóa trạng thái bối rối |
| 74 | `RES_FRUSTRATED` | `float64` | 942,816 | 19 | `0.0, 1.0, 0.0096` | Giá trị tái chuẩn hóa trạng thái thất vọng |
| 75 | `RES_OFFTASK` | `float64` | 942,816 | 24 | `0.7856, 0.4683, 0.1084` | Giá trị tái chuẩn hóa hành vi xao nhãng |
| 76 | `RES_GAMING` | `float64` | 942,816 | 6,304 | `0.0003, 0.0015, 0.0107` | Giá trị tái chuẩn hóa hành vi đối phó (gaming) |
| 77 | `Ln-1` | `str` | 942,816 | 109,083 | `0.13, 0.0612, 0.116` | Xác suất BKT nắm vững kỹ năng trước hành động |
| 78 | `Ln` | `str` | 942,816 | 120,112 | `0.0612, 0.2135, 0.0333` | Xác suất BKT nắm vững kỹ năng sau hành động |
| 79 | `MCAS` | `int64` | 942,816 | 52 | `45, 34, 21` | Điểm thi chuẩn hóa bang Massachusetts (MCAS) |
| 80 | `Enrolled` | `int64` | 942,816 | 2 | `0, 1` | Cờ ghi danh vào đại học |
| 81 | `Selective` | `int64` | 942,816 | 2 | `0, 1` | Cờ trường đại học có tính chọn lọc cao |
| 82 | `isSTEM` | `float64` | 316,974 | 2 | `0.0, 1.0` | Nhãn học sinh theo học ngành STEM sau này (có nhiều null) |

---

## 4. `ASSIST12_sample_5000.csv`

- **Số dòng:** 5,000 | **Số cột:** 35 (mẫu 5,000 bản ghi đầu từ ASSISTments 2012–2013)

| STT | Thuộc tính | Kiểu dữ liệu (`dtype`) | Non-null | `nunique` | Ví dụ | Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `problem_log_id` | `int64` | 5,000 | 5,000 | `137792159, 138083797` | ID duy nhất của bản ghi log tương tác |
| 2 | `skill` | `str` | 2,232 | 146 | `Rounding, Proportion` | Tên kỹ năng/khái niệm |
| 3 | `problem_id` | `int64` | 5,000 | 4,572 | `557460, 365981, 426415` | ID câu hỏi |
| 4 | `user_id` | `int64` | 5,000 | 3,068 | `61394, 76592, 77966` | ID học sinh |
| 5 | `assignment_id` | `int64` | 5,000 | 3,321 | `565736, 573819, 734130` | ID bài tập được giao |
| 6 | `assistment_id` | `int64` | 5,000 | 4,407 | `341511, 204043, 247525` | ID bài toán gốc (ASSISTment) |
| 7 | `start_time` | `str` | 5,000 | 5,000 | `2012-09-28 15:11:27` | Thời điểm bắt đầu tương tác |
| 8 | `end_time` | `str` | 5,000 | 5,000 | `2012-09-28 15:11:36.856` | Thời điểm kết thúc tương tác |
| 9 | `problem_type` | `str` | 5,000 | 6 | `choose_1, algebra, fill_in_1` | Loại/định dạng câu hỏi |
| 10 | `original` | `int64` | 5,000 | 2 | `1, 0` | `1`: câu hỏi chính, `0`: câu hỏi gợi ý/scaffolding |
| 11 | `correct` | `float64` | 5,000 | 4 | `1.0, 0.0, 0.25` | Độ chính xác (`0.0`, `1.0` hoặc điểm từng phần như `0.25`) |
| 12 | `bottom_hint` | `float64` | 4,981 | 2 | `0.0, 1.0` | Cờ cho biết có xem gợi ý cuối cùng hay không |
| 13 | `hint_count` | `int64` | 5,000 | 8 | `0, 4, 3` | Số gợi ý đã dùng |
| 14 | `actions` | `str` | 5,000 | 5,000 | `YAML log (start -> answer -> end)` | Chuỗi log YAML chi tiết từng thao tác trong phiên |
| 15 | `attempt_count` | `int64` | 5,000 | 16 | `1, 2, 13` | Số lần thử trả lời |
| 16 | `ms_first_response` | `int64` | 5,000 | 4,802 | `9852, 21175, 8645` | Thời gian tới phản hồi đầu tiên (mili-giây) |
| 17 | `tutor_mode` | `str` | 5,000 | 2 | `tutor, test` | Chế độ hệ thống (`tutor` hoặc `test`) |
| 18 | `sequence_id` | `int64` | 5,000 | 2,165 | `55482, 34221, 39601` | ID chuỗi/bộ câu hỏi |
| 19 | `student_class_id` | `int64` | 5,000 | 474 | `23643, 22967, 26303` | ID lớp học |
| 20 | `position` | `int64` | 5,000 | 409 | `4, 5, 58` | Vị trí bài tập trong `assignment` |
| 21 | `type` | `str` | 5,000 | 6 | `LinearSection, MasterySection` | Loại section của chuỗi bài tập |
| 22 | `base_sequence_id` | `int64` | 5,000 | 2,008 | `55482, 34221, 39601` | ID chuỗi câu hỏi gốc |
| 23 | `skill_id` | `float64` | 2,279 | 163 | `54.0, 279.0, 79.0` | ID kỹ năng/khái niệm |
| 24 | `teacher_id` | `int64` | 5,000 | 213 | `53472, 47424, 152676` | ID giáo viên |
| 25 | `school_id` | `int64` | 5,000 | 100 | `5048, 7561, 4986` | ID trường học |
| 26 | `overlap_time` | `int64` | 5,000 | 4,802 | `9852, 21175, 8645` | Tổng thời gian tương tác (mili-giây) |
| 27 | `template_id` | `int64` | 5,000 | 3,330 | `341511, 204043, 247525` | ID mẫu câu hỏi |
| 28 | `answer_id` | `float64` | 3 | 3 | `57641.0, 495318.0` | ID đáp án được chọn (với câu trắc nghiệm) |
| 29 | `answer_text` | `str` | 4,813 | 2,252 | `she, 74.29, 00` | Nội dung câu trả lời học sinh nhập |
| 30 | `first_action` | `int64` | 5,000 | 3 | `0, 1, 2` | Hành động đầu tiên (`0`: trả lời, `1`: xin gợi ý, `2`: scaffolding) |
| 31 | `problemlogid` | `int64` | 5,000 | 5,000 | `137792159, 138083797` | ID log tương tác (trùng khớp với `problem_log_id`) |
| 32 | `Average_confidence(FRUSTRATED)` | `float64` | 5,000 | 46 | `0.361323, 0.775, 0.805195` | Độ tin cậy trung bình trạng thái thất vọng |
| 33 | `Average_confidence(CONFUSED)` | `float64` | 5,000 | 70 | `0.0, 0.455883, 0.96875` | Độ tin cậy trung bình trạng thái bối rối |
| 34 | `Average_confidence(CONCENTRATING)` | `float64` | 5,000 | 32 | `0.336529, 0.766925` | Độ tin cậy trung bình trạng thái tập trung |
| 35 | `Average_confidence(BORED)` | `float64` | 5,000 | 202 | `0.0, 0.442968, 0.912281` | Độ tin cậy trung bình trạng thái chán nản |

---

## 5. `EdNet-KT1_sample_5000.csv`

- **Số dòng:** 5,000 | **Số cột:** 6 (mẫu 5,000 tương tác đầu từ tập EdNet-KT1; bộ gốc có **784,309** file học sinh theo `EdNet-KT_README.md`)

| STT | Thuộc tính | Kiểu dữ liệu (`dtype`) | Non-null | `nunique` | Ví dụ | Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `user_id` | `str` | 5,000 | 11 | `u1, u10, u100` | ID học sinh (lấy từ tên file `u<id>.csv` của EdNet) |
| 2 | `timestamp` | `int64` | 5,000 | 4,985 | `1565096190868, 1565096221062` | Thời điểm trả lời câu hỏi (Unix timestamp, mili-giây) |
| 3 | `solving_id` | `int64` | 5,000 | 1,016 | `1, 2, 3` | ID phiên làm một bundle câu hỏi |
| 4 | `question_id` | `str` | 5,000 | 3,260 | `q5012, q4706, q4366` | ID câu hỏi EdNet |
| 5 | `user_answer` | `str` | 4,993 | 4 | `b, c, a` | Phương án học sinh chọn (`a`, `b`, `c`, `d`) |
| 6 | `elapsed_time` | `int64` | 5,000 | 385 | `38000, 24000, 68000` | Thời gian làm câu hỏi (mili-giây) |


---

## 6. Thống kê mô tả (`min`, `max`, `mean`, `median`, `std`)

### 6.1. Độ dài chuỗi tương tác theo học sinh

| Dataset | Cột định danh học sinh | Số học sinh (`count`) | `min` | `max` | `mean` | `median` | `std` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASSIST09.csv` | `user_id` | 4,217 | 1 | 8,214 | 124.62 | 27.0 | 307.59 |
| `ASSIST15.csv` | `user_id` | 19,917 | 1 | 632 | 35.58 | 21.0 | 42.25 |
| `ASSIST17.csv` | `studentId` | 1,709 | 2 | 3,057 | 551.68 | 441.0 | 419.08 |
| `ASSIST12_sample_5000.csv` | `user_id` | 3,068 | 1 | 10 | 1.63 | 1.0 | 1.11 |
| `EdNet-KT1_sample_5000.csv` | `user_id` | 11 | 1 | 1,632 | 454.55 | 33.0 | 632.96 |

### 6.2. Số lần xuất hiện của câu hỏi (Question)

| Dataset | Cột câu hỏi | Số câu hỏi (`count`) | `min` | `max` | `mean` | `median` | `std` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASSIST09.csv` | `problem_id` | 26,688 | 1 | 757 | 19.69 | 8.0 | 41.13 |
| `ASSIST15.csv` | *(không có cột câu hỏi riêng)* | — | — | — | — | — | — |
| `ASSIST17.csv` | `problemId` | 3,162 | 1 | 4,948 | 298.17 | 187.0 | 398.83 |
| `ASSIST12_sample_5000.csv` | `problem_id` | 4,572 | 1 | 5 | 1.09 | 1.0 | 0.33 |
| `EdNet-KT1_sample_5000.csv` | `question_id` | 3,260 | 1 | 7 | 1.53 | 1.0 | 0.89 |

### 6.3. Số lần xuất hiện của khái niệm / kỹ năng (Concept / Skill)

| Dataset | Cột kỹ năng/concept | Số concept (`count`) | `min` | `max` | `mean` | `median` | `std` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASSIST09.csv` | `skill_id` | 123 | 1 | 24,253 | 3,733.40 | 1,706.0 | 5,146.92 |
| `ASSIST09.csv` | `skill_name` | 110 | 5 | 24,253 | 4,062.22 | 1,831.5 | 5,339.07 |
| `ASSIST15.csv` | `sequence_id` | 100 | 268 | 22,115 | 7,086.31 | 6,522.5 | 4,585.35 |
| `ASSIST17.csv` | `skill` | 102 | 2 | 78,103 | 9,243.29 | 4,765.0 | 12,960.81 |
| `ASSIST12_sample_5000.csv` | `skill_id` | 163 | 1 | 158 | 13.98 | 7.0 | 21.42 |
| `ASSIST12_sample_5000.csv` | `skill` | 146 | 1 | 158 | 15.29 | 8.0 | 22.26 |
| `EdNet-KT1_sample_5000.csv` | *(không có cột skill trong KT1)* | — | — | — | — | — | — |

### 6.4. Thống kê các thuộc tính số tiêu biểu

#### `ASSIST09.csv`
| Thuộc tính | `min` | `max` | `mean` | `median` | `std` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `correct` | 0 | 1 | 0.6795 | 1.0000 | 0.4667 |
| `original` | 0 | 1 | 0.8548 | 1.0000 | 0.3523 |
| `attempt_count` | 0 | 3,824 | 1.5025 | 1.0000 | 10.5796 |
| `ms_first_response` | -7,760,000 | 84,080,000 | 47,992.1663 | 20,791.0000 | 318,698.2810 |
| `hint_count` | 0 | 10 | 0.4409 | 0.0000 | 1.1266 |
| `hint_total` | 0 | 10 | 2.3431 | 3.0000 | 1.6472 |
| `overlap_time` | -7,760,000 | 84,080,000 | 59,588.7259 | 25,735.0000 | 342,412.8887 |
| `first_action` | 0 | 2 | 0.1043 | 0.0000 | 0.3556 |
| `bottom_hint` | 0 | 1 | 0.7510 | 1.0000 | 0.4324 |
| `opportunity` | 1 | 3,585 | 79.0173 | 12.0000 | 271.3796 |
| `opportunity_original` | 1 | 3,585 | 79.2675 | 10.0000 | 281.5349 |

#### `ASSIST15.csv`
| Thuộc tính | `min` | `max` | `mean` | `median` | `std` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `correct` | 0 | 1 | 0.7255 | 1.0000 | 0.4375 |

#### `ASSIST17.csv`
| Thuộc tính | `min` | `max` | `mean` | `median` | `std` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `correct` | 0 | 1 | 0.3727 | 0.0000 | 0.4835 |
| `original` | 0 | 1 | 0.2642 | 0.0000 | 0.4409 |
| `timeTaken` | 0 | 9,999 | 29.7479 | 11.0000 | 72.0198 |
| `attemptCount` | 1 | 91 | 2.6736 | 2.0000 | 2.9298 |
| `hint` | 0 | 1 | 0.3310 | 0.0000 | 0.4706 |
| `hintCount` | 0 | 56 | 1.2185 | 0.0000 | 1.9807 |
| `hintTotal` | 0 | 56 | 1.9540 | 1.0000 | 2.9292 |
| `scaffold` | 0 | 1 | 0.3857 | 0.0000 | 0.4868 |
| `bottomHint` | 0 | 1 | 0.0628 | 0.0000 | 0.2426 |
| `AveKnow` | 0.0281 | 0.7525 | 0.1952 | 0.1593 | 0.1165 |
| `AveCarelessness` | 0.0078 | 0.4306 | 0.1094 | 0.0945 | 0.0600 |
| `AveCorrect` | 0 | 0.9330 | 0.3727 | 0.3456 | 0.1074 |
| `NumActions` | 2 | 3,057 | 869.8506 | 754.0000 | 530.2107 |
| `totalFrTimeOnSkill` | 0 | 11,660 | 376.2134 | 140.0000 | 689.3029 |
| `timeSinceSkill` | -9,928,000 | 48,400,000 | 485,080.2278 | 0.0000 | 2,075,598.7074 |
| `consecutiveErrorsInRow` | 0 | 56 | 0.1553 | 0.0000 | 0.8857 |
| `sumRight` | 0 | 962 | 145.9821 | 113.0000 | 124.3425 |
| `MCAS` | -999 | 54 | -95.9823 | 23.0000 | 332.8276 |
| `isSTEM` | 0 | 1 | 0.2042 | 0.0000 | 0.4031 |

#### `ASSIST12_sample_5000.csv`
| Thuộc tính | `min` | `max` | `mean` | `median` | `std` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `correct` | 0 | 1 | 0.7059 | 1.0000 | 0.4555 |
| `original` | 0 | 1 | 0.9376 | 1.0000 | 0.2419 |
| `attempt_count` | 0 | 26 | 1.2678 | 1.0000 | 0.9530 |
| `ms_first_response` | 713 | 592,400 | 46,757.9258 | 20,978.5000 | 71,856.4763 |
| `hint_count` | 0 | 7 | 0.2434 | 0.0000 | 0.8253 |
| `bottom_hint` | 0 | 1 | 0.0954 | 0.0000 | 0.2937 |
| `overlap_time` | 713 | 751,900 | 46,960.8100 | 20,983.5000 | 72,602.6372 |
| `first_action` | 0 | 2 | 0.0440 | 0.0000 | 0.2334 |
| `Average_confidence(FRUSTRATED)` | 0.3613 | 0.8671 | 0.3897 | 0.3613 | 0.1042 |
| `Average_confidence(CONFUSED)` | 0 | 1 | 0.0480 | 0.0000 | 0.2004 |
| `Average_confidence(CONCENTRATING)` | 0.1707 | 0.7669 | 0.7115 | 0.7669 | 0.1445 |
| `Average_confidence(BORED)` | 0 | 1 | 0.2435 | 0.1739 | 0.2858 |

#### `EdNet-KT1_sample_5000.csv`
| Thuộc tính | `min` | `max` | `mean` | `median` | `std` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `solving_id` | 1 | 1,016 | 419.0026 | 386.0000 | 282.4263 |
| `elapsed_time` | 666 | 1,200,000 | 35,146.3828 | 26,000.0000 | 35,432.2135 |


---

## 7. Kiểm tra Missing Values và Dữ liệu ngoại lai (Outliers)

### 7.1. Phương pháp phát hiện

1. **Missing values:**
  - **Explicit missing (`NaN` / `None`):** Kiểm tra bằng `df.isna().sum()` và tính tỷ lệ `%` trên tổng số dòng.
  - **Implicit / Sentinel missing:** Kiểm tra các giá trị đặc biệt do hệ thống ghi nhận thay cho giá trị thiếu (ví dụ `MCAS = -999` trong `ASSIST17.csv`).
2. **Dữ liệu ngoại lai (Outliers):**
  - **Phương pháp IQR (Interquartile Range):**
    - Tính tứ phân vị $Q_1$ (25%), $Q_3$ (75%) và $\text{IQR} = Q_3 - Q_1$.
    - Ngưỡng dưới: $\text{Lower} = Q_1 - 1.5 \times \text{IQR}$; Ngưỡng trên: $\text{Upper} = Q_3 + 1.5 \times \text{IQR}$.
    - Các giá trị nằm ngoài $[\text{Lower}, \text{Upper}]$ được gắn nhãn ngoại lai. *(Lưu ý: Với các cột có độ tập trung cao tại một giá trị như `attempt_count` hoặc `hint_count` khi $Q_1 = Q_3 \Rightarrow \text{IQR} = 0$, mọi giá trị khác $Q_1$ đều bị IQR xem là ngoại lai).*
  - **Kiểm tra logic miền dữ liệu (Domain/Sanity check):**
    - Phát hiện thời gian âm (`ms_first_response < 0`, `overlap_time < 0`, `timeSinceSkill < 0`), giá trị giới hạn cứng (`timeTaken == 9999`), hoặc `attempt_count == 0`.

---

### 7.2. Tổng hợp Missing Values

| Dataset | Cột bị thiếu | Số dòng thiếu | Tổng dòng | Tỷ lệ thiếu (%) | Ghi chú |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `ASSIST09.csv` | `skill_id` | 66,326 | 525,534 | 12.62% | Câu hỏi chưa gắn kỹ năng |
| `ASSIST09.csv` | `skill_name` | 78,690 | 525,534 | 14.97% | Nhiều hơn `skill_id` |
| `ASSIST09.csv` | `answer_id` | 476,856 | 525,534 | 90.74% | Chỉ có ở câu trắc nghiệm |
| `ASSIST09.csv` | `answer_text` | 94,784 | 525,534 | 18.04% | — |
| `ASSIST09.csv` | `bottom_hint` | 445,627 | 525,534 | 84.80% | Chỉ ghi nhận khi có dùng hint |
| `ASSIST09.csv` | `opportunity_original` | 76,314 | 525,534 | 14.52% | Null ở câu scaffolding hoặc chưa gắn skill |
| `ASSIST15.csv` | *(không có)* | 0 | 708,631 | 0.00% | Đầy đủ 100% |
| `ASSIST17.csv` | `InferredGender` | 173,656 | 942,816 | 18.42% | Không suy luận được giới tính |
| `ASSIST17.csv` | `sumTime3SDWhen3RowRight` | 85 | 942,816 | 0.01% | — |
| `ASSIST17.csv` | `isSTEM` | 625,842 | 942,816 | 66.38% | Chưa có nhãn theo dõi đại học/ngành |
| `ASSIST17.csv` | `MCAS` *(sentinel `-999`)* | 112,649 | 942,816 | 11.95% | Giá trị `-999` đại diện cho thiếu điểm thi |
| `ASSIST12_sample_5000.csv` | `skill` | 2,768 | 5,000 | 55.36% | — |
| `ASSIST12_sample_5000.csv` | `skill_id` | 2,721 | 5,000 | 54.42% | — |
| `ASSIST12_sample_5000.csv` | `bottom_hint` | 19 | 5,000 | 0.38% | — |
| `ASSIST12_sample_5000.csv` | `answer_id` | 4,997 | 5,000 | 99.94% | — |
| `ASSIST12_sample_5000.csv` | `answer_text` | 187 | 5,000 | 3.74% | — |
| `EdNet-KT1_sample_5000.csv` | `user_answer` | 7 | 5,000 | 0.14% | Học sinh bỏ qua không chọn đáp án |

---

### 7.3. Kết quả phát hiện Outliers theo IQR ($1.5 \times \text{IQR}$)

#### `ASSIST09.csv`
| Đối tượng / Thuộc tính | $Q_1$ | $Q_3$ | $\text{IQR}$ | Ngưỡng IQR $[\text{Low}, \text{High}]$ | Số ngoại lai | Tỷ lệ (%) | Ngoại lai bất thường (logic) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Độ dài chuỗi / học sinh | 10.00 | 95.00 | 85.00 | $[-117.50, 222.50]$ | 544 | 12.90% | Toàn bộ là `high` (tối đa 8,214) |
| Tần suất `problem_id` | 3.00 | 19.00 | 16.00 | $[-21.00, 43.00]$ | 2,708 | 10.15% | Toàn bộ là `high` (tối đa 757) |
| Tần suất `skill_id` | 395.00 | 5,205.00 | 4,810.00 | $[-6820.00, 12420.00]$ | 9 | 7.32% | Toàn bộ là `high` (tối đa 24,253) |
| `attempt_count` | 1.00 | 1.00 | 0.00 | $[1.00, 1.00]$ | 121,720 | 23.16% | 22,153 dòng có `attempt_count == 0` |
| `ms_first_response` | 7,687.00 | 50,000.00 | 42,313.00 | $[-55782.50, 113469.50]$ | 43,901 | 8.35% | 8 dòng âm (`< 0`), 43,897 dòng quá lớn |
| `hint_count` | 0.00 | 0.00 | 0.00 | $[0.00, 0.00]$ | 79,903 | 15.20% | `IQR = 0` (có dùng gợi ý) |
| `overlap_time` | 9,904.00 | 62,323.00 | 52,419.00 | $[-68724.50, 140951.50]$ | 44,526 | 8.47% | 11 dòng âm (`< 0`), 44,520 dòng quá lớn |
| `opportunity` | 4.00 | 46.00 | 42.00 | $[-59.00, 109.00]$ | 69,908 | 13.30% | Toàn bộ là `high` (tối đa 3,585) |

#### `ASSIST15.csv`
| Đối tượng / Thuộc tính | $Q_1$ | $Q_3$ | $\text{IQR}$ | Ngưỡng IQR $[\text{Low}, \text{High}]$ | Số ngoại lai | Tỷ lệ (%) | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Độ dài chuỗi / học sinh | 9.00 | 46.00 | 37.00 | $[-46.50, 101.50]$ | 1,394 | 7.00% | Toàn bộ là `high` (tối đa 632) |
| Tần suất `sequence_id` | 3,194.00 | 9,858.00 | 6,664.00 | $[-6802.00, 19854.00]$ | 1 | 1.00% | 1 bộ câu hỏi xuất hiện 22,115 lần |
| `correct` | 0.00 | 1.00 | 1.00 | $[-1.50, 2.50]$ | 0 | 0.00% | Không có ngoại lai |

#### `ASSIST17.csv`
| Đối tượng / Thuộc tính | $Q_1$ | $Q_3$ | $\text{IQR}$ | Ngưỡng IQR $[\text{Low}, \text{High}]$ | Số ngoại lai | Tỷ lệ (%) | Ngoại lai bất thường (logic) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Độ dài chuỗi / học sinh | 238.00 | 739.00 | 501.00 | $[-513.50, 1490.50]$ | 62 | 3.63% | Toàn bộ là `high` (tối đa 3,057) |
| Tần suất `problemId` | 15.00 | 420.75 | 405.75 | $[-593.62, 1029.38]$ | 158 | 5.00% | Toàn bộ là `high` (tối đa 4,948) |
| Tần suất `skill` | 1,034.00 | 13,554.50 | 12,520.50 | $[-17746.75, 32335.25]$ | 5 | 4.90% | Toàn bộ là `high` (tối đa 78,103) |
| `timeTaken` | 5.00 | 30.00 | 25.00 | $[-32.50, 67.50]$ | 97,110 | 10.30% | Có 9 dòng chạm ngưỡng `9999` giây |
| `attemptCount` | 1.00 | 3.00 | 2.00 | $[-2.00, 6.00]$ | 59,810 | 6.34% | Tối đa 91 lần thử |
| `hintCount` | 0.00 | 2.00 | 2.00 | $[-3.00, 5.00]$ | 26,222 | 2.78% | Tối đa 56 lần xin gợi ý |
| `NumActions` | 478.00 | 1,151.00 | 673.00 | $[-531.50, 2160.50]$ | 24,567 | 2.61% | Toàn bộ là `high` |
| `totalFrTimeOnSkill` | 37.00 | 396.00 | 359.00 | $[-501.50, 934.50]$ | 96,779 | 10.26% | Toàn bộ là `high` |
| `timeSinceSkill` | 0.00 | 8.00 | 8.00 | $[-12.00, 20.00]$ | 233,501 | 24.77% | 18,109 dòng có giá trị âm (`< 0`) |
| `MCAS` | 14.00 | 34.00 | 20.00 | $[-16.00, 64.00]$ | 112,649 | 11.95% | Toàn bộ là sentinel `-999` |

#### `ASSIST12_sample_5000.csv`
| Đối tượng / Thuộc tính | $Q_1$ | $Q_3$ | $\text{IQR}$ | Ngưỡng IQR $[\text{Low}, \text{High}]$ | Số ngoại lai | Tỷ lệ (%) | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Độ dài chuỗi / học sinh | 1.00 | 2.00 | 1.00 | $[-0.50, 3.50]$ | 188 | 6.13% | Tối đa 10 |
| Tần suất `problem_id` | 1.00 | 1.00 | 0.00 | $[1.00, 1.00]$ | 382 | 8.36% | `IQR = 0` |
| Tần suất `skill_id` | 2.00 | 18.00 | 16.00 | $[-22.00, 42.00]$ | 11 | 6.75% | Tối đa 158 |
| `attempt_count` | 1.00 | 1.00 | 0.00 | $[1.00, 1.00]$ | 813 | 16.26% | Có 35 dòng `attempt_count == 0` |
| `ms_first_response` | 8,800.00 | 53,099.00 | 44,299.00 | $[-57648.50, 119547.50]$ | 467 | 9.34% | Không có giá trị âm |
| `hint_count` | 0.00 | 0.00 | 0.00 | $[0.00, 0.00]$ | 522 | 10.44% | `IQR = 0` |
| `overlap_time` | 8,832.25 | 53,110.25 | 44,278.00 | $[-57584.75, 119527.25]$ | 470 | 9.40% | Không có giá trị âm |

#### `EdNet-KT1_sample_5000.csv`
| Đối tượng / Thuộc tính | $Q_1$ | $Q_3$ | $\text{IQR}$ | Ngưỡng IQR $[\text{Low}, \text{High}]$ | Số ngoại lai | Tỷ lệ (%) | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Độ dài chuỗi / học sinh | 30.00 | 743.50 | 713.50 | $[-1040.25, 1813.75]$ | 0 | 0.00% | Chỉ có 11 học sinh trong mẫu |
| Tần suất `question_id` | 1.00 | 2.00 | 1.00 | $[-0.50, 3.50]$ | 130 | 3.99% | Tối đa 7 |
| `elapsed_time` | 18,000.00 | 42,000.00 | 24,000.00 | $[-18000.00, 78000.00]$ | 285 | 5.70% | Toàn bộ là `high` (tối đa 1,200,000 ms = 20 phút) |


---

## 8. Phân tích phân bố nhãn đúng/sai (`correct`)

### 8.1. Tổng hợp phân bố nhãn toàn cục và theo học sinh

| Dataset | Tổng dòng | `correct = 1` (Đúng) | `correct = 0` (Sai) | Giá trị trung gian ($0 < c < 1$) | Mean accuracy / học sinh | Median accuracy / học sinh |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASSIST09.csv` | 525,534 | 357,085 (67.95%) | 168,449 (32.05%) | 0 (0.00%) | 0.6223 (std = 0.2572) | 0.6639 ($Q_1=0.4902,\ Q_3=0.8000$) |
| `ASSIST15.csv` | 708,631 | 500,379 (70.61%) | 183,422 (25.88%) | 24,830 (3.50%) | 0.7285 (std = 0.2079) | 0.7532 ($Q_1=0.6386,\ Q_3=0.8636$) |
| `ASSIST17.csv` | 942,816 | 351,370 (37.27%) | 591,446 (62.73%) | 0 (0.00%) | 0.3989 (std = 0.1187) | 0.3755 ($Q_1=0.3100,\ Q_3=0.4646$) |
| `ASSIST12_sample_5000.csv` | 5,000 | 3,528 (70.56%) | 1,468 (29.36%) | 4 (0.08%) | 0.7011 (std = 0.4104) | 1.0000 ($Q_1=0.5000,\ Q_3=1.0000$) |
| `EdNet-KT1_sample_5000.csv` | 5,000 | *(không có cột `correct`)* | — | — | — | — |

### 8.2. Nhận xét chính về phân bố nhãn
- **Xu hướng lệch về nhãn Đúng (`1`) ở `ASSIST09`, `ASSIST15`, `ASSIST12_sample_5000`:** Tỷ lệ đúng dao động quanh **68%–71%** (tỷ lệ Đúng : Sai $\approx 2.1 : 1$ đến $2.7 : 1$).
- **Đảo chiều rõ rệt ở `ASSIST17`:** Tỷ lệ đúng chỉ đạt **37.27%** (Sai chiếm **62.73%**). Nguyên nhân do `ASSIST17` ghi nhận cả các bước thử lại và `scaffolding` chi tiết (`original == 0` chiếm tới 73.58% số dòng với tỷ lệ đúng chỉ `0.3520`, so với `0.4304` ở `original == 1`).
- **Tương tự ở `ASSIST09` và `ASSIST12`:** Câu hỏi chính (`original == 1`) luôn có tỷ lệ đúng cao hơn câu phụ/scaffolding (`original == 0`):
  - `ASSIST09`: `0.6922` (`original=1`, 85.48% dòng) vs `0.6045` (`original=0`, 14.52% dòng).
  - `ASSIST12_sample_5000`: `0.7130` (`original=1`, 93.76% dòng) vs `0.5994` (`original=0`, 6.24% dòng).
- **Nhãn không nhị phân ở `ASSIST15` & `ASSIST12`:** `ASSIST15` có **3.50%** (24,830 dòng) mang điểm từng phần (ví dụ `0.5`, `0.6667`, `0.25`, `0.3333`, `0.75`, ...); khi đưa vào mô hình KT nhị phân (như `load_data.py` ép `int(x)`), các giá trị $< 1$ sẽ bị quy về `0` nếu không làm tròn hoặc lọc riêng.
- **`EdNet-KT1_sample_5000`:** File tương tác KT1 chỉ lưu phương án học sinh chọn `user_answer` (`b`: 1,408; `a`: 1,316; `c`: 1,275; `d`: 994; `NaN`: 7), cần đối chiếu thêm bảng metadata `questions.csv` (đáp án đúng) để suy ra nhãn `correct`.

---

## 9. Phân tích độ dài chuỗi tương tác của học sinh

### 9.1. Bảng phân vị độ dài chuỗi (`P0` – `P100`)

| Dataset | Số học sinh | `min` (`P0`) | `P10` | `P25` | `P50` (Median) | `P75` | `P90` | `P95` | `P99` | `max` (`P100`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ASSIST09.csv` | 4,217 | 1 | 4 | 10 | 27 | 95 | 297 | 729 | 1,258 | 8,214 |
| `ASSIST15.csv` | 19,917 | 1 | 3 | 9 | 21 | 46 | 86 | 116 | 203 | 632 |
| `ASSIST17.csv` | 1,709 | 2 | 141 | 238 | 441 | 739 | 1,119 | 1,370 | 1,973 | 3,057 |
| `ASSIST12_sample_5000.csv` | 3,068 | 1 | 1 | 1 | 1 | 2 | 3 | 4 | 6 | 10 |
| `EdNet-KT1_sample_5000.csv` | 11 | 1 | 16 | 30 | 33 | 743 | 1,488 | 1,560 | 1,617 | 1,632 |

### 9.2. Phân bố theo nhóm độ dài chuỗi (Ngắn / Trung bình / Dài)

| Nhóm độ dài | `ASSIST09` (HS / Tương tác) | `ASSIST15` (HS / Tương tác) | `ASSIST17` (HS / Tương tác) | `ASSIST12_5000` (HS / Tương tác) | `EdNet-KT1_5000` (HS / Tương tác) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1–4** *(cực ngắn)* | 10.46% / 0.20% | 13.02% / 1.00% | 0.06% / 0.00% | 96.77% / 88.30% | 9.09% / 0.02% |
| **5–19** *(ngắn)* | 30.92% / 2.71% | 34.50% / 10.88% | 0.18% / 0.00% | 3.23% / 11.70% | 9.09% / 0.32% |
| **20–99** *(trung bình)* | 34.15% / 12.26% | 45.17% / 57.41% | 3.28% / 0.42% | 0.00% / 0.00% | 36.36% / 2.52% |
| **100–199** *(khá dài)* | 10.13% / 11.59% | 6.26% / 23.05% | 14.92% / 4.03% | 0.00% / 0.00% | 0.00% / 0.00% |
| **200–499** *(dài)* | 7.19% / 16.78% | 1.03% / 7.35% | 37.57% / 22.89% | 0.00% / 0.00% | 18.18% / 13.10% |
| **$\ge 500$** *(rất dài)* | 7.16% / 56.46% | 0.02% / 0.32% | 44.00% / 72.66% | 0.00% / 0.00% | 27.27% / 84.04% |

#### Cách đọc và ý nghĩa bảng

- **Độ dài chuỗi** là số tương tác (ví dụ, số câu trả lời/bài làm) được ghi nhận cho một học sinh. Mỗi học sinh được xếp vào đúng một nhóm theo tổng số tương tác của mình: `1–4`, `5–19`, `20–99`, `100–199`, `200–499` hoặc `≥500`. Các tên như *cực ngắn*, *trung bình*, *dài* chỉ là nhãn mô tả các khoảng này, không phải đánh giá năng lực học sinh.
- Mỗi ô ghi **HS / Tương tác**: số thứ nhất là phần trăm học sinh thuộc nhóm đó trên tổng số học sinh của dataset; số thứ hai là phần trăm tương tác do nhóm học sinh ấy tạo ra trên tổng số tương tác. Vì mẫu số khác nhau, hai tỷ lệ trong cùng một ô không nhất thiết gần bằng nhau.
- **Ví dụ:** ở `ASSIST09`, nhóm `≥500` là `7.16% / 56.46%`. Tức là 7.16% học sinh có ít nhất 500 tương tác, nhưng nhóm nhỏ này tạo ra 56.46% tổng tương tác. Nói cách khác, dữ liệu tương tác tập trung nhiều ở một số chuỗi rất dài.
- Khi tỷ lệ **Tương tác** cao hơn nhiều tỷ lệ **HS**, một số ít học sinh đóng góp phần lớn dữ liệu. Khi hai tỷ lệ gần nhau, đóng góp dữ liệu phân bố đều hơn giữa các học sinh. Tỷ lệ trong bảng được làm tròn nên tổng các nhóm có thể lệch nhẹ khỏi 100%.

### 9.3. Nhận xét & hàm ý cho tiền xử lý mô hình KT (`load_data.py`)
1. **Chuỗi cực ngắn (`1–4` tương tác):** Chiếm **10.46%** số học sinh ở `ASSIST09` và **13.02%** ở `ASSIST15`, nhưng chỉ đóng góp **0.20%–1.00%** tổng số tương tác. Việc lọc bỏ học sinh quá ít tương tác (tham số `min_problem_num` trong `load_data.py`) loại bỏ nhiễu đáng kể mà hầu như không mất dữ liệu.
2. **Chuỗi dài ($\ge 200$ tương tác):**
   - Ở `ASSIST09`, chỉ **14.35%** số học sinh có chuỗi $\ge 200$ nhưng lại chiếm tới **73.24%** tổng số tương tác (`56.46%` nằm ở nhóm $\ge 500$).
   - Ở `ASSIST17`, có tới **81.57%** học sinh có chuỗi $\ge 200$ (chiếm **95.55%** tổng số tương tác, trung vị `441`, tối đa `3,057`). Do đó bắt buộc phải cắt chuỗi thành nhiều đoạn con độ dài `max_problem_num` (ví dụ `200`) như cơ chế trong `KT_Dataset` của `load_data.py`.
   - Ở `ASSIST15`, phần lớn học sinh tập trung ở mức `5–99` (79.67%), chỉ **1.05%** học sinh vượt ngưỡng `200`.
3. **Đặc thù của 2 file mẫu 5,000 dòng:**
   - `ASSIST12_sample_5000` được cắt theo 5,000 dòng đầu nên trải đều qua 3,068 học sinh, khiến **96.77%** chỉ có 1–4 dòng (không phản ánh độ dài chuỗi thực của học sinh trong bộ gốc).
   - `EdNet-KT1_sample_5000` gồm dữ liệu của 11 học sinh đầu tiên, trong đó 3 học sinh có $\ge 500$ tương tác đã chiếm **84.04%** số dòng của mẫu.


---


---

## 10. Bàn giao cho Thành viên 4

### 10.1. Danh sách cột đã xác nhận (Mapping chuẩn Knowledge Tracing & trạng thái Timestamp)

| Dataset | `user_id` | `question_id` | `concept_id` / `skill` | Thứ tự / Thời gian | Có `timestamp` thực? | Nhãn `correct` |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `ASSIST09` | `user_id` | `problem_id` | `skill_id` *(hoặc `skill_name`)* | `order_id` | **Không** *(chỉ có thứ tự `order_id`)* | `correct` (`0`/`1`) |
| `ASSIST15` | `user_id` | *(Không có)* | `sequence_id` | `log_id` | **Không** *(chỉ có thứ tự `log_id`)* | `correct` (`0.0`–`1.0`, có 3.50% điểm từng phần) |
| `ASSIST17` | `studentId` | `problemId` | `skill` | `startTime` *(+ `endTime`, `action_num`)* | **Có** *(Unix timestamp, giây)* | `correct` (`0`/`1`) |
| `ASSIST12_sample_5000` | `user_id` | `problem_id` | `skill_id` *(hoặc `skill`)* | `start_time` *(+ `end_time`, `problem_log_id`)* | **Có** *(datetime `YYYY-MM-DD HH:MM:SS`)* | `correct` (`0.0`–`1.0`, có 0.08% điểm từng phần) |
| `EdNet-KT1_sample_5000` | `user_id` | `question_id` | *(Không có trong KT1)* | `timestamp` *(+ `solving_id`)* | **Có** *(Unix timestamp, mili-giây)* | *(Không có trong file KT1; cần join `questions.csv`)* |

### 10.2. Quy tắc làm sạch đã áp dụng & kết quả (`scripts/clean_and_handover.py`)

| Dataset | Số dòng gốc | Số dòng sau làm sạch | Các bước làm sạch đã thực hiện |
| :--- | :---: | :---: | :--- |
| `ASSIST09` | 525,534 | **283,105** | Loại trùng theo `order_id` (`keep='first'`), bỏ dòng thiếu `skill_id`, ép `skill_id` về `int64`, chuyển `ms_first_response < 0` và `overlap_time < 0` thành `NaN`, sắp xếp theo `(user_id, order_id)`. |
| `ASSIST15` | 708,631 | **708,631** | Loại trùng theo `log_id` (0 dòng trùng), sắp xếp theo `(user_id, log_id)`. |
| `ASSIST17` | 942,816 | **942,816** | Loại trùng theo `action_num`, thay sentinel `MCAS == -999` và `timeSinceSkill < 0` thành `NaN`, ép `Ln-1` và `Ln` về `float64`, sắp xếp theo `(studentId, startTime, action_num)`. |
| `ASSIST12_sample_5000` | 5,000 | **5,000** | Loại trùng theo `problem_log_id`, parse `start_time` và `end_time` sang `datetime64`, sắp xếp theo `(user_id, start_time, problem_log_id)` *(giữ nguyên các dòng thiếu `skill_id` để Thành viên 4 tùy chọn drop hoặc gán `'UNK'`)*. |
| `EdNet-KT1_sample_5000` | 5,000 | **4,993** | Loại 7 dòng thiếu `user_answer`, sắp xếp theo `(user_id, timestamp, solving_id)`. |

### 10.3. Danh sách file bàn giao
1. **Dữ liệu đã làm sạch (Parquet, tổng 61 MB):**
   - `data/cleaned/ASSIST09_clean.parquet` (7.2 MB)
   - `data/cleaned/ASSIST15_clean.parquet` (4.1 MB)
   - `data/cleaned/ASSIST17_clean.parquet` (49 MB)
   - `data/cleaned/ASSIST12_sample_5000_clean.parquet` (702 KB)
   - `data/cleaned/EdNet-KT1_sample_5000_clean.parquet` (80 KB)
2. **File bảng thống kê:**
   - `reports/summary_stats.csv` (bảng tổng hợp số liệu sau làm sạch và danh sách cột xác nhận dạng CSV)
   - `reports/dataset_eda.md` (báo cáo EDA đầy đủ mục 1–10)
3. **Script tái lập quy trình làm sạch:**
   - `scripts/clean_and_handover.py`
