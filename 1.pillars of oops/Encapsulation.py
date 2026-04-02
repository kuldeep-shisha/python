
#! Protected
class bank:
    _bname='hii'

    def __init__(self,name,accnum):
        self.NAME=name
        self._ACCNUM=accnum

c1=bank('ka',7575)
print(c1.NAME,c1._ACCNUM,c1._bname)

 



#! Private  
# class bank:
#     __bname='hii' #!private Access modifier

#     def __init__(self,name,accnum):
#         self.__NAME=name     #!private Access modifier
#         self.ACCNUM=accnum

# c1=bank('ka',7575)
# print(c1.NAME,c1.ACCNUM,c1.__bname)











#!                                     

class Bank:
    __bname='hii' 

    def __init__(self,name,accnum):
        self.NAME=name     
        self.__ACCNUM=accnum 
    
    def get_ACCNUM(self):
        return type(self._Bank__ACCNUM)
    
    def set_ACCNUM(self,new_value):
        self._Bank__ACCNUM=new_value


c1=Bank('ka',7575)
print(c1.get_ACCNUM())
c1.set_ACCNUM(568648228)
print(c1.get_ACCNUM()) 
print(type(c1.NAME))



