# def outer():
#     msg = "hii yana"

#     def inner():
#         print(msg)

#     inner()

# outer()
x="global"
def outer():
    x="onclosing"
    def inner():
        x="local"
        print(x)
    inner()
    print(x)
outer()
print(x)
print(len("Python"))        