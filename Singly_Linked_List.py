class Node:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.next = None


class Student:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, roll, name, marks):
        new = Node(roll, name, marks)

        new.next = self.head
        self.head = new

    # Insert at end
    def insert_end(self, roll, name, marks):
        new = Node(roll, name, marks)

        if self.head is None:
            self.head = new
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new

    # Insert at specific position
    def insert_position(self, roll, name, marks, pos):
        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_begin(roll, name, marks)
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                break
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new = Node(roll, name, marks)
        new.next = temp.next
        temp.next = new

    # Delete using roll number
    def delete(self, roll):
        temp = self.head

        if temp is None:
            print("List Empty")
            return

        if temp.roll == roll:
            self.head = temp.next
            print("Student Deleted")
            return

        while temp.next is not None:
            if temp.next.roll == roll:
                temp.next = temp.next.next
                print("Student Deleted")
                return

            temp = temp.next

        print("Student Not Found")

    # Search using roll number
    def search(self, roll):
        temp = self.head

        while temp is not None:
            if temp.roll == roll:
                print(temp.roll, temp.name, temp.marks)
                return

            temp = temp.next

        print("Student Not Found")

    # Display all students
    def display(self):
        temp = self.head

        if temp is None:
            print("List Empty")
            return

        while temp is not None:
            print(temp.roll, temp.name, temp.marks)
            temp = temp.next

    # Highest marks
    def highest(self):
        if self.head is None:
            print("List Empty")
            return

        temp = self.head
        high = self.head

        while temp is not None:
            if temp.marks > high.marks:
                high = temp

            temp = temp.next

        print("Highest:", high.roll, high.name, high.marks)


# Main program

s = Student()

s.insert_end(101, "Rahul", 75)
s.insert_end(102, "Priya", 90)
s.insert_begin(103, "Amit", 80)

print("All Students:")
s.display()

print("Search Student:")
s.search(102)

s.delete(101)

s.insert_position(104, "Neha", 85, 2)

print("Updated List:")
s.display()

s.highest()