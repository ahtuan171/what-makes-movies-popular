# Nhật ký sử dụng LLM

## 1. Giới thiệu

Đồ án **What Makes Movies Popular?** – CSC17104, Programming for Data Science. Theo [mục 6 của đề bài](Project-Description.pdf#page=5), LLM được dùng như gia sư; sinh viên phải tự viết phân tích, câu trả lời và phản tư. Nhật ký ghi công cụ, yêu cầu và cách sử dụng kết quả, kể cả những lần AI trực tiếp sửa mã hoặc văn bản.

Các công cụ được ghi nhận gồm ChatGPT, Codex, GitHub Copilot và một số LLM chưa xác định tên trong nhật ký cũ. Codex cũng tham khảo ví dụ văn phong từ một cuộc trao đổi về tài liệu khác với Gemini, không có bằng chứng Gemini trực tiếp sửa đồ án. Tên Q1–Q6 theo phân công cuối; phân công này không xác định tác giả của các phiên bản trước.

## 2. Thu thập và tiền xử lý dữ liệu

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| ChatGPT | Rà EDA, đơn vị dòng/phim, dữ liệu thiếu, trùng lặp, số 0 và tương quan. | Giải thích và gợi ý bố cục, trực tiếp hỗ trợ sửa nhận xét Notebook 01 để phân biệt dữ liệu thô và bảng cấp phim. Nhật ký cũ ghi kiểm tra JSON và cú pháp. [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/027a67a) |
| LLM chưa rõ tên | Đối chiếu pipeline Cleaning V2, quy tắc làm sạch và kiểm tra theo ID. | Hỗ trợ triển khai mã và test cho số 0, placeholder, văn bản, đa nhãn và so sánh V1–V2. Pipeline giữ điểm 0 có phiếu, chuyển điểm chưa được chấm sang thiếu và chuẩn hóa trường văn bản. Chưa rõ ai chạy từng bước. [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/6686a51) |
| Codex | Hoàn thiện EDA và xử lý nhận xét PR #36. | Trực tiếp thêm phần đọc báo cáo làm sạch, sửa diễn giải số 0, tương quan, placeholder, doanh thu theo thời kỳ và phân biệt các mẫu phân tích. Codex chạy pipeline và Notebook 01. [PR #36](https://github.com/ahtuan171/what-makes-movies-popular/pull/36) |

## 3. Hỗ trợ các câu hỏi nghiên cứu

### 3.1. Q1 – Thiếu dữ liệu tài chính và thiên lệch chọn mẫu

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| GitHub Copilot | Rà độ bao phủ, chuyển dịch cơ cấu, Mann–Whitney và kích thước hiệu ứng. | Góp ý phân biệt chuyển dịch mẫu với thiên lệch ước lượng, giải thích MCAR/MAR/MNAR; bản lịch sử giữ COVID-19, streaming và survivorship ở mức giả thuyết. [PR #16](https://github.com/ahtuan171/what-makes-movies-popular/pull/16) |
| Codex | Hoàn thiện và refactor Q1. | Trực tiếp sửa mã, Markdown, hình và kiểm tra ID/đầu ra cho trạng thái tài chính, Wilson CI, Chi-square, Cramér’s V, Mann–Whitney và độ vững. Bản tích hợp bỏ Mann–Whitney và nhận định popularity, giữ mặt nạ mẫu tài chính cho Q5. [PR #34](https://github.com/ahtuan171/what-makes-movies-popular/pull/34) |

### 3.2. Q2 – Số lượng thể loại và độ phổ biến

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| ChatGPT | Giải mã thể loại, tạo genre_count, chọn nhóm, Spearman, Kruskal–Wallis, bootstrap và phân tầng thời gian. | Giải thích và gợi ý phương pháp; bản cuối giữ số nhãn thực tế cho Spearman, gộp nhóm khi mô tả và kiểm tra độ vững bằng cách bỏ phim vượt P99. |
| Codex | Rà Q2 trên Cleaning V2 và refactor kết quả. | Trực tiếp chỉnh mã, Markdown, biểu đồ, tài liệu QA và bootstrap theo thời kỳ; trình bày kiểm tra mẫu, ε², CI chênh lệch trung vị và độ nhạy P99. Codex đối chiếu ID, nhãn và thống kê. [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/5534073) · [PR #34](https://github.com/ahtuan171/what-makes-movies-popular/pull/34) |

### 3.3. Q3 – Ngôn ngữ gốc và điểm đánh giá

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| ChatGPT | Ngưỡng phiếu, so sánh ngôn ngữ, phân tầng thời kỳ và nhiều CI. | Hỗ trợ thiết kế lọc mẫu, giải thích Kruskal–Wallis, ε², bootstrap và multiple comparisons. Bản cuối giữ Chinese và cn riêng, xem CI so với English là phân tích khám phá. |
| Codex | Refactor Q3 và kiểm tra độ nhạy theo phiếu. | Trực tiếp sửa mã kiểm tra mẫu, Markdown, hình và bảng; đối chiếu ID, CI và các ngưỡng phiếu. Bản cuối so sánh ngưỡng có phiếu, ≥20 và ≥100; PR #36 đồng bộ diễn giải sự đổi dấu. [PR #25](https://github.com/ahtuan171/what-makes-movies-popular/pull/25) · [PR #34](https://github.com/ahtuan171/what-makes-movies-popular/pull/34) |

### 3.4. Q4 – Thời lượng và điểm đánh giá

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| ChatGPT, GitHub Copilot | Review Pearson/Spearman, bootstrap, hồi quy, phần dư, log1p(vote_count) và phân nhóm. | ChatGPT trực tiếp triển khai mã và văn bản; Copilot rà cục bộ. Nhật ký ghi phiên bản PR #18 chạy từ kernel sạch nhưng chưa rõ người chạy. Hồi quy và R² thuộc phiên bản lịch sử. [PR #18](https://github.com/ahtuan171/what-makes-movies-popular/pull/18) · [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/fc4df02) |
| Codex | Rà nhãn thể loại, phân tầng và độ vững. | Trực tiếp sửa mã, Markdown, hình và chạy đối chiếu bản cũ/mới. Bản cuối tập trung Spearman, bootstrap, nhóm thời lượng, thể loại, thời kỳ và độ vững. [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/f9e6f43) · [PR #33](https://github.com/ahtuan171/what-makes-movies-popular/pull/33) |

### 3.5. Q5 – Ngân sách, doanh thu và tỷ suất sinh lời gần đúng

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| GitHub Copilot | Rà tương quan log, phân tầng, bootstrap, ngân sách nhỏ và ROI. | Góp ý thuật ngữ, USD danh nghĩa, đa nhãn và giới hạn mẫu; bản lịch sử kiểm tra độ nhạy khi loại ngân sách dưới 10.000 USD, mốc 2–2,5 lần chỉ là minh họa. [PR #16](https://github.com/ahtuan171/what-makes-movies-popular/pull/16) |
| ChatGPT, Codex | Tái sử dụng mặt nạ Q1, parser Q2, rà bootstrap, OLS và diễn giải. | Trực tiếp sửa mã, Markdown, hình, assertions và phụ thuộc ẩn của ô Spearman. Các lượt sau chạy lại với Cleaning V2. Bản cuối giữ mẫu đủ tài chính, log10, bootstrap ROI, OLS cùng mẫu và độ nhạy ngân sách nhỏ. Chưa tách rõ phần sửa của từng công cụ. [Commit](https://github.com/ahtuan171/what-makes-movies-popular/commit/7f3946f) · [Sửa phụ thuộc](https://github.com/ahtuan171/what-makes-movies-popular/commit/da1b2d9) · [PR #33](https://github.com/ahtuan171/what-makes-movies-popular/pull/33) |

### 3.6. Q6 – Phân loại hồi cứu phim có độ phổ biến cao

| Công cụ | Nội dung yêu cầu | Cách sử dụng kết quả |
|---|---|---|
| ChatGPT | Thiết kế phân loại hồi cứu, P75, CV theo năm, leakage, baseline và metadata. | Giải thích, gợi ý thiết kế và trực tiếp cập nhật mã, văn bản trên nhánh PR #18. Bản thiết kế dùng P75 tập phát triển và kiểm tra hai lớp trong từng cửa sổ. [PR #18](https://github.com/ahtuan171/what-makes-movies-popular/pull/18) |
| LLM chưa rõ tên | Xây module ML, so sánh mô hình, ngưỡng F1 và phân tích lỗi. | Hỗ trợ trực tiếp mã module tiền nhiệm, ColumnTransformer, CV mở rộng, OOF, ablation, lỗi theo năm và holdout. PR #28 từng học từ điển thể loại trên toàn tập phát triển và dùng nhóm 2018–2023 cho ablation; chưa rõ người chạy. [PR #28](https://github.com/ahtuan171/what-makes-movies-popular/pull/28) |
| Codex | Tích hợp PR #20 và #28, đồng bộ giao thức ML và kiểm thử. | Trực tiếp chuyển tiền xử lý vào từng fold, triển khai chọn mô hình và ngưỡng OOF, sửa bảng/hình, viết ba test và chạy Notebook 03. Bản cuối dùng Pipeline, baseline, Logistic Regression, Random Forest, AP và F1 OOF; holdout 2018–2023 đã được xem trước đó. [PR #29](https://github.com/ahtuan171/what-makes-movies-popular/pull/29) |
| Codex | Biên tập mở đầu, đặt vấn đề, đề mục và thuật ngữ Q6. | Trực tiếp sửa Markdown và README, đề xuất tình huống đối soát hồ sơ thiếu điểm phổ biến; dùng no-ai-slop để rút gọn. Tình huống ứng dụng là đề xuất của AI, cần người phụ trách tự xác định. [PR #35](https://github.com/ahtuan171/what-makes-movies-popular/pull/35) · [PR #37](https://github.com/ahtuan171/what-makes-movies-popular/pull/37) |

## 4. Ghi chú và trách nhiệm của nhóm

Ngoài các câu hỏi nghiên cứu, ChatGPT, Codex và LLM chưa rõ tên hỗ trợ sửa đề xuất, tổ chức notebook, tích hợp PR, sửa mã và phụ thuộc, viết kiểm tra, chạy notebook/test, dọn repository và trực tiếp biên tập Markdown (kể cả đặt vấn đề, diễn giải, đề xuất ứng dụng và no-ai-slop). Codex cũng rà phản tư, sửa nhãn và tài liệu; ChatGPT trực tiếp tinh giản nhật ký này. Các lượt chạy do AI thực hiện được ghi nhận như vậy, không phải xác nhận của sinh viên. Xem [PR #31](https://github.com/ahtuan171/what-makes-movies-popular/pull/31), [PR #34](https://github.com/ahtuan171/what-makes-movies-popular/pull/34), [PR #38](https://github.com/ahtuan171/what-makes-movies-popular/pull/38) và [PR #36](https://github.com/ahtuan171/what-makes-movies-popular/pull/36) để truy vết.

Các bảng trên mô tả hỗ trợ và cách kết quả xuất hiện trong đồ án theo lịch sử Git; chưa xác định đầy đủ phần từng sinh viên tự thực hiện, sửa hoặc kiểm chứng. Các lượt chạy do AI thực hiện không phải bằng chứng sinh viên tự chạy. Một số ghi nhận cũ chưa rõ tên công cụ hoặc người thực hiện.

Theo phân công cuối, Bùi Đặng Khả Tuân phụ trách Q1–Q2, Nguyễn Thế Anh phụ trách Q3–Q4, Phạm Anh Tuấn phụ trách Q5–Q6. Mỗi người cần bổ sung cách mình thực sự sử dụng hoặc điều chỉnh kết quả AI, tự viết phân tích, câu trả lời và phản tư, đồng thời giải thích được bài nộp. Những phần AI trực tiếp triển khai hoặc viết cần được đối chiếu với mục 6 và trao đổi với giảng viên nếu chưa rõ phạm vi cho phép; khai báo hoặc chạy lại không tự chứng minh tuân thủ.

[Báo cáo lịch sử](https://github.com/ahtuan171/what-makes-movies-popular/blob/982512b/docs/PR36_FIX_VERIFICATION.md#L14) ghi ba thành viên xác nhận phản tư ngày 26/11/2026; điều này không xác nhận các tuyên bố cụ thể trong bản hiện tại hoặc các sửa đổi sau đó.
