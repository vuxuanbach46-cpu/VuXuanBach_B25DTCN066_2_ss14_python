# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    global total_points
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)

# biến total_points  là biến toàn cục vì nó được khai báo ở đầu và ở ngoài hàm
# Vì trong hàm ở python có cơ chế che khuất , nếu dùng toán tử = ở trong hàm nó sẽ tự động biến biến đáy thành biến cục bộ
#  nếu chỉ đọc mà k dùng đến toàn tử gán thì k bị lỗi
#  dùng từ khóa gloable để xóa phạm vi hoạt động của biến
