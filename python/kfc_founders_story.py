# Note: Some long string lines were cut off on the right edge of the original screenshot.
KFC_Founders_story = int(input("KFC_Founders_story 1.KFC idea 2.The Failure Phase 3.Success: "))

match KFC_Founders_story:
    case 1:
        print("Colonel Harland Sanders started KFC at age 40 from...")  # TODO: Complete truncated text from original
    case 2:
        print("At age 65, his restaurant failed when a new highway...")  # TODO: Complete truncated text from original
    case 3:
        print("That one yes changed everything. He franchised his...")  # TODO: Complete truncated text from original
    case _:
        print("Enter Only 1 or 2 or 3")
