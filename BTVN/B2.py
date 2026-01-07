class ThiSinh:
    def __init__(self, ho_ten="", toan=0.0, ly=0.0, hoa=0.0):
        self.ho_ten = ho_ten
        self.toan = toan
        self.ly = ly
        self.hoa = hoa

    def nhap(self):
        self.ho_ten = input("Nhập họ tên thí sinh: ")
        self.toan = float(input("Nhập điểm Toán: "))
        self.ly = float(input("Nhập điểm Lý: "))
        self.hoa = float(input("Nhập điểm Hóa: "))

    def tong_diem(self):
        return self.toan + self.ly + self.hoa

    def xuat(self):
        print(f"{self.ho_ten:20} | Toán: {self.toan:4.1f} | Lý: {self.ly:4.1f} | Hóa: {self.hoa:4.1f} | Tổng: {self.tong_diem():4.1f}")


# ============================
# Chương trình chính
# ============================
if __name__ == "__main__":
    danh_sach = []
    n = int(input("Nhập số lượng thí sinh: "))

    for i in range(n):
        print(f"\n Nhập thông tin thí sinh thứ {i+1}:")
        ts = ThiSinh()
        ts.nhap()
        danh_sach.append(ts)

    print("\n📋 DANH SÁCH THÍ SINH:")
    for ts in danh_sach:
        ts.xuat()

    # Sắp xếp theo tổng điểm giảm dần
    danh_sach.sort(key=lambda t: t.tong_diem(), reverse=True)

    # Lọc danh sách trúng tuyển
    diem_chuan = 20
    trung_tuyen = [ts for ts in danh_sach if ts.tong_diem() >= diem_chuan]

    print(f"\n DANH SÁCH TRÚNG TUYỂN (điểm chuẩn = {diem_chuan}):")
    if trung_tuyen:
        for ts in trung_tuyen:
            ts.xuat()
    else:
        print(" Không có thí sinh nào trúng tuyển.")