class PhanSo:
    def __init__(self, tu=0, mau=1):
        self.tu = tu
        self.mau = mau

    def nhap(self):
        self.tu = int(input("Nhập tử số: "))
        while True:
            self.mau = int(input("Nhập mẫu số (≠ 0): "))
            if self.mau != 0:
                break
            else:
                print(" Mẫu số không được bằng 0. Nhập lại!")

    def hop_le(self):
        return self.mau != 0

    def xuat(self):
        # Rút gọn dấu âm nếu có
        if self.mau < 0:
            self.tu = -self.tu
            self.mau = -self.mau

        # In phân số
        if self.mau == 1:
            print(f"Phân số: {self.tu}")
        else:
            print(f"Phân số: {self.tu}/{self.mau}")


# ============================
# Chương trình chính
# ============================
if __name__ == "__main__":
    ps = PhanSo()
    ps.nhap()
    if ps.hop_le():
        print(" Phân số hợp lệ.")
        ps.xuat()
    else:
        print(" Phân số không hợp lệ.")