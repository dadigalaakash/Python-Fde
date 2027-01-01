import matplotlib.pyplot as plt

std_name=["Akash", "Rahul", "Karthik", "Shiva"]
marks=[20, 50, 10, 100]


#plt.plot(std_name,marks)
plt.plot(std_name,marks,marker='o',linestyle='--',color='red')
plt.title("--------Students Results--------\n",color='blue')
plt.xlabel("students names",color='green')
plt.ylabel("marks",color='black')

plt.show()