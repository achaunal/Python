import os
print("===Science notes===")
with open("science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())
print()
print("===Word Count")
with open("maths-notes.txt", "r") as f:
    for line in f:
        words = line.strip()
print("===Merging notes===")
if os.path.exists("all-notes.txt"):
    print("all-notes.txt already exists, -overwiting")
else:
    print("all-notes.txt could not be found - creating now")
content = ""
with open("science-notes.txt", "r") as f:
    content += "--- maths-notes.txt ---\n"
    content += f.read() + "\n"
with open("all-notes.txt","w") as out:
    out.write(content)
print("Saved to all-notes.txt")
print()
if os.path.exists("all-notes.txt"):
    os.remove("all-notes.txt")
    print("all-notes.txt deleted.")
else:
    print("all-notes.txt does not exist.")