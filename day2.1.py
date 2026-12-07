n = 1

def f():
    global n
    n += 1
    print(n)

f()


def f():
    y=5
    print(y)
f() 

def outer():
    z = 10

    def inner():
        nonlocal z
        z += 5
        print(z)

    inner()

outer()

a = 10

def f():
    global a
    print(a)
    a += 1
    print(a)

f()