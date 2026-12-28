class Student:
    def __init__(self):
        self.roll_no = []

    def insert(self, data):
        self.roll_no.append(data)

    def search(self, key):
        low = 0
        high = len(self.roll_no) - 1

        while low <= high:
            mid = (low + high) // 2

            if self.roll_no[mid] == key:
                return True

            elif key < self.roll_no[mid]:
                high = mid - 1

            else:
                low = mid + 1

        return False


s = Student()

s.insert(10)
s.insert(20)
s.insert(30)
s.insert(40)
s.insert(50)

key = int(input("Enter roll number: "))

if s.search(key):
    print("Student Found")
else:
    print("Student Not Found")