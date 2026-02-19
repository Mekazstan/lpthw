# With keyword is a way to wrap the excution of a code around a context to ensure cleanup happens even if code crashes e.g. Closing a file after being used [SMART HELPER THAT HANDLES SETUP & CLEANUP]

"""
When to use with keyword
- Files # File is automatically closed!
- Database connections # Connection is automatically closed!
- Thread # Lock is automatically released!
- Network connections # Socket is automatically closed!

Objects that work with with are called context managers. They have two special methods:

__enter__(): Sets things up (runs at the start)

__exit__(): Cleans things up (runs at the end)

[Weather the object is built by you or a python built in object as long as it has the enter & exit method it can be considered a context manager]
"""

filename = "test_file.txt"
with open(filename, 'w') as f:
    f.write("Hello World")

class Something:
    
    def __enter__(self):
        print("Setting up resource...")
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Cleaning up resource...")
        
    def do_something(self):
        print("Do something...")
        
with Something() as resource:
    resource.do_something()

######################################################

# Yield keyword is like a pause button for functions so with it functions becomes generators producing sequence of results over time instead of all at once. Thereby, optimizing the systems memory

"""
When to use yield keyword
- Processing / reading large datasets (files, databases, logs) for batch processing
- Pipeline processing
- Streaming data
- Infinite sequences (sensors, streams, mathematical sequences)
"""

def simple_counter():
    print("Starting!")
    yield 1
    print("After first yield")
    yield 2
    print("After second yield")
    yield 3
    print("Done!")

# Create the generator
counter = simple_counter()

# Get values one by one
print(next(counter))  # Prints: Starting! \n 1
print(next(counter))  # Prints: After first yield \n 2
print(next(counter))  # Prints: After second yield \n 3


######################################################

# Run string as code for Dynamic code execution
code_string = "print('Hello from inside a string!')"
exec(code_string)
