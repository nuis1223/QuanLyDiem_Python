# QuanLyDiem_Python

## 1. Giới thiệu dự án
Ứng dụng dòng lệnh viết bằng Python thực hiện quản lý điểm học tập của sinh viên: đọc dữ liệu từ tệp CSV, tính điểm trung bình hai môn (Python và CSDL), xếp loại học lực, tìm sinh viên đạt điểm trung bình cao nhất và xuất báo cáo thống kê.

## 2. Yêu cầu môi trường
- Hệ điều hành: Linux / Ubuntu (hoặc WSL2)
- Ngôn ngữ: Python 3

## 3. Cấu trúc thư mục dự án
```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv      # Dữ liệu đầu vào
├── src/
│   └── main.py           # Chương trình Python chính
├── tests/
│   └── test_main.py      # Kiểm thử chương trình bằng unittest
├── result/
│   └── baocao.txt        # Báo cáo thống kê kết quả
├── README.md             # Mô tả và hướng dẫn sử dụng
├── LICENSE               # Giấy phép mã nguồn mở
└── .gitignore            # Các tệp Git bỏ qua

## 4. Huong dan chay chuong trinh va kiem thu
- Chay chuong trinh chinh: python3 src/main.py
- Chay kiem thu: python3 -m unittest discover -s tests

## 5. Dinh dang du lieu dau vao va vi du ket qua
- Dau vao (data/sinhvien.csv): ma_sv,ho_ten,diem_python,diem_csdl (Vi du: SV01,Nguyen An,8.0,7.5)
- Ket qua (result/baocao.txt): Tong so sinh vien: 5 | Diem trung binh cao nhat: 8.75 - Tran Thi Binh (SV02)

## 6. Thong tin tac gia
- Ho va ten: Nguyen Van Nui
- Ma sinh vien: 2400384
- Lop: Dien_Ten_Lop_Cua_Ban
