"""
Create a program to assign grades based on marks:

90+ → A

75–89 → B

50–74 → C

Below 50 → Fail

"""



mark = int(input("enter the mark :"))

if mark >= 90:

    print("Grade A")

elif mark >= 75:

    print("Print B")

elif mark >= 50:

    print("Grade C")
else:
    print("FAIL")