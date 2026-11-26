import csv
import matplotlib.pyplot as plt

excellent = 0
good = 0
needs_improvement = 0

with open("data/students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        math = int(row["math_score"])
        science = int(row["science_score"])
        english = int(row["english_score"])

        average = (math + science + english) / 3

        if average >= 75:
            excellent += 1
        elif average >= 50:
            good += 1
        else:
            needs_improvement += 1

labels = ["Excellent", "Good", "Needs Improvement"]
values = [excellent, good, needs_improvement]

plt.figure(figsize=(7, 7))

plt.pie(values, labels=labels, autopct="%1.1f%%",
        startangle=90)

plt.title("Student Performance Distribution")

plt.show()