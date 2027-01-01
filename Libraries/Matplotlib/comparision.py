import matplotlib.pyplot as plt

months=['jan', 'feb', 'mar', 'apr']
python_sales=[8000,  12000, 25000, 14000]
java_sales=[10000, 15000, 12000, 18000]

plt.plot(months, python_sales, marker='o', label='python')
plt.plot(months, java_sales, marker='o', label='java')

plt.title('Courses Sales Comparision')
plt.xlabel('Months')
plt.ylabel('Sales')

plt.legend()
plt.grid()

plt.show()