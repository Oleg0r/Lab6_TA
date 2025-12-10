class MyIterator:
    def __init__(self, data, condition):
        self.data = data
        self.condition = condition
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        
        element = self.data[self.index]
       
        if not self.condition(element):
            raise StopIteration
        
        self.index += 1
        return element


print("Example 1: List")
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
iterator = MyIterator(numbers, lambda x: x < 5)

print("Data:", numbers)
print("Result (stop at >= 5):")
for num in iterator:
    print(num, end=" ")
print("\n")


print("Example 2: String")
text = "Hello World"
iterator = MyIterator(list(text), lambda x: x != ' ')

print("Data:", text)
print("Result (stop at space):")
for char in iterator:
    print(char, end="")
print("\n")