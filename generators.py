# Yield creates a generator object like a machine that knows how to create a value but yet doesn't produces it until it's being asked to.

# def gen_values():
#     yield 1
#     yield 2
#     yield 3
    
# # This returns the generator object
# gen_values_obj = gen_values()
# print(gen_values_obj)

# for value in gen_values_obj:
#     print(value)

def gen_even_nums(start: int, end: int) -> any:
    for i in range(start, end + 1):
        if i % 2 == 0:
            yield i
        
for i in gen_even_nums(1, 10):
    print(i)