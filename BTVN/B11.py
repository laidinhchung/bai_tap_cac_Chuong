import math

class TamGiac:
    def __init__(self, a, b, c):
        self.a = a; self.b = b; self.c = c

    def chu_vi(self):
        return self.a + self.b + self.c

    def dien_tich(self):
        p = self.chu_vi() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))


class TamGiacVuong(TamGiac):
    def __init__(self, a, b):
        c = math.sqrt(a*a + b*b)
        super().__init__(a, b, c)


class TamGiacCan(TamGiac):
    def __init__(self, canh_day, canh_bang):
        super().__init__(canh_day, canh_bang, canh_bang)


class TamGiacDeu(TamGiac):
    def __init__(self, canh):
        super().__init__(canh, canh, canh)