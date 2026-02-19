class Parent(object):
    
    def implicit(self):
        print("PARENT implicit()")
        
class Child(Parent):
    pass

dad = Parent()
son = Child()

dad.implicit()
son.implicit()


# Explicit Override
class Parent(object):
    
    def implicit(self):
        print("PARENT override()")
        
class Child(Parent):
    
    def implicit(self):
        print("CHILD override()")

dad = Parent()
son = Child()

dad.implicit()
son.implicit()


# Altered
class Parent(object):

    def override(self):
        print("PARENT override()")
    
    def implicit(self):
        print ("PARENT implicit()")

    def altered(self):
        print("PARENT altered()")


class Child(Parent):

    def override(self):
        print("CHILD override()")
        
    def altered(self):
        print("CHILD, BEFORE PARENT altered()")
        super(Child, self).altered()
        print("CHILD, AFTER PARENT altered()")

dad = Parent()
son = Child()

dad.implicit()
son.implicit()

dad.override()
son.override()

dad.altered()
son.altered()
