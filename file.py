# '''file=open("fruit.txt","r")
# content=file.read()
# print(content)
# file.close()'''

# # file=open("fruit.txt","a")
# # file.write("\nWalnut")
# # file.write("\npears")
# # file.close()

# # file=open("student.txt","w")
# # file.write("\nram")
# # file.write("\nsita")
# # file.close()

# file=open("student.txt","w")
# lines=file.readlines

name=input("enter the student name: ")
found=False
with open("student.txt","r") as file:
    for line in file:
        if line.strip().lower()==name.lower():
            found=True
            break

if found:
    print("student found")
else:
    print("student not found")