# import csv
# with open("studennt.csv","r") as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         print(row)

# import csv
# with open("studennt.csv","r") as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         print("Name: ", row[0])
#         print("maths: ", row[1])
#         print("science: ", row[2])
#         print("english: ", row[3])
#         print()

import csv
with open("studennt.csv","r") as file:
    reader=csv.reader(file)
    next(reader)
    for ow in reader:
       Name=ow[0]
       maths=float(ow[1])
       science=float(ow[2])
       english=float(ow[3])
       avg=(maths+science+english)/3
       print(Name, avg)