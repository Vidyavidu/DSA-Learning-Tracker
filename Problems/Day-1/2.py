
#Given marks of a student, print on the screen:
#Grade A if marks >= 90
#Grade B if marks >= 70
#Grade C if marks >= 50
#Grade D if marks >= 35
#Fail, otherwise.

class Solution:
    def studentGrade(self, marks):
        if marks>=90:
            print("Grade A")
            print("Explanation: Marks are greater than or equal to 90.")
        elif marks>=70:
            print("Grade B")
            print("Explanation: Marks are greater than or equal to 70.")
        elif marks>=50:
            print("Grade C")
            print("Explanation: Marks are greater than or equal to 50.")
        elif marks>=35:
            print("Grade D")
            print("Explanation: Marks are greater than or equal to 35.")
        else:
            print("Fail")
            print("Explanation: Marks are less than 35.")


if __name__ == "__main__":
    marks = int(input("Enter the marks:"))
    Solution().studentGrade(marks)

