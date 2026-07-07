import os
import subprocess

category = input("Enter category SQL/Python/Java: ")
problem = input("Enter problem name: ")
extension = input("Enter file extension sql/py/java: ")

print("Paste your code below. Type END in new line to finish:")

lines = []
while True:
    line = input()
    if line == "END":
        break
    lines.append(line)

folder = category
os.makedirs(folder, exist_ok=True)

filename = problem.replace(" ", "_").lower() + "." + extension
filepath = os.path.join(folder, filename)

with open(filepath, "w") as file:
    file.write("\n".join(lines))

subprocess.run(["git", "add", "."])
subprocess.run(["git", "commit", "-m", f"Added HackerRank solution: {problem}"])
subprocess.run(["git", "push", "-u", "origin", "main"])

print("Solution saved and pushed to GitHub successfully!")