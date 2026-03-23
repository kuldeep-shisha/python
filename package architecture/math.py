# import calendar
# # print(dir(calendar))
# #! print(calendar.mdays)   #[0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] 
# # print(calendar.month(2026,3))
# print(calendar.calendar(2026))






#!    find all charcter start with C                                                                                      
# import re
# import csv
# out=''
# pattern=r'^C.*'
# with open(r'customers-100.csv')as var:
#         reader = csv.reader(var)
#         data=list(reader)
#         data=data[1::]
#         for i in data:
#                 Value=i[2]
#                 if re.findall(pattern,Value):
#                         print(Value)
        
                



#! only january and february
                

import re
import csv
out=''
pattern=r'^\d{4}-01-\d{2}$|^\d{4}-02-\d{2}$'
with open(r'customers-100.csv')as var:
        reader = csv.reader(var)
        data=list(reader)
        # data=data[1::]
        for i in data:
                value=i[-2]
                if re.findall(pattern,value):
                        print(i[2])






