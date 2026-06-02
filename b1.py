# 1Phân tích lỗi
# Câu 1:
# calculate_final_price(100000, 15000, 0.1)
# price = 100000
# discount = 15000
# shipping_fee = 0.1
# Câu 2:
# Công thức bị tính thành:
# 100000 - (100000 * 15000) + 0.1
# Do 15000 bị coi là tỷ lệ giảm giá nên kết quả ra số âm rất lớn.
# Câu 3:
# final_payment = order_total + 5000 gây lỗi vì order_total là None, không thể cộng với số nguyên.
# Câu 4:
# order_total = None vì hàm không có lệnh return, Python mặc định trả về None.
# Câu 5:
# print(total): chỉ hiển thị kết quả.
# return total: trả kết quả về cho biến hoặc hàm khác sử dụng.
# Câu 6:
# Thêm return total vào hàm và gọi hàm đúng thứ tự tham số:


# calculate_final_price(100000, 0.1, 15000)
# Sửa lỗi và hoàn chỉnh hàm:
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total


order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)
