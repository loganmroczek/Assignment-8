class Contact:
    '''
    Contact class to represent a contact with a name and number.
    Attributes:
        name (str): The name of the contact.
        number (str): The phone number of the contact.
    '''
    def __init__(self, name, number):
        self.name = name
        self.number = number
    
    def __str__(self):
        return f"{self.name}: {self.number}"


class Node:
    '''
    Node class to represent a single entry in the hash table.
    Attributes:
        key (str): The key (name) of the contact.
        value (Contact): The value (Contact object) associated with the key.
        next (Node): Pointer to the next node in case of a collision.
    '''
    def __init__(self, key, value, next=None):
        self.key = key
        self.value = value
        self.next = next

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
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
    
    def hash_function(self, key):
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size
    
    def insert(self, key, number):
        index = self.hash_function(key)
        current =  self.data[index]
		
        if self.data[index] is None:
            self.data[index] = Node(key, Contact(key, number))
            return

        while current: 
            if current.key == key: 
                current.value.number = number
                return

            if current.next is None: 
                break
        
            current = current.next
            
        current.next = Node(key, Contact(key, number))
    
    def search(self, key):
        index = self.hash_function(key)
        current = self.data[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next
        
        return None

    def print_table(self):
        for i in range(len(self.data)):
            current = self.data[i]
            print(f"Index {i}: ", end="")
            
            if current is None:
                print("Empty")
            
            while current:
                print(f"- {current.value} ", end="")

                if current.next is None:
                    print()
                    break

                current = current.next

# Test your hash table implementation here.  
# Contact test
contact_1 = Contact("Riley", "123-456-7890")
print(contact_1.name) # Riley
print(contact_1.number) # 123-456-7890 
print(contact_1) # Riley: 123-456-7890

# Node test
node_1 = Node(contact_1.name, contact_1)
print(node_1.key) # Riley 
print(node_1.value) # Riley: 123-456-7890 
print(node_1.next) # None 

# Hash test
table = HashTable(10)
table.print_table()
print()

# Add some values
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")
# Print the new table structure 
table.print_table()
print()

# Search for a value
contact = table.search("John") 
print("\nSearch result:", contact)  # Search result: John: 909-876-1234 
print()

# Edge Case #1 - Hash Collisons (assuming these hash to the same index) 
table.insert("Amy", "111-222-3333") 
table.insert("May", "222-333-1111")  # May collide with Amy depending on hash function 
table.print_table()
print()

# Edge Case #2 - Duplicate Keys 
table.insert("Rebecca", "999-444-9999")  # Should update Rebecca's number 
table.print_table()
print()

# Edge Case #3 - Searching for a value not in the table
print(table.search("Chris")) # None

"""
Design Memo:

    Why is a hash table the right structure for fast lookups?
    How did you handle collisions?
    When might an engineer choose a hash table over a list or tree?

A hash table is the right structure for fast lookups because it allows for O(1) average time complexity lookups by mapping a key to an index in a list using a hash 
function. This means the key can be used to immediately calculate the index of the object, allowing for retrieval, which is significantly faster than iterating through 
a list or a tree to find the object.

I handled collisions by making each index a linked list so that multiple objects can map to the same index without overriding each other. The first node to map to that
index becomes the head, and you can iterate through the nodes by referring to the next pointer on each node. This approach to handling collisions degrades the worst-case
 scenario time complexity to O(n) if every object were to map to the same index, but that is very unlikely to happen with a good hash function.

An engineer might choose a hash table over a list or tree when fast lookups are needed, and order does not matter. Its purpose is to make the retrival of values efficient,
so an inventory system, or employee/student database where you need to quickly retrieve records based on an ID, are good use cases for it. If you need to retain order, a 
list or tree would be a better data structure. Another consideration is that hash tables do not typically allow duplicate values, so if that is something you need, it would 
be better to consider a different data structure.
"""