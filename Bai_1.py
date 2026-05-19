heart_rate = int(input("Nhap nhip tim cua benh nhan (bpm): "))

if heart_rate > 140:
    print("[Uu tien]: DO - Tim dap qua nhanh. Can cap cuu ngay lap tuc.")
elif heart_rate > 130:
    print("[Uu tien]: DO - Nguy kich, can cap cuu ngay.")
elif heart_rate > 120:
    print("[Uu tien]: VANG - Bat thuong, can theo doi sat.")
elif heart_rate > 60:
    print("[Uu tien]: XANH LA - On dinh, cho theo thu tu.")
else:
    print("[Uu tien]: XANH DUONG - Nhip tim cham, can kiem tra them.")

print("Tien trinh phan loai hoan thanh.")