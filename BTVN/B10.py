import math

class Diem:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y


class Elip(Diem):
    def __init__(self, x, y, ban_truc_lon, ban_truc_nho):
        super().__init__(x, y)
        self.a = ban_truc_lon
        self.b = ban_truc_nho

    def dien_tich(self):
        return math.pi * self.a * self.b


class DuongTron(Elip):
    def __init__(self, x, y, r):
        super().__init__(x, y, r, r)
        self.r = r