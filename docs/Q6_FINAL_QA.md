# QA Q6 — Phân loại hồi cứu popularity

PR #28 tích hợp từ #28 (`a912994`, module riêng và bốn kịch bản ablation) và #20 (`5b2c458`, pipeline theo fold, model selection, chấm bốn mô hình, chẩn đoán và PFI). Notebook 02 và Cleaning V2 giữ nguyên blob của `main` tại `1c5b683`.

## Kiểm chứng

- Chạy Notebook 03 từ kernel sạch bằng `movie_ds-env` với CSV Cleaning V2 SHA-256 `8cae1a889381a30b3218d753318b8e63c24a611ac666b3f18a2008b989e44d18`.
- Tái tạo CSV trong thư mục tạm bằng `src/cleaning.py` và đối chiếu từng byte. Chạy `python -m unittest discover -s tests -q` thành công 13/13.
- Ba lần chạy kernel sạch cho output văn bản giống nhau, gồm chạy với working directory ở repo root và `notebooks/`. Cả 9 code cells thành công. Đã xem bốn hình PNG. Lần chạy đo bằng `time` mất 33,86 giây trên máy kiểm chứng.
- 9.961 phim có ID duy nhất, Development 6.543, Holdout 3.418, P75 24,036. Fold train/validation lần lượt 4.559/536, 5.095/643 và 5.738/805. Cả hai phần của mỗi fold có đủ hai lớp.
- Kiểm parser với nhãn trùng, placeholder, danh sách rỗng và transform genre chưa gặp. Vocabulary được fit bên trong pipeline.
- AP Holdout theo thứ tự Dummy, Year-only, Logistic metadata và Random Forest là 0,3953 / 0,5148 / 0,5600 / 0,5556. RF full được chọn bởi AP CV 0,6520. Threshold OOF 0,2765 cho F1 Holdout 0,3611 so với 0,1651 tại 0,5.
- Kết quả chung tái lập các giá trị đã lưu của #20 ở độ chính xác hiển thị. #28 báo RF Holdout AP 0,5602 với cấu hình và preprocessing khác. Chưa có thí nghiệm tách riêng từng nguyên nhân.

Hai PR tiền nhiệm đã quan sát Holdout. Bản tích hợp khóa cấu hình từ Development và dùng Holdout để đánh giá cùng giao thức. PFI trên Holdout có tính mô tả. CV dùng định nghĩa nhãn cố định từ toàn bộ Development.
