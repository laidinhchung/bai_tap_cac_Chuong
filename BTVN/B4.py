class Stack:
    def __init__(self, capacity=5):
        self.capacity = capacity        # Sức chứa tối đa của ngăn xếp
        self.data = []                  # Danh sách để lưu phần tử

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
            print(" Ngăn xếp rỗng, không có phần tử trên đỉnh.")
            return None
        return self.data[-1]

    def __str__(self):
        return f"Stack: {self.data}"


# ============================
# Chương trình chính
# ============================
if __name__ == "__main__":
    stack = Stack(capacity=5)
    while True:
        print("\n--- MENU STACK ---")
        print("1. Push")
        print("2. Pop")
        print("3. Xem phần tử đỉnh")
        print("4. Kiểm tra rỗng")
        print("5. Kiểm tra đầy")
        print("6. Xem ngăn xếp")
        print("0. Thoát")

        choice = input("Chọn: ")
        if choice == "1":
            val = input("Nhập giá trị push: ")
            stack.push(val)
        elif choice == "2":
            stack.pop()
        elif choice == "3":
            print("Phần tử đỉnh:", stack.top())
        elif choice == "4":
            print("Rỗng:", stack.isEmpty())
        elif choice == "5":
            print("Đầy:", stack.isFull())
        elif choice == "6":
            print(stack)
        elif choice == "0":
            break
        else:
            print(" Lựa chọn không hợp lệ.")