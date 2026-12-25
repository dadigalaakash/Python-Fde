class Student:
    
    def __init__(self,name):
        self.__name=name
    def get_name(self):
        return self.__name
    
    def set_name(self,name):
        self.__name=name
        
#----------------------------------------------------------

s1=Student("akash")
s1.set_name("ramu")
print(s1.get_name())

        
        