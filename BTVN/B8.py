class NhanVien:
    def __init__(self):
        self.ho_ten = ""
        self.ngay_sinh = Date()
        self.ngay_vao_cty = Date()

    def nhap(self):
        self.ho_ten = input("Nhập họ tên: ")
        print("→ Ngày sinh:")
        self.ngay_sinh.nhap()
        print("→ Ngày vào công ty:")
        self.ngay_vao_cty.nhap()

    def xuat(self):
        print(f"Họ tên: {self.ho_ten}")
        print("Ngày sinh: ", end="")
        self.ngay_sinh.xuat()
        print("Ngày vào công ty: ", end="")
        self.ngay_vao_cty.xuat()