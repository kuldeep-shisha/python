
#! decorator :- 
                #^ it is function which is used to add additional functionality to existant function.


#^ there are two types of decoraters in-built decorators and user-defined decorator.

#! in-built decorator:- the decorator which is created by the developers is called as inbuilt decorators 
        #^ ex:- @classmethod,@staticmethod

#! User-defined :- the decorator which is created by the user based on requirement is called as user-defined decorator
#^ syntax :-  def decorator_name(func):
#^                def wrapper(*args,**kwargs):
#^                      Pre-Task
#^                      result=func(*args,**kwargs)
#^                      Post-Task
#^                      return result
#^                return wrapper

#* create a function to extract only vowels from string


# def add_func(funcname):




def fun(a,out=[]):
    for i in a:
        if i in 'aeiouAEIOU':
            out.append(i)
    print(out)

fun('sahil')







#* craete a decorator which find the total execution time of any function 

import time
st=time.time()
print('Journey Started')
time.sleep(10)
print('Journey Started')
et=time.time()









