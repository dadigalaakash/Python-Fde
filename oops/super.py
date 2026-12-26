class parent:
    def display(self):
        print("parent display method")
    
class child(parent):
    def display(self):
        super().display()
        print("child class method")
        
obj=child()
obj.display()



#super class used to execute the parent class method when we perform method overridinng inheritance
