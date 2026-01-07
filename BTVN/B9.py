class TuGiac:
    def __init__(self, a, b, c, d):
        self.a = a; self.b = b; self.c = c; self.d = d

    def chu_vi(self):
        return self.a + self.b + self.c + self.d


class HinhBinhHanh(TuGiac):
    def __init__(self, day, ben, chieu_cao):
        super().__init__(day, ben, day, ben)
        self.day = day
        self.ben = ben
        self.chieu_cao = chieu_cao

    def dien_tich(self):
        return self.day * self.chieu_cao


class HinhChuNhat(HinhBinhHanh):
    def __init__(self, dai, rong):
        super().__init__(dai, rong, rong)
        self.dai = dai
        self.rong = rong

    def dien_tich(self):
        return self.dai * self.rong


class HinhVuong(HinhChuNhat):
    def __init__(self, canh):
        super().__init__(canh, canh)
        self.canh = canh