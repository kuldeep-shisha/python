import csv
with open('kuldeep.csv','w')as var:
    c=csv.writer(var)
    c.writerow(['Name', 'Age', 'City'])
    c.writerows([['Rahul', 21, 'Ahmedabad'],['Priya', 22, 'Delhi']])
    
