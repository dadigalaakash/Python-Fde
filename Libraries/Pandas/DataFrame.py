import pandas as pd

students = {
    "name" : ["Akash" , "karthik" , "rahul"],
    "course":["FDE" ,"python" , "java"],
    "Marks": [90,50,30]
}

df=pd.DataFrame(students)
print(df)

