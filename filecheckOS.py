import os

if os.path.exists("create.txt"):
    print("file available")
    os.rename("create.txt","courses.txt")
else:
    print("file not available")
    