class Stack:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.data = []

    def isEmpty(self):
        return len(self.data) == 0

    def isFull(self):
        return len(self.data) == self.capacity

    def push(self, value):
        if self.isFull():
            print(" Ngăn xếp đã đầy, không thể push.")
        else:
            self.data.append(value)
            print(f" Đã push {value} vào ngăn xếp.")

    def pop(self):
        if self.isEmpty():
            print(" Ngăn xếp rỗng, không thể pop.")
            return None
        else:
            value = self.data.pop()
            print(f" Đã pop {value} khỏi ngăn xếp.")
            return value

    def top(self):
        if self.isEmpty():
            print(" Ngăn xếp rỗng.")
            return None
        return self.data[-1]

    def dem(self):
        """Đếm số phần tử trong ngăn xếp."""
        return len(self.data)

    def __str__(self):
        return f"Stack: {self.data}"


# ============================
# Chương trình chính
# ============================
if __name__ == "__main__":
    stack = Stack(capacity=5)

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("\n Ngăn xếp hiện tại:", stack)
    print(f" Số phần tử trong ngăn xếp: {stack.dem()}")

    stack.pop()
    print(f" Số phần tử sau khi pop: {stack.dem()}")