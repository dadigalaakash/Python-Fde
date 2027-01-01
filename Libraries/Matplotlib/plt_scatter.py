import matplotlib.pyplot as plt

work_hours=[12, 8, 3, 6]
salary=[1200, 800, 300, 600]

plt.scatter(work_hours,salary)

plt.title("Daily work")
plt.xlabel('Working Hours',color='red')
plt.ylabel('Salary',color='red')

plt.show()