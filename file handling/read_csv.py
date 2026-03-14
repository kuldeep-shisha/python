import csv
with open('data.csv','r')as var:
    d=csv.reader(var)
    data=list(d)
    ad=data[1::]





#! wp to search for the data from data.csv for the detail of the student whose marks are greater than 50 

# def marks():
#     with open('data.csv','r')as var:
#         d=csv.reader(var)
#         data=list(d)
#         ad=data[2::2]
#     for i in ad:
#         marks=int(i[2])
#         if marks>50:
#             print(i[::])

# marks()


