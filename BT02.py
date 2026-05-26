
# Xác định toán tử logic đang bị sử dụng sai.
# Dò luồng thực thi (trace code) với test case: donor_age = 16, donor_weight = 55.
# Giải thích sự khác biệt giữa toán tử and và or.

# toán tử logic đang bị sử dụng sai là or
# vì or sẽ trả về đúng khi 1 trong 2 điều kiện thỏa mãn khi đó dù cho có 1 trong 2 điều kiện là tuổi tác hoặc câng nặng là hợp lệ thì vẫn sẽ trả về kết quả ELIGIBLE vì thế dẫn đến kết quả bị sai, thay toán tử or bằng toán tử and thì sẽ khắc phục được

print("---- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else: 
    print("Result: NOT ELIGIBLE. Thank you for your interest.")