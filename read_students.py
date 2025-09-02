import yaml
with open("students.yaml", "r") as file:
    data = yaml.safe_load(file)

for student in data.get("students", []):
    if student.get("name") == "Ananya Gupta":
        english_marks = student.get("subjects", {}).get("English")
        if english_marks is not None:
            print(f"Ananya Gupta's English marks: {english_marks}")
        else:
            print("English marks not found for Ananya Gupta.")
        break
else:
    print("Ananya Gupta not found.")
