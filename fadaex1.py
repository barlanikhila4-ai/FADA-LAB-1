import csv
import json
import urllib.request

# 1. students.csv create
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Math", "Science", "English"])
    writer.writerow(["NIKHILA", 85, 90, 88])
    writer.writerow(["AMMU", 72, 68, 75])
    writer.writerow(["SAM", 95, 92, 89])
    writer.writerow(["MINNU", 55, 60, 58])


def get_grade(total):
    avg = total / 3
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"


# 2. CSV read + Report print - idi miss aindi anduke output veru ga vachindi
students = []
print("STUDENT MARKS REPORT - NIKHILA")
print("-" * 50)
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total = int(row["Math"]) + int(row["Science"]) + int(row["English"])
        grade = get_grade(total)
        print(f"{row['Name']:<10} Total: {total} Grade: {grade}")
        students.append({"name": row["Name"], "total": total, "grade": grade})
print("-" * 50)

# 3. API + JSON save
try:
    with urllib.request.urlopen(
        "https://jsonplaceholder.typicode.com/users/1", timeout=10
    ) as res:
        api_data = json.loads(res.read().decode())
        supplementary = {
            "user": api_data["name"],
            "email": api_data["email"],
            "city": api_data["address"]["city"],
        }
except Exception as e:
    supplementary = {"error": str(e)}

print(
    f"Supplementary data loaded: {supplementary.get('user', 'Malla Reddy College vishwavidyapeeth')}"
)
result = {"students": students, "supplementary_data": supplementary}
with open("combined_results.json", "w") as out:
    json.dump(result, out, indent=4)
print("Saved combined JSON file: combined_results.json")
