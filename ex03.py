"""
PHẦN 1: BÁO CÁO PHÂN TÍCH

1. Input của bài toán:
   - Danh sách sinh viên có sẵn (students), mỗi sinh viên gồm: id, name, status.
   - Không có path parameter, query parameter, request body.

2. Output mong muốn:
   - Một JSON object gồm 2 trường:
     + message: thông báo mô tả kết quả.
     + data: danh sách sinh viên có status == "active".
   - Nếu không có sinh viên active, data trả về [] và message báo "Không có sinh viên đang học".

3. Điều kiện xác định sinh viên đang học:
   - status == "active".

4. Các bước xử lý API GET /students/active:
   - Bước 1: Nhận request GET tới /students/active.
   - Bước 2: Duyệt qua danh sách students, lọc ra các sinh viên có status == "active".
   - Bước 3: Kiểm tra danh sách kết quả sau khi lọc:
       + Nếu rỗng -> trả về message "Không có sinh viên đang học", data = [].
       + Nếu có dữ liệu -> trả về message "Danh sách sinh viên đang học", data = danh sách đã lọc.
   - Bước 4: Trả kết quả JSON về cho client.
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"},
]


@app.get("/students/active")
def get_active_students():
    active_students = [s for s in students if s["status"] == "active"]

    if not active_students:
        return {"message": "Không có sinh viên đang học", "data": []}

    return {"message": "Danh sách sinh viên đang học", "data": active_students}