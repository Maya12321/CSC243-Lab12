# problem 2.a Reading records
try:
    with open("scores.txt") as file:
        lines = file.readlines()

except FileNotFoundError:
    print("File not found.")  

data = []
for line in lines:
    line = line.strip()
    if not line:
        continue

    name, score = line.split(",")
    name = name.strip()
    score = score.strip()
    try:
        score = int(score)
    except ValueError:
        continue

    data.append((name, score))

for name, score in data:
    if name == "Karim":
        print(score)

print(len(data))

# problem 2.b Updating the scoreboard    if name == "Maya":
new_data = []

for name, score in data:
    if name == "Maya":
        score = 88

    if name == "Nour":
            continue

    new_data.append((name, score))

with open("scores.txt", "w") as file:
    for name, score in new_data:
        file.write(f"{name},{score}\n")


with open("pass.txt", "w") as file:
    for name, score in new_data:
        if score >= 60:
            file.write(f"{name}\n")

