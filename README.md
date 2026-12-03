# QuanLyDiem_Python

Chương trình Python quản lý điểm học tập: đọc danh sách sinh viên từ file CSV,
tính điểm trung bình, xếp loại, tìm sinh viên điểm cao nhất và lưu báo cáo.

## Yêu cầu môi trường
- Linux/Ubuntu
- Python 3

## Cấu trúc thư mục
```
QuanLyDiem_Python/
├── data/sinhvien.csv     # Dữ liệu đầu vào
├── src/main.py           # Chương trình chính
├── tests/test_main.py    # Kiểm thử
├── result/baocao.txt     # Báo cáo thống kê
├── README.md
├── LICENSE
└── .gitignore
```

## Hướng dẫn chạy
```bash
python3 src/main.py                       # chạy chương trình
python3 -m unittest discover -s tests     # chạy kiểm thử
```

## Định dạng dữ liệu đầu vào
File `data/sinhvien.csv`, dòng đầu là tiêu đề, điểm từ 0 đến 10:
```
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
```

## Ví dụ kết quả
```
BÁO CÁO THỐNG KÊ ĐIỂM
Tổng số sinh viên: 6
Điểm trung bình cao nhất: 9.25
Sinh viên đạt kết quả cao nhất: SV03 - Le Chi
```

## Tác giả
- Họ tên: Bùi Anh Vũ
- Mã sinh viên: 2400907
- Lớp: TEN-LOP-CUA-BAN
