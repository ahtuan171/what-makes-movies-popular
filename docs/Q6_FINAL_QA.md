# QA Q6 — Phân loại hồi cứu popularity

PR #29 tích hợp từ #28 (`a912994`, module riêng và bốn kịch bản ablation) và #20 (`5b2c458`, pipeline theo fold, model selection, chấm bốn mô hình, chẩn đoán và PFI). Notebook 02 và Cleaning V2 giữ nguyên blob của `main` tại `1c5b683`.

## Kiểm chứng

- Chạy Notebook 03 từ kernel sạch bằng `movie_ds-env` với CSV Cleaning V2 SHA-256 `8cae1a889381a30b3218d753318b8e63c24a611ac666b3f18a2008b989e44d18`.
- Tái tạo CSV trong thư mục tạm bằng `src/cleaning.py` và đối chiếu từng byte. Chạy `python -m unittest discover -s tests -q` thành công 13/13.
- Ba lần chạy kernel sạch cho output văn bản giống nhau, gồm chạy với working directory ở repo root và `notebooks/`. Cả 9 code cells thành công. Đã xem bốn hình PNG. Lần chạy đo bằng `time` mất 33,86 giây trên máy kiểm chứng.
- 9.961 phim có ID duy nhất, Development 6.543, Holdout 3.418, P75 24,036. Fold train/validation lần lượt 4.559/536, 5.095/643 và 5.738/805. Cả hai phần của mỗi fold có đủ hai lớp.
- Kiểm parser với nhãn trùng, placeholder, danh sách rỗng và transform genre chưa gặp. Vocabulary được fit bên trong pipeline.
- AP Holdout theo thứ tự Dummy, Year-only, Logistic metadata và Random Forest là 0,3953 / 0,5148 / 0,5600 / 0,5556. RF full được chọn bởi AP CV 0,6520. Threshold OOF 0,2765 cho F1 Holdout 0,3611 so với 0,1651 tại 0,5.
- Kết quả chung tái lập các giá trị đã lưu của #20 ở độ chính xác hiển thị. #28 báo RF Holdout AP 0,5602 với cấu hình và preprocessing khác. Chưa có thí nghiệm tách riêng từng nguyên nhân.

Hai PR tiền nhiệm đã quan sát Holdout. Bản tích hợp khóa cấu hình từ Development và dùng Holdout để đánh giá cùng giao thức. PFI trên Holdout có tính mô tả. CV dùng định nghĩa nhãn cố định từ toàn bộ Development.

## Hậu kiểm PR #29

- Kiểm tra nguồn cột của từng pipeline và xác nhận popularity chỉ dùng để gắn nhãn. Imputation, vocabulary genre và one-hot được fit trong pipeline theo train của từng fold. Kiểm tra ba cửa sổ validation không chồng lấn, có đủ hai lớp và đều muộn hơn train.
- Grid search và bốn tổ hợp ablation dùng cùng folds trên Development. Xếp hạng theo AP trung bình. Chọn ngưỡng theo F1 từ OOF, hòa điểm lấy ngưỡng cao nhất. Holdout dùng cấu hình đã khóa. F1 OOF tại ngưỡng đã chọn chỉ dùng để mô tả bước tuning.
- 13 test Cleaning có sẵn kiểm hợp đồng làm sạch, gồm ID, dữ liệu tài chính và placeholder. Ba test Q6 mới kiểm parser, transform nhãn chưa gặp với budget thiếu, và ngưỡng chỉ sử dụng hàng train/validation được khai báo. Chạy bằng `python -m unittest discover -s tests -q` đạt 16/16.
- Chạy kernel sạch trên Cleaning V2 trước và sau lượt hoàn thiện. Đối chiếu output văn bản và bảng của 9 cell kết quả cũ theo cell ID. Giữ bốn hình hiện có và thêm ba hình nhiều panel cho CV/ablation, tỷ lệ lớp dương/missingness và FNR/FPR theo nhóm. Bảng phát hiện lấy số trực tiếp từ kết quả chạy.
- Lệnh `python -m nbconvert --execute --to notebook notebooks/03_ml_question.ipynb` trong `movie_ds-env` mất 33,90 giây trước chỉnh và 34,62 giây ở bản cuối. Bản cuối chạy 12/12 cell code. Output của 9 cell gốc khớp chính xác, kể cả bốn PNG cũ. Đã kiểm tra trực quan cả bảy hình và lưu output bản cuối vào Notebook 03.

## Đọc kết quả

RF được chọn với AP CV 0,6520 và đạt AP Holdout 0,5556 (chênh lệch −0,0964). Hai baseline đạt 0,3953 và 0,5148. Logistic metadata đạt 0,5600 trên Holdout. Tỷ lệ lớp dương và ngân sách thiếu khác nhau giữa hai tập, nên đọc AP cùng baseline của từng tập. Chênh lệch không xác định nguyên nhân. Khi đổi từ 0,5 sang ngưỡng OOF, F1 Holdout tăng từ 0,1651 lên 0,3611. AP không phụ thuộc vào ngưỡng nhãn cứng.

Giữ câu hỏi ở phạm vi phân loại hồi cứu trên snapshot TMDB. Không thể xác minh thời điểm metadata sẵn có trước phát hành. Nhóm cần tự kiểm chứng và viết kết luận học thuật theo quy định môn học.
