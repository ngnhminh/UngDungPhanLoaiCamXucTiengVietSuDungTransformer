# ĐỒ ÁN: TRỢ LÝ PHÂN LOẠI CẢM XÚC TIẾNG VIỆT SỬ DỤNG TRANSFORMER

## 1. Giới thiệu

Đồ án xây dựng một ứng dụng nhỏ giúp **phân loại cảm xúc câu tiếng Việt**
thành 3 nhóm:

**TÍCH CỰC (Positive)**
**TRUNG TÍNH (Neutral)**
**TIÊU CỰC (Negative)**

Ứng dụng sử dụng **mô hình Transformer pre-trained** (PhoBERT/DistilBERT)
thông qua thư viện **Hugging Face Transformers** và lưu lịch sử phân loại
cục bộ bằng **SQLite**. Giao diện được xây dựng bằng **Streamlit**, dễ chạy
trên máy cá nhân, phù hợp cho môi trường sinh viên.

## 2. Chức năng chính

- Nhập một câu tiếng Việt bất kỳ và phân loại cảm xúc.
- Sử dụng `pipeline("sentiment-analysis")` với mô hình đã huấn luyện sẵn.
- Lưu lịch sử phân loại vào SQLite:
  - câu gốc
  - nhãn cảm xúc
  - độ tin cậy (score)
  - thời gian phân loại
- Hiển thị lịch sử tối đa **50 bản ghi** gần nhất trên giao diện.
- Script kiểm thử nhanh độ chính xác trên **10 câu test**.

## 3. Công nghệ sử dụng

- **Ngôn ngữ:** Python 3.8+
- **Thư viện chính:**
  - `transformers` – tích hợp mô hình Transformer và pipeline.
  - `torch` – thư viện deep learning nền (CPU).
  - `streamlit` – xây dựng giao diện web đơn giản.
  - `sqlite3` – làm việc với SQLite (có sẵn trong Python).
  - `underthesea` – (tùy chọn) tiền xử lý tiếng Việt.

## 4. Cấu trúc thư mục

Trợ lý phân loại cảm x/
│
├─ app.py               # Giao diện Streamlit
├─ sentiment_model.py   # Tích hợp mô hình Transformer & pipeline
├─ database.py          # Hàm làm việc với SQLite (init, save, get_recent)
├─ tests.py             # Script kiểm thử 10 câu và tính accuracy
└─ README.md             # Tệp hướng dẫn (file này)

## 5. Yêu cầu hệ thống
Python 3.8 trở lên
Hệ điều hành: Windows / Linux / macOS
Kết nối Internet lần đầu để tải mô hình từ Hugging Face
RAM khuyến nghị: ≥ 8 GB

## 6. Cài đặt
Python 3.8 trở lên
Hệ điều hành: Windows / Linux / macOS
Kết nối Internet lần đầu để tải mô hình từ Hugging Face
RAM khuyến nghị: ≥ 8 GB

Mở Terminal / CMD tại thư mục dự án:
python -m venv venv
Kích hoạt môi trường ảo:
Windows:
venv\Scripts\activate

cài thư viện cần thiết:
pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install transformers streamlit underthesea

## 7. Chạy ứng dụng phân loại
Python 3.8 trở lên
Hệ điều hành: Windows / Linux / macOS
Kết nối Internet lần đầu để tải mô hình từ Hugging Face
RAM khuyến nghị: ≥ 8 GB

Mở Terminal / CMD tại thư mục dự án:
python -m venv venv
Kích hoạt môi trường ảo:
Windows:
venv\Scripts\activate

## 8. Sử dụng ứng dụng
Trong thư mục dự án (đã kích hoạt venv):

streamlit run app.py


Trình duyệt sẽ tự mở tại địa chỉ: http://localhost:8501

Hướng dẫn sử dụng

Tại ô "Nhập câu tiếng Việt", gõ vào một câu bất kỳ, ví dụ:

Hôm nay tôi rất vui vì được nghỉ học.

Nhấn nút “Phân loại cảm xúc”.

Ứng dụng sẽ hiển thị:

Nhãn cảm xúc (TÍCH CỰC / TRUNG TÍNH / TIÊU CỰC).

Độ tin cậy (score từ 0–1).

Kéo xuống dưới để xem lịch sử phân loại gồm:
Thời gian phân loại
Nhãn cảm xúc
Câu gốc

Lưu ý
Nếu câu quá ngắn (dưới 5 ký tự), chương trình sẽ báo lỗi:
Câu quá ngắn! Vui lòng nhập ít nhất 5 ký tự.
File cơ sở dữ liệu sentiments.db được tạo tự động ở lần chạy đầu.
Mỗi lần phân loại sẽ tạo thêm một bản ghi mới trong cơ sở dữ liệu.