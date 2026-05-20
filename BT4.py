# Input: số lượng nhân sự mới (string )

# Output:
# - thông báo lỗi nếu nhập số <= 0
# - thông báo ghi nhận thành công nếu số > 0


employee_count = 0

while employee_count <= 0:
    employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if employee_count <= 0:
        print("LỖI: Số lượng nhân sự phải lớn hơn 0. Vui lòng nhập lại!")

print("Ghi nhận thành công")
print("Số lượng nhân sự mới:", employee_count)