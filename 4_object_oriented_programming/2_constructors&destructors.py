class Example:
    def __init__(self):
        # creation of constructor in python langauage
        # constructors are methods / functions of same name as class
        print("constructor called !!")
        return 
    
    def __del__(self):
        # destructor created
        # destructores are used to delete objects
        print("destructor called !!")
        return
    
obj = Example()
del obj # triggering destructor