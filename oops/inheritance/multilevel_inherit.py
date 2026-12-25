print("\n-----------multilevel inheritance--------------\n")

class grandparent:
    def grandparent_class(self):
        print(" i am  grandparent class ")

class parent(grandparent):
    def parent_class(self):
        print(" i am parent class accessing grandparent class ")
    
class child(parent):
    def child_class(self):
        print(" i am child class accessing parent class and grandparent class ")
        

c=child()
c.child_class()
c.parent_class()
c.grandparent_class()
 
         
        