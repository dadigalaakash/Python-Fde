class student: 
    print("\n---------------------we are lateral entries-----------------------------------\n")
    
    institute_name="vaagdevi engineering college"   #without instance of class before  the method
    
    
    def __init__(self,a,b):
        self.id=a
        self.name=b
        
    def talk(self):
        print(f"my id is {self.id} and my name is {self.name} and my college name is {self.institute_name}")
        
     
s1=student(503,"Akash")
s1.talk()

s2=student(504,"jashu")
s2.talk()

s3 = student(505,"lokesh")
s3.talk()

s4= student(506,"vijay")
s4.talk()

     