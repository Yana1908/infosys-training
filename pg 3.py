def outer():
    msg = "hii yana"

    def inner():
        print(msg)

    inner()

outer()