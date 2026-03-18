"""
Create a program to check grade based on marks using match...case.
"""

marks = int(input("enter the mark :"))


match marks:

    case _ if marks >= 90:

        print("Grade A")

    case _ if marks >= 75:

        print("Grade B")

    case _ if marks >= 50:

        print("Grade C")

    case _:
        
        print("Fail")
