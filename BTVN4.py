"""
Input:
số lượng chi nhánh (int)
số học viên (int)
Output: Trạng thái đánh giá sĩ số của từng lớp học hoặc thông báo lỗi tương ứng

Luồng chương trình:
Bước 1: Nhập số lượng chi nhánh rồi ta dùng vòng lặp for chạy theo số chi nhánh
Bước 2: Với mỗi chi nhánh, dùng một vòng lặp for chạy cố định 2 lần
Bước 3: Trong mỗi lớp học, dùng vòng lặp while True để xử lý việc nhập dữ liệu và bát người dùng nhập lại
Bước 4: Kiểm tra 
Nếu số học viên < 0: In thông báo yêu cầu nhập lại rồi dùng lệnh continue nhằm bắt người dùng nhập lại 
Nếu số học viên == 0: In thông báo vắng toàn bộ, sau đó dùng break để thoát vòng lặp while 
Bước 5: Nếu dữ liệu trên hợp lệ  
Nếu số lượng học sinh >= 20: In trạng thái ổn định.
Nếu < 20: In trạng thái cần nhắc nhở theo dõi.
Sau khi in xong, dùng break để kết thúc việc nhập của lớp hiện tại
"""
branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\n--- Chi nhánh {branch} ---")
    
    for classroom in range(1, 3):
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))
            
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
                
            if student_count == 0:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break
                
            if student_count >= 20:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
            else:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")
                
            break