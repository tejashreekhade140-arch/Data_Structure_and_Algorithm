class Node:
    def __init__(self, no, type):
        self.no = no
        self.type = type
        self.prev = None
        self.next = None


class Train:
    def __init__(self):
        self.head = None

    # Add at beginning
    def add_begin(self, no, type):
        new = Node(no, type)

        if self.head is None:
            self.head = new
            return

        new.next = self.head
        self.head.prev = new
        self.head = new

    # Add at end
    def add_end(self, no, type):
        new = Node(no, type)

        if self.head is None:
            self.head = new
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new
        new.prev = temp

    # Add after specific coach
    def add_after(self, coach_no, no, type):
        temp = self.head

        while temp is not None:
            if temp.no == coach_no:
                new = Node(no, type)

                new.next = temp.next
                new.prev = temp

                if temp.next is not None:
                    temp.next.prev = new

                temp.next = new
                return

            temp = temp.next

        print("Coach Not Found")

    # Delete coach
    def delete(self, no):
        temp = self.head

        if temp is None:
            print("Train Empty")
            return

        while temp is not None:
            if temp.no == no:

                # First coach
                if temp == self.head:
                    self.head = temp.next

                    if self.head is not None:
                        self.head.prev = None

                else:
                    temp.prev.next = temp.next

                    if temp.next is not None:
                        temp.next.prev = temp.prev

                print("Coach Deleted")
                return

            temp = temp.next

        print("Coach Not Found")

    # Search coach
    def search(self, no):
        temp = self.head

        while temp is not None:
            if temp.no == no:
                print(temp.no, temp.type)
                return

            temp = temp.next

        print("Coach Not Found")

    # Forward display
    def display(self):
        temp = self.head

        if temp is None:
            print("Train Empty")
            return

        while temp is not None:
            print(temp.no, temp.type)
            temp = temp.next

    # Reverse display
    def reverse(self):
        temp = self.head

        if temp is None:
            print("Train Empty")
            return

        while temp.next is not None:
            temp = temp.next

        while temp is not None:
            print(temp.no, temp.type)
            temp = temp.prev

    # Count coaches
    def count(self):
        temp = self.head
        c = 0

        while temp is not None:
            c = c + 1
            temp = temp.next

        print("Total Coaches:", c)


# Main program

t = Train()

t.add_end(101, "AC")
t.add_end(102, "Sleeper")
t.add_begin(103, "General")

t.add_after(101, 104, "AC")

print("Forward:")
t.display()

print("Reverse:")
t.reverse()

print("Search:")
t.search(102)

t.delete(101)

print("Updated Train:")
t.display()

t.count()