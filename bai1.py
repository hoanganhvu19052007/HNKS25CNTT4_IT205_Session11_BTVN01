# Code sau khi sửa
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info = list(product_info)
product_info[3] = 279000
product_info = tuple(product_info)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# Tuple product_info ban đầu có bao nhiêu phần tử?
# tuple product_info ban đầu có 4 phần tử

# Phần tử "SP001" đang nằm ở index nào?
# phần tử "SP001" đang nằm ở vị trí index 0

# Vì sao dòng sau lấy sai mã sản phẩm?
# product_code = product_info[1]
# vì mã sản phẩm đang nằm ở vị trí index 0 nên khi lấy ở vị trí index 1 là sai

# Phần tử "Áo polo nam" đang nằm ở index nào?
# Áo polo name đang nằm ở vị trí index 1

# Vì sao dòng sau lấy sai tên sản phẩm?
# product_name = product_info[2]
# vì tên sản phẩm đang nằm ở vị trí index 1 nên khi lấy ở vị trí index 2 là sai

# Vì sao dòng sau gây lỗi?
# product_length = product_info.length()
# vì trong python không có hàm length() để đếm số phần tử trong tuple, mà là dùng hàm len()

# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# Muốn đếm số phần tử trong tuple, cần dùng hàm len()

# Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# vì tuple là cấu trúc dữ liệu không cho phép sửa trực tiếp phần tử

# Tuple có cho phép sửa trực tiếp phần tử không?
# Tuple không cho phép sửa trực tiếp phần tử

# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# cần chuyển tuple thành list, cập nhật giá bán, sau đó chuyển thành dạng tuple.