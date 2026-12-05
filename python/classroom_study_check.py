A = input("Is Teacher come in class !!  ").strip().lower()
B = input("are Students come in class !!  ").strip().lower()
C = input("are Students really want to study !!  ").strip().lower()
if A == "yes":
    if B == "yes":
        if C == "yes":
            print("We will learn ")
        else:
            print("May be we will study")
    else:
        print("To Whom Teacher will teach ??")
else:
    print("How the students will study ??")
