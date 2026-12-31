import pandas as pd

marks=pd.Series([80,90,70,95])

print(marks)

print('='*20)

courses=pd.Series(['python','java','fde'],
    index=['c1','c2','c3']
)

print(courses,"\n","="*20 )
print(courses["c1"])
