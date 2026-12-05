print("Do you want to find percentage of your marks")
TotalMarks = int(input("Totalmarks = "))
ObtainedMarks = int(input("Obtainedmarks = "))
percentage = (ObtainedMarks / TotalMarks) * 100
print("percentage =", percentage)

if percentage >= 90:
    print("A+")
elif percentage >= 80:
    print("B+")
elif percentage >= 70:
    print("C+")
elif percentage >= 60:
    print("D+")
else:
    print("Fail")

print("thanks for questioning ⁉️")
