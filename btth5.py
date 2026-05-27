total_revenue = 0
bill_count = 0
large_bill_count = 0
customer = 1

while True:
    bill_value = int(input(f"\nKhách hàng {customer} - Nhập giá trị hóa đơn: "))

    total_revenue += bill_value

    bill_count += 1

    if bill_value >= 1000000:
        large_bill_count += 1

    choice = input("Có muốn nhập tiếp không? (C/K): ")

    if choice == "K" or choice == "k":
        break

    customer += 1

if bill_count > 0:
    large_bill_rate = (large_bill_count / bill_count) * 100
else:
    large_bill_rate = 0

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print("Tổng số hóa đơn đã xử lý:", bill_count, "hóa đơn.")
print("Tổng doanh thu ngày hôm nay:", format(total_revenue, ","), "VND.")
print("Số hóa đơn lớn (>= 1,000,000 VND):", large_bill_count, "hóa đơn.")
print("Tỷ lệ hóa đơn lớn đạt:", large_bill_rate, "% trên tổng số đơn hàng.")