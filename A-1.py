class PrivateClass:
    __privateVariable = 81;
    # any name after __ can be given
    def __privateMethod(self):
        print("Hello! I am inside class PrivateClass")
    def hello(self):
        print("Value of the privateVariable is: ",PrivateClass.__privateVariable)

foo = PrivateClass()
foo.hello()
foo.__privateMethod