class Date:
    def __init__(self, d=1, m=1, y=2000):
        self.day = d
        self.month = m
        self.year = y

    def nhap(self):
        self.day = int(input("Ngày: "))
        self.month = int(input("Tháng: "))
        self.year = int(input("Năm: "))

    def xuat(self):
        print(f"{self.day:02d}/{self.month:02d}/{self.year}")

    def la_nam_nhuan(self):
        y = self.year
        return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

    def so_ngay_trong_thang(self):
        if self.month in [1, 3, 5, 7, 8, 10, 12]:
            return 31
        elif self.month in [4, 6, 9, 11]:
            return 30
        elif self.month == 2:
            return 29 if self.la_nam_nhuan() else 28

    def ngay_ke_tiep(self):
        d, m, y = self.day, self.month, self.year
        d += 1
        if d > self.so_ngay_trong_thang():
            d = 1
            m += 1
            if m > 12:
                m = 1
                y += 1
        return Date(d, m, y)