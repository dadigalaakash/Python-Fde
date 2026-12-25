print("\n========multiple inheritance===========\n")

class father:
    def father(self):
        print("father class")
        
    def couples(self):
        print("father and mother classes are couples")
        
class mother:
    def mother(self):
        print("mother class")
        
    def couples(self):
        print("mother and father are couples")
               
class child(father,mother):
    def child(self):
        print("child class")  
        
c1=child()
c1.child()
c1.father()
c1.mother()
c1.couples()
