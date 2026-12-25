class student:
    
    def disp_result(self,name,marks):
        self.name=name 
        self.marks=marks
        
        if self.marks <35:
            print(name,"failed")
        else:
            print(name , "passed")
        
s1=student()
s1.disp_result("akash",34)

s2=student()
s2.disp_result("lokesh",80)



        
        