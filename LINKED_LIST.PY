# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    # Insert at position
    def insert_position(self, data, pos):
        new_node = Node(data)

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head
        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node

    # Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            temp = self.head
            while temp.next.next:
                temp = temp.next
            temp.next = None

    # Delete by value
    def delete_value(self, data):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        if temp.data == data:
            self.head = temp.next
            return

        while temp.next:
            if temp.next.data == data:
                temp.next = temp.next.next
                return
            temp = temp.next

        print("Element not found")

    # Search element
    def search(self, data):
        temp = self.head

        while temp:
            if temp.data == data:
                print("Element found")
                return
            temp = temp.next

        print("Element not found")

    # Count nodes
    def count(self):
        temp = self.head
        total = 0

        while temp:
            total += 1
            temp = temp.next

        print("Total nodes:", total)

    # Reverse linked list
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    # Display linked list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main program
ll = LinkedList()

while True:
    print("\n----- LINKED LIST MENU -----")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Delete by Value")
    print("7. Search")
    print("8. Display")
    print("9. Count Nodes")
    print("10. Reverse")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        ll.insert_begin(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        ll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data: "))
        pos = int(input("Enter position: "))
        ll.insert_position(data, pos)

    elif choice == 4:
        ll.delete_begin()

    elif choice == 5:
        ll.delete_end()

    elif choice == 6:
        data = int(input("Enter value: "))
        ll.delete_value(data)

    elif choice == 7:
        data = int(input("Enter value: "))
        ll.search(data)

    elif choice == 8:
        ll.display()

    elif choice == 9:
        ll.count()

    elif choice == 10:
        ll.reverse()
        print("Linked List Reversed")

    elif choice == 11:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
