# Đồ Án: Hệ Thống Phân Loại Đơn Xin Nghỉ Học Bằng Naive Bayes (NLP Thuần)

## 📝 Giới Thiệu Đề Tài

Hệ thống hỗ trợ tự động nhận diện, trích xuất và phân nhóm lý do xin nghỉ học của sinh viên từ văn bản tự do vào các danh mục quản lý cốt lõi. Toàn bộ mã nguồn xử lý và thuật toán học máy được xây dựng bằng Python thuần không sử dụng thư viện bổ trợ, tích hợp giao diện tương tác Web trực quan qua Flask Framework.

Bằng việc tự triển khai toàn bộ quy trình từ tiền xử lý ngôn ngữ (tách từ, lọc từ dừng, chuẩn hóa văn bản) cho đến biểu diễn đặc trưng (Bag of Words) và mô hình phân loại Naive Bayes, dự án giúp làm rõ cơ chế hoạt động bên trong của các thuật toán học máy cơ bản mà không bị phụ thuộc vào các thư viện "hộp đen" (black-box) như scikit-learn hay NLTK. Giải pháp này không chỉ tối ưu hóa hiệu năng tính toán trên các tập dữ liệu nhỏ và vừa mà còn đóng vai trò như một mô hình mẫu minh họa cách tự động hóa quy trình tiếp nhận, phân loại thủ tục hành chính trong nhà trường, giúp bộ phận quản lý đào tạo giảm thiểu thời gian xử lý thủ công và nâng cao tính chính xác trong công tác thống kê.

Dự án hỗ trợ phân loại văn bản đơn xin nghỉ vào 4 nhóm:
1. **Sức khỏe** (Ốm đau, khám bệnh, nhổ răng, đau đầu...)
2. **Gia đình** (Cưới hỏi, giỗ chạp, người thân nằm viện, đưa đón người thân...)
3. **Cá nhân** (Hỏng xe, hết xăng, làm lại căn cước/giấy tờ, kẹt thang máy...)
4. **Học tập** (Trùng lịch thi, bảo vệ đồ án, họp nhóm nghiên cứu khoa học, chạy deadline...)

---

## 📂 Cấu Trúc Thư Mục Dự Án

```text
student-leave-nlp/
├── data/
│   ├── dataset.json            # Bộ dữ liệu huấn luyện mẫu (chứa nhiều cặp mẫu đơn & nhãn tương ứng)
│   └── stopwords.txt           # Danh sách các từ dừng (ví dụ: bị, và, từ, bảo, cần...) để lọc nhiễu
├── src/
│   ├── preprocessing.py        # Các hàm tiền xử lý (chuyển chữ thường, xóa dấu câu, tách từ, lọc từ dừng)
│   ├── features.py             # Trích xuất đặc trưng bằng mô hình Bag of Words (Tạo từ vựng, Vector hóa)
│   ├── classifier.py           # Thuật toán Naive Bayes (Huấn luyện tính xác suất, dự đoán lớp)
│   ├── main.py                 # File thực thi dạng dòng lệnh (CLI) để kiểm tra từng bước và ghi log kết quả
│   └── app.py                  # Server chính chạy Web App bằng Flask
├── templates/
│   └── index.html              # Giao diện HTML hiển thị form nhập liệu và biểu diễn kết quả dự đoán
├── static/
│   └── style.css               # File thiết kế CSS giao diện Glassmorphism hiện đại
└── README.md                   # Tài liệu hướng dẫn sử dụng và ôn tập lý thuyết đồ án
```

---

## 📖 Giải Thích Chi Tiết Luồng Thuật Toán

Quy trình hoạt động của hệ thống bao gồm 3 giai đoạn chính:

### 1. Tiền Xử Lý Văn Bản (`preprocessing.py`)
Mục đích là làm sạch văn bản thô, giảm nhiễu trước khi đưa vào mô hình học máy.
* **Chuyển chữ thường (`chuyen_chu_thuong`)**: Tránh phân biệt chữ hoa/thường (ví dụ: `Em` và `em` được coi là một từ).
* **Xóa dấu câu và khoảng trắng thừa (`xoa_dau_cau_va_khoang_trang_thua`)**: Loại bỏ các ký tự dấu câu (`string.punctuation`) như `,`, `.`, `?`, `!` và ghép lại thành chuỗi sạch cách nhau bằng một khoảng trắng đơn.
* **Tách từ (`tach_tu`)**: Cắt chuỗi thành danh sách các từ đơn lẻ dựa trên khoảng trắng (`split()`).
* **Lọc từ dừng (`tai_tu_dung` & `tien_xu_ly_van_ban`)**: Loại bỏ các từ phụ trợ xuất hiện nhiều nhưng ít mang giá trị phân loại lớp (ví dụ: `ở`, `bị`, `và`, `cho`, `nên`).

