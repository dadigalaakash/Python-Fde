import pandas as pd

students ={
    "name":["akash","rahul","karthik"],
    "course":["ece","cse","mech"],
    "marks":[90,50,100]
}
df=pd.DataFrame(students)
df.to_csv("students.csv",index=False)
print("csv file created successfully....")
print("="*50)

# read csv files

df=pd.read_csv("students.csv")
print(df)

print("="*50)

df.to_excel("students.xlsx",index=False)
print("--------------Excel Created Successfully------------")

print("="*50)

df=pd.read_excel("students.xlsx")
print(df)

