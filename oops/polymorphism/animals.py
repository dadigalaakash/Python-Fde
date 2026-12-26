print("\n==================polymorphism=================\n")

class dog:
    def sound(self):
        print("dog barks")
        
class cat:
    def sound(self):
        print("cat meows")
def animal_sound(i):    
    i.sound()
    
animal_sound(dog())
animal_sound(cat())
