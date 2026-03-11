a={11,14,15,16,20}
b={12,14,15}
#!intersection:- it is used to get common value from two set. 

c=a.intersection(b)
#! Differenc:- it is used to find difference between two sets. it will check whether all the value of set 1 are present set2 or not 
d=a.difference(b)
print(c)
print(d)
#! UNION:- it is used to return set which consist of all the values from two set. 
e=a.union(b)
print(e)