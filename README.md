# Đồ Án 15: Hệ Thống Phân Loại Nội Dung Đơn Xin Nghỉ Học

Dự án này là một hệ thống phân loại lý do xin phép nghỉ học của sinh viên, được viết hoàn toàn bằng **Python thuần** mà không sử dụng bất kỳ thư viện NLP hay học máy nào (như `scikit-learn`, `nltk`).

Hệ thống có khả năng phân loại văn bản vào 4 nhóm:
1. **Sức khỏe** (Ốm đau, khám bệnh...)
2. **Gia đình** (Việc bận gia đình, hiếu hỉ...)
3. **Cá nhân** (Hỏng xe, giấy tờ...)
4. **Học tập** (Nghiên cứu khoa học, thi cử...)

## Cấu Trúc Thư Mục

```text
student-leave-nlp/
├── data/
│   ├── dataset.json            # Chứa 12 văn bản mẫu và nhãn
│   └── stopwords.txt           # Danh sách các từ dừng (ví dụ: bị, và, thì...)
├── src/
│   ├── main.py                 # File thực thi chính
│   ├── preprocessing.py        # Các hàm tiền xử lý (chữ thường, xóa dấu câu, tách từ)
│   ├── features.py             # Logic xây dựng từ điển (Bag of Words) và vector hóa
│   └── classifier.py           # Thuật toán Naive Bayes code chay để tính xác suất
├── results/
│   └── output.txt              # Lưu lại kết quả dự đoán của văn bản mới
└── README.md                   # Hướng dẫn chạy và giải thích thuật toán
```

## Giải Thích Thuật Toán

Bài toán phân loại văn bản được giải quyết qua các bước:

1. **Tiền xử lý (Preprocessing)**: 
   - Văn bản được chuyển về chữ thường.
   - Loại bỏ các dấu câu và khoảng trắng thừa.
   - Tách từ (Tokenization) dựa trên khoảng trắng.
   - (Tùy chọn) Loại bỏ các từ dừng (Stopwords) để giảm nhiễu.

2. **Trích xuất đặc trưng (Feature Extraction)**:
   - Dựa trên phương pháp **Bag of Words (BoW)**.
   - Quét qua tập dữ liệu mẫu để tạo một *Từ điển* (Vocabulary) gồm các từ duy nhất.
   - Chuyển đổi mỗi câu thành một Vector đếm tần suất xuất hiện của các từ dựa vào từ điển.

3. **Phân loại (Classification - Thuật toán Naive Bayes)**:
   - **Giai đoạn huấn luyện**: Tính toán xác suất xuất hiện của từng nhóm (Prior) và xác suất của từng từ trong nhóm đó (Likelihood) với kỹ thuật *Laplace Smoothing (+1)* để tránh trường hợp xác suất bằng 0.
   - **Giai đoạn dự đoán**: Sử dụng công thức định lý Bayes (dạng Logarit để tránh số quá nhỏ) để tính điểm (Score) cho từng nhóm.
   - Nhóm nào có điểm `Log-Probability` lớn nhất sẽ là kết quả dự đoán cuối cùng.

## Hướng Dẫn Chạy

1. Cài đặt Python 3.x trên máy.
2. Mở terminal (CMD/Powershell) tại thư mục `student-leave-nlp/src`.
3. Chạy lệnh:

```bash
python main.py
```

Kết quả của Phần 1 (kiến thức cơ bản) và Phần 2 (ứng dụng phân loại) sẽ được hiển thị trên Terminal. Đồng thời kết quả phân tích văn bản mới sẽ được lưu vào file `results/output.txt`.
