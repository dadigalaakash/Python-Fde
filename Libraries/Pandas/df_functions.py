import pandas as pd

employees = {
    "id" : [ 501,502,503,504,505,506],
    "name":["akhil","sreeja","Akash","jashwanth","lokesh","vijay"],
    "Department":["cse","ece","cse","mech","EEE","cse"],
    "salary":[19000,70000,50000,25000,40000,100000],
    "Experiance":[1,0,"fresher",1,6,2]
}
df=pd.DataFrame(employees)
print(df)
print("="*50)
print(df.head(3),"\n")
print("="*50)
print(df.tail(3))
print("="*50)
print(df.info())
print("="*50)
print(df.describe())
print("="*50)
print(df["name"])
print("="*50)
print(df[["name","salary"]])
print("="*50)
print(df[df["salary"]%2!=0])
print("="*50)
print(df[df["salary"]>20000])
print("="*50)
print(df[(df["Department"]=="cse")&(df["salary"]>10000)])
print("="*50)
print(df.sort_values("salary"))
print("="*50)
print(df.sort_values("salary",ascending=False))
print("="*50)
print(df.sort_values(["Department","salary"]))

print("\n--------------------data manipulation-----------------------\n")
df["Bonus"]=df["salary"]*0.10
print(df)
print("="*50)
df["Total Salary"]=df["salary"]+df["Bonus"]
print(df)
print("="*50)
df=df.drop(columns=["salary","Bonus"])
print(df)
print("="*50)
print(df.groupby("Department")["Total Salary"].min())
print(df.groupby("Department")["Total Salary"].max())
print(df.groupby("Department")["Total Salary"].sum())
print(df.groupby("Department")["Total Salary"].mean())
print("="*50)
print(df["Department"].unique())

print("="*50)

emps={
    "name":["rahul","karthik","akhila","shiva","kavya","karthik"],
    "salary":[None,30000,None,70000,100000,30000]
    }
df=pd.DataFrame(emps)
print(df)
print("="*50)

#duplicated records checking

print(df.duplicated().sum())
print("="*50)

#deleting duplicates

df=df.drop_duplicates()
print(df)

print("="*50)

#missing values numbering adding

df["salary"]=df["salary"].fillna(0)
print(df)


