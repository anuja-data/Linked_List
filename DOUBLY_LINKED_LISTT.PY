# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)

        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node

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
            new_node.prev = temp

    # Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

            if self.head is not None:
                self.head.prev = None

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty")

        elif self.head.next is None:
            self.head = None

        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.prev.next = None

    # Search element
    def search(self, value):
        temp = self.head

        while temp:
            if temp.data == value:
                print("Element found")
                return

            temp = temp.next

        print("Element not found")

    # Display forward
    def display_forward(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # Display backward
    def display_backward(self):
        temp = self.head

        if temp is None:
            print("List is empty")
            return

        while temp.next:
            temp = temp.next

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")


# Main program
dll = DoublyLinkedList()

while True:
    print("\n--- DOUBLY LINKED LIST ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Delete from Beginning")
    print("4. Delete from End")
    print("5. Search")
    print("6. Display Forward")
    print("7. Display Backward")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        dll.insert_begin(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        dll.insert_end(data)

    elif choice == 3:
        dll.delete_begin()

    elif choice == 4:
        dll.delete_end()

    elif choice == 5:
        value = int(input("Enter value: "))
        dll.search(value)

    elif choice == 6:
        dll.display_forward()

    elif choice == 7:
        dll.display_backward()

    elif choice == 8:
        print("Program ended")
        break

    else:
        print("Invalid choice")