### 2. Trích Xuất Đặc Trưng - Bag of Words (`features.py`)
* **Tạo tập từ vựng (`tao_tu_vung`)**: Tập hợp toàn bộ các từ đơn duy nhất xuất hiện trong toàn bộ dữ liệu huấn luyện và sắp xếp theo thứ tự bảng chữ cái. Đây là danh mục đặc trưng để so chiếu.
* **Vector hóa câu (`vector_hoa`)**: Chuyển một câu thô sau khi tiền xử lý thành một vector số có kích thước bằng kích thước tập từ vựng. Mỗi phần tử trong vector đại diện cho số lần từ đó xuất hiện trong câu.

### 3. Phân Loại Bằng Naive Bayes (`classifier.py`)
Thuật toán phân loại dựa trên Định lý Bayes với giả định độc lập ngây thơ giữa các đặc trưng (từ).

* **Công thức định lý Bayes tổng quát:**
  $$P(C_k | d) = \frac{P(C_k) \times P(d | C_k)}{P(d)}$$
  *Trong đó: $C_k$ là nhóm phân loại, $d$ là văn bản cần dự đoán.*

* **Huấn luyện mô hình (Tính các tham số xác suất):**
  1. **Xác suất tiên nghiệm $P(C_k)$ (Prior Probability)** của từng nhóm:
     $$P(C_k) = \frac{\text{Số lượng tài liệu thuộc nhóm } C_k}{\text{Tổng số tài liệu huấn luyện}}$$
  2. **Xác suất có điều kiện $P(w_i | C_k)$ (Likelihood)** của từ $w_i$ xuất hiện trong nhóm $C_k$, áp dụng kỹ thuật làm mịn **Laplace Smoothing (+1)** nhằm tránh lỗi xác suất bằng 0 khi gặp từ mới:
     $$P(w_i | C_k) = \frac{N(w_i, C_k) + 1}{\sum_{j=1}^{|V|} N(w_j, C_k) + |V|}$$
     * Với:
       * $N(w_i, C_k)$: Tổng số lần từ $w_i$ xuất hiện trong tập văn bản thuộc nhóm $C_k$.
       * $\sum N(w_j, C_k)$: Tổng số lượng từ của tất cả các văn bản thuộc nhóm $C_k$.
       * $|V|$: Kích thước của tập từ vựng (tổng số từ duy nhất).

* **Dự đoán nhãn cho văn bản mới:**
  Để tránh hiện tượng **underflow** (tràn số dưới do nhân nhiều xác suất cực nhỏ bé hơn 1), thuật toán sử dụng phép tính logarit tự nhiên (`math.log`). Phép nhân xác suất được chuyển thành phép cộng điểm:
  $$\text{Score}(C_k) = \log P(C_k) + \sum_{i=1}^{n} \text{số\_lần}(w_i) \times \log P(w_i | C_k)$$
  *Nhãn dự đoán cuối cùng là nhóm $C_k$ đạt giá trị $\text{Score}(C_k)$ lớn nhất.*

---

## 💻 Hướng Dẫn Chạy Chương Trình

### Yêu cầu hệ thống
* Cài đặt sẵn Python 3.x trên máy.
* Cài đặt thư viện Flask:
  ```bash
  pip install Flask
  ```

### Cách 1: Chạy ứng dụng dòng lệnh CLI (`main.py`)
Cách này giúp chạy thử nhanh mô hình, quan sát từng bước tiền xử lý, trích xuất đặc trưng và ghi báo cáo kết quả ra file.
1. Mở cửa sổ dòng lệnh (Terminal/Cmd/Powershell) tại thư mục dự án.
2. Di chuyển vào thư mục `src` và chạy lệnh:
   ```bash
   python src/main.py
   ```
3. Kết quả dự đoán văn bản mẫu sẽ được in ra Terminal và đồng thời được lưu vào file [results/output.txt](file:///d:/HocKi_4.2/XLNNTN/doan/student-leave-nlp/results/output.txt).

### Cách 2: Chạy Web App giao diện trực quan (`app.py`)
Cách này giúp bạn sử dụng ứng dụng trên trình duyệt web, nhập lý do tùy ý để mô hình tính toán trả về kết quả trực tiếp.
1. Mở cửa sổ dòng lệnh tại thư mục dự án và chạy:
   ```bash
   python src/app.py
   ```
2. Mở trình duyệt Web và truy cập vào địa chỉ:
   ```text
   http://127.0.0.1:5000
   ```
3. Nhập đơn xin nghỉ học vào ô văn bản và nhấn **Phân Loại Ngay** để xem kết quả phân loại đi kèm biểu đồ điểm Log-Probability của từng nhóm lý do.
