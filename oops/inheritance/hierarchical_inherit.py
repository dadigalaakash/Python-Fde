print("\n=============================hierarchical inheritance==============================\n")

class father:
    def father_assets(self):
        print("properties of father ")
        
class son(father):
    def son_class(self):
        print("i am son of the father class and i able to access the fathers assets ")
        
class daughter(father):
    def daughter_class(self):
        print(" i am daughter of father class i also able to access the 50% of father assets")
        
s=son()
d=daughter()

s.father_assets()
s.son_class()

d.father_assets()
d.daughter_class()

