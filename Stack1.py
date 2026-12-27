class Parking:
    def __init__(self, capacity):
        self.stack = []
        self.capacity = capacity

    # Check empty
    def is_empty(self):
        return len(self.stack) == 0

    # Check full
    def is_full(self):
        return len(self.stack) == self.capacity

    # Park vehicle
    def push(self, no, name):
        if self.is_full():
            print("Parking Full")
            return

        self.stack.append([no, name])
        print("Vehicle Parked")

    # Remove vehicle
    def pop(self):
        if self.is_empty():
            print("Parking Empty")
            return

        vehicle = self.stack.pop()
        print("Vehicle Removed:", vehicle)

    # Display vehicles
    def display(self):
        if self.is_empty():
            print("Parking Empty")
            return

        for i in range(len(self.stack)-1, -1, -1):
            print(self.stack[i])

    # Count vehicles
    def count(self):
        print("Total Vehicles:", len(self.stack))

    # Display top vehicle
    def peek(self):
        if self.is_empty():
            print("Parking Empty")
            return

        print("Top Vehicle:", self.stack[-1])


# Main program

p = Parking(3)

p.push("MH01", "Rahul")
p.push("MH02", "Priya")
p.push("MH03", "Amit")

p.push("MH04", "Neha")

print("Parked Vehicles:")
p.display()

p.peek()

p.pop()

p.count()