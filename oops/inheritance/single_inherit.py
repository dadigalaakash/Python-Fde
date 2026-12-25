print("\n==========single inheritance==============\n")

class parent:
    def house(self):
        print("parents house ")
        
class child(parent):
    def bike(self):
        print("child bike")
        
c=child()
c.bike()
c.house()