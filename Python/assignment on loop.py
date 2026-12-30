
total_score = 0

for i in range(1, 6):
    name = input("Enter student name: ")
    score = int(input("Enter student score: "))

    total_score = total_score + score

    print("Student:", name)
    print("Score:", score)

    if score >= 50:
        print("Result: Pass")
    else:
        print("Result: Fail")

    print("--------------------")

average = total_score / 5

print("Total score:", total_score)
print("Average score:", average)
print("Program completed!")
