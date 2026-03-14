import csv
with open('data.csv','w')as var:
    c=csv.writer(var)
    c.writerow(['Name', 'Sid', 'Marks'])
    c.writerows([['Rahul', 101, 45],['Priya', 102, 65]])