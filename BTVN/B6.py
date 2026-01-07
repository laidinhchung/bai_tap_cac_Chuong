class Stack:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.data = []

    def push(self, value):
        if len(self.data) < self.capacity:
            self.data.append(value)
        else:
            print("Stack đầy!")

    def pop(self):
        if self.data:
            return self.data.pop()
        else:
            print("Stack rỗng!")

    def in_noi_dung(self):
        if not self.data:
            print("Ngăn xếp rỗng.")
        else:
            print(" Nội dung ngăn xếp (từ đáy → đỉnh):")
            for item in self.data:
                print(item)