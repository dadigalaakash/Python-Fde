import numpy as np 

a=np.array([10,503,32,33,49,51,18,62])

even_num=a[a%2==0]
result=a[a<20]

print(even_num)
print(result)

print(len(a))
print(np.arange(len(a)))