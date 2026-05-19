# ở phương trình trên hệ thống đã dùng sai toán tử, vì trong trường hợp này phải sử dụng toán tử   'AND'  chứ không phải 'OR'  . Vì toán tử OR đúng khi một tỏng 2 điều kiện đúng nhưng trong trường hợp này hệ thống bắt buộc cả hai truuongwf hợp phải đúng mới được hiến máu.

# dò luông fthucwj thi diễn ra khi gặp một điều kiện đúng nó sẽ thực thi ngay khối lệnh đó và bỏ qua toàn bộ các nhánh phía sau, nếu khối lệnh đều sai nó sẽ thực hiện lệnh else.

# Sự khác biệt giữa and và or
# AND: THỰC KHI CẢ  hai điều kiện đều đúng
# OR: thực hiện khi một trong hai điều kiện đúng

print("---- BLOOD DONOR SCREENING SYSTEM ----")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    if donor_age < 18 and donor_weight < 50:
        print("Chưa đủ tuổi và cân nặng chưa đạt")
    elif donor_age < 18:
        print("Chưa đủ tuổi")
    elif donor_weight < 50:
        print("Cân nặng chưa đạt")
