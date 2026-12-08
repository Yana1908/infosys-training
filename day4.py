f = open("data.txt", "w")
f.write("Hello Python\nWelcome to File Handling")
f.close()
f = open("data.txt", "r")
print(f.read())
f.close()


f = open("data.txt", "w")
f.write("Hello Python")
f.close()


f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

# f = open("image.jpg", "rb")
# data = f.read()
# print(data)
# f.close()

f = open("data.txt", "r+")
print(f.read())
f.write("\nHello")
f.close()

class customManage:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

        if step == 0:
            raise ValueError("step cannot be zero")

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.current >= self.stop:
                raise StopIteration
        else:
            if self.current <= self.stop:
                raise StopIteration

        value = self.current
        self.current += self.step

        return value
if __name__ == "__main__":
    # psotive step
    obj = customManage(1, 10, 2)
    for num in obj:
        print(num)

    # negative step
    obj2 = customManage(1,10,-2)

    for num in obj2:
            print(num)



def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

n = int(input("Enter the number of terms: "))
fibonacci(n)



