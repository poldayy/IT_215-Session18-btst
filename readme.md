# HỆ THỐNG ĐĂNG KÝ WORKSHOP CHO SINH VIÊN

## PHẦN 1: THIẾT KẾ KIẾN TRÚC

---

# 1. Phân tích nhu cầu

## 1.1. Khách hàng đang gặp vấn đề gì?

Hiện nay trung tâm đào tạo đang quản lý việc đăng ký workshop bằng Google Form và Excel nên gặp nhiều hạn chế:

- Sinh viên có thể đăng ký trùng cùng một workshop.
- Workshop đã đủ số lượng nhưng vẫn tiếp tục nhận đăng ký.
- Workshop đã đóng hoặc đã bắt đầu nhưng vẫn có thể đăng ký.
- Khó theo dõi một sinh viên đã tham gia những workshop nào.
- Khó xem danh sách sinh viên của từng workshop.
- Nhân viên phải tổng hợp dữ liệu thủ công, mất nhiều thời gian và dễ sai sót.

Những vấn đề trên làm giảm hiệu quả quản lý và gây ảnh hưởng đến quá trình tổ chức workshop.

---

## 1.2. Người dùng chính của hệ thống

Hệ thống có hai nhóm người dùng chính:

### Quản trị viên (Administrator)

- Quản lý thông tin sinh viên.
- Quản lý workshop.
- Theo dõi danh sách đăng ký.
- Hủy đăng ký khi cần.
- Theo dõi số lượng người tham gia.

### Sinh viên

- Đăng ký workshop.
- Xem danh sách workshop đã đăng ký.
- Hủy đăng ký nếu chưa diễn ra.

---

## 1.3. Hệ thống cần giải quyết những chức năng nào?

Hệ thống cần hỗ trợ các chức năng sau:

### Quản lý sinh viên

- Thêm sinh viên
- Xem danh sách sinh viên
- Xem chi tiết sinh viên
- Cập nhật thông tin sinh viên
- Xóa sinh viên

### Quản lý workshop

- Thêm workshop
- Xem danh sách workshop
- Xem chi tiết workshop
- Cập nhật workshop
- Xóa workshop

### Quản lý đăng ký

- Đăng ký workshop
- Hủy đăng ký
- Xem workshop của sinh viên
- Xem danh sách sinh viên của workshop

---

## 1.4. Chức năng quan trọng nhất

Chức năng quan trọng nhất của hệ thống là **Đăng ký Workshop**.

Khi sinh viên gửi yêu cầu đăng ký, hệ thống cần kiểm tra:

- Sinh viên có tồn tại hay không.
- Workshop có tồn tại hay không.
- Workshop có đang mở đăng ký hay không.
- Workshop đã đủ số lượng người tham gia chưa.
- Sinh viên đã đăng ký workshop này trước đó chưa.
- Sinh viên còn hoạt động hay không.

Chỉ khi tất cả điều kiện đều hợp lệ thì hệ thống mới cho phép tạo đăng ký.

---

# 2. Thiết kế cơ sở dữ liệu

## 2.1. Danh sách bảng

Hệ thống gồm 3 bảng chính:

### Student

Lưu thông tin sinh viên.

| Trường | Kiểu dữ liệu |
|---------|-------------|
| id | Integer |
| student_code | String |
| full_name | String |
| email | String |
| status | String |

---

### Workshop

Lưu thông tin workshop.

| Trường | Kiểu dữ liệu |
|---------|-------------|
| id | Integer |
| title | String |
| description | Text |
| maximum_participants | Integer |
| status | String |
| start_time | DateTime |

---

### Registration

Lưu thông tin đăng ký workshop.

| Trường | Kiểu dữ liệu |
|---------|-------------|
| id | Integer |
| student_id | Integer |
| workshop_id | Integer |
| registered_at | DateTime |
| status | String |

---

# 2.2. Khóa chính (Primary Key)

| Bảng | Primary Key |
|------|-------------|
| Student | id |
| Workshop | id |
| Registration | id |

---

# 2.3. Khóa ngoại (Foreign Key)

### Registration

- student_id → Student.id

- workshop_id → Workshop.id

Khóa ngoại giúp đảm bảo dữ liệu đăng ký luôn tham chiếu đến sinh viên và workshop hợp lệ.

---

# 2.4. Quan hệ giữa các bảng

Quan hệ giữa các bảng được thiết kế như sau:

```
Student
   │
   │ 1
   │
   │
   N
Registration
   N
   │
   │
   │ 1
Workshop
```

Tương đương:

```
Student
      N
       \
        \
     Registration
        /
       /
      N
Workshop
```

Hay có thể hiểu:

```
Student
        N -------- N
           Workshop

Thông qua bảng Registration
```

---

# 2.5. Loại quan hệ

### Student → Registration

Quan hệ **1 - N**

Một sinh viên có thể đăng ký nhiều workshop.

---

### Workshop → Registration

Quan hệ **1 - N**

Một workshop có nhiều lượt đăng ký.

---

### Student ↔ Workshop

Quan hệ **N - N**

Được liên kết thông qua bảng trung gian **Registration**.

---

# 2.6. Quy tắc nghiệp vụ

Hệ thống áp dụng các quy tắc sau:

- Mã sinh viên phải duy nhất.
- Email phải duy nhất.
- Workshop chỉ cho phép đăng ký khi trạng thái là **OPEN**.
- Không cho phép đăng ký trùng.
- Không cho phép đăng ký khi workshop đã đủ số lượng.
- Không cho phép đăng ký workshop đã bắt đầu.
- Không cho phép sinh viên có trạng thái **INACTIVE** đăng ký.
- Khi sinh viên hủy đăng ký sẽ chuyển trạng thái Registration thành **CANCELLED**, không xóa dữ liệu để phục vụ thống kê.

---

# 2.7. Kiến trúc hệ thống

```
Client
    │
    ▼
FastAPI Router
    │
    ▼
Service Layer
    │
    ▼
SQLAlchemy ORM
    │
    ▼
MySQL Database
```

Trong đó:

- **Router**: Tiếp nhận HTTP Request.
- **Service**: Xử lý nghiệp vụ.
- **Models**: Định nghĩa bảng dữ liệu.
- **Schemas**: Kiểm tra dữ liệu đầu vào và đầu ra.
- **Database**: Quản lý kết nối MySQL.

---

# 2.8. Cấu trúc thư mục dự án

```
workshop_management/
│
├── app/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── service.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

# Kết luận

Hệ thống được thiết kế theo mô hình phân lớp (Layered Architecture), sử dụng FastAPI kết hợp SQLAlchemy ORM và MySQL. Việc chuẩn hóa dữ liệu thành ba bảng **Student**, **Workshop** và **Registration** giúp loại bỏ dư thừa dữ liệu, đảm bảo toàn vẹn tham chiếu và hỗ trợ quản lý đăng ký workshop một cách hiệu quả, dễ mở rộng và bảo trì.