class Contact:
    '''
    Contact class to represent a contact with a name and number.
    Attributes:
        name (str): The name of the contact.
        number (str): The phone number of the contact.
    '''
    
    def __init__(self, name: str, number: str):
        self.name   = str(name)
        self.number = str(number)

    def __str__(self) -> str:
        return f"{self.name}: {self.number}"

class Node:
    '''
    Node class to represent a single entry in the hash table.
    Attributes:
        key (str): The key (name) of the contact.
        value (Contact): The value (Contact object) associated with the key.
        next (Node): Pointer to the next node in case of a collision.
    '''
    def __init__ (self, key: str, value: Contact):
        self.key = key
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.key!r}, {self.value!r})"

class HashTable:
    '''
    HashTable class to represent a hash table for storing contacts.
    Attributes:
        size (int): The size of the hash table.
        data (list): The underlying array to store linked lists for collision handling.
    Methods:
        hash_function(key): Converts a string key into an array index.
        insert(key, value): Inserts a new contact into the hash table.
        search(key): Searches for a contact by name.
        print_table(): Prints the structure of the hash table.
    '''
    
    def __init__(self, size: int = 10):
        if size <= 0:
            raise ValueError("HashTable size must be positive.")
        self.size = size
        self.data = [None] * size
    
    def hash_function(self, key: str) -> int:
        h = 5381
        for c in key.lower():
            h = ((h << 5) + h) + ord(c)
        return h % self.size
    
    def insert(self, key: str, number: str) -> None:
        contact = Contact(key, number)
        idx = self.hash_function(key)

        head = self.data[idx]
        curr = head
        
        while curr:
            if curr.key == key:
                curr.value = contact
                return
            curr = curr.next

        new_node = Node(key, contact)
        new_node.next = head
        self.data[idx] = new_node
    
    def search(self, key: str):
        idx = self.hash_function(key)
        curr = self.data[idx]
        while curr:
            if curr.key == key:
                return curr.value
            curr = curr.next
        return None
    
    def print_table(self) -> None:
        for i in range(self.size):
            curr = self.data[i]
            if not curr:
                print(f"Index {i}: Empty")
            else:
                parts = []
                while curr:
                    parts.append(f"- {curr.value}")
                    curr = curr.next
                print(f"index {i}: " + " ".join(parts))
    
if __name__ == "__main__":
        table = HashTable(10)
        table.print_table()
        print()

        table.insert("John", "909-876-1234")
        table.insert("Rebecca", "111-555-0002")
        table.print_table()
        print()

        contact = table.search("John")
        print("Search result:", contact)
        print()

        table.insert("Amy", "111-222-3333")
        table.insert("May", "222-333-1111")
        table.print_table()
        print()

        table.insert("Rebecca", "999-444-9999")
        table.print_table()
        print()

        print("Search result:", table.search("Chris"))