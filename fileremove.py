import os

if os.path.exists("courses.txt"):
    print("file available")
    os.remove("courses.txt")
    print("file removed")
else:
    print("file not available")
    