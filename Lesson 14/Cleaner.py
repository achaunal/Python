n=int(input("How many characters to preview?"))
file = open("classnotes.txt", "r")
print(file.read(n))
file.close()
print()
file = open("classnotes.txt","r")
lines = file.readlines()
file.close()
print("Total lines: ", len(lines))
for i in range (len(lines)) :
    print(i + 1,"->", lines[i].strip())
print()
word = input("Skiplines starting with: ")
file = open("classnotes.txt", "r")
for lines in file :
    if lines.startswith(word) :
        print("Skip", lines.strip)
    else:
        print("Keep", lines.strip)
file.close()
print()
file = open("classnotes.txt", "r")
lines = file.readlines()
file.close()
out = open("oddlines.txt","w")

for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()
print("Odd lines saved to oddlines.txt")
for i in range(0, len(lines), 2):
    print( "Odd line:", lines[i].strip())
