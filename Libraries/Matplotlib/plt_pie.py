import matplotlib.pyplot as plt

std_name=["Akash", "Rahul", "Karthik", "Shiva"]
marks=[20, 50, 10, 30]

plt.pie(marks, labels=std_name, autopct='%1.1f%%')

plt.title("College Results",color='blue')

plt.show()
