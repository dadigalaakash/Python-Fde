import matplotlib.pyplot as plt

std_name=['akash', 'rahul', 'karthik', 'shiva']
marks=[20, 80, 40, 90]

plt.bar(std_name,marks)
#plt.barh(std_name,marks)   horizontal representation 

plt.title("---Students Results---\n",color='green')
plt.xlabel('students names',color='blue')
plt.ylabel('marks',color='blue')

plt.show()