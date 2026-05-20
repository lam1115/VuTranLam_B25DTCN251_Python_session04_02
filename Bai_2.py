revenue = ""
count = 0
total = 0
for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu ngày thứ {i}: "))
    total = total + revenue
    if revenue > 5000000:
        count = count + 1

print(f"Doanh thu trung bình: {total / 7}")
print(f"Số ngày đạt doanh thu trên 5000000: {count} ngày")
