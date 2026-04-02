    
#! remove all the lines that contain character  A  in the file and write that data into another file 

# with open ('file3.txt','w')as cursor2:
#     cursor2.write('hii i am from rajkot \n this is done \n it is easy task')
# with open('file4.txt','w')as cursor2:
#    cursor2.write('it is highlevel language \n this is done \n done for tomorrow')
# result=[]
# with open('file3.txt','r')as cursor3:
#     data=cursor3.readlines()
#     for i in data:
#         if ('A' not in i) and ('a' not in i):
#              result.append(i)
#     print(result)
            



#! merge 2 file   

# with open('file1.txt','r') as f1 ,  open('file2.txt','r') as f2 ,  open('merge.txt','w') as merge:
#     data1=f1.readlines()
#     data2=f2.readlines()
#     merge.writelines(data1 + data2) 






#!    r+ 

# with open('file1.txt','r+') as f1:
#     data1=f1.readlines()
#     f1.write('\n i am from r+ mode of operation')
#     print(len(data1))
#     print(f1.tell()) #^ it is used to find where is cursor point




#! 'w+' :- 

# with open ('feature.txt','w+') as cursor:
#     cursor.writelines('it is dynamical language \n it is interpreted language \n it is simple and easy language \n it is high-level language')


#     print(cursor.tell())
#     cursor.seek(0)
#     print(cursor.tell())
#     print(cursor.read())


import csv
with open('data.csv','w')as var:
    C=csv.writer(var)
    C.writerow(['sname','sid'])
    C.writerows(['rahul',457])



