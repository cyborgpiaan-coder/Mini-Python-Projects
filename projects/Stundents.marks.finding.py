count = 0
total = 0
highest = 0
lowest = 100   # assuming marks are out of 100

while True:
    marks = input("Enter marks (type 'stop' to finish): ")

    if marks.lower() == "stop":
        break

    marks = int(marks)

    count += 1
    total += marks

    if marks > highest:
        highest = marks

    if marks < lowest:
        lowest = marks

# After loop ends
if count > 0:
    average = total / count
    print("\nTotal Students:", count)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Average Marks:", average)
else:
    print("No marks entered.")