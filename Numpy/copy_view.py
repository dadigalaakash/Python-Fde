import numpy as np

a=np.array([10,50,100])
b=a.copy()
b[0]=0

print(a)
print(b)

print("\n=========================================================\n")

arr=np.arange(1,13,2)
print(arr)
print(arr.shape)
arr=arr.reshape(2,3)
print(arr)
print(arr.shape)
arr=arr.flatten()
print(arr)

