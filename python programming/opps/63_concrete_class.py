from abc import *
class CollegeAutomation(ABC):
    @abstractmethod
    def m1(self):pass
    @abstractmethod
    def m2(self):pass
    @abstractmethod
    def m3(self):pass

class AbsClass(CollegeAutomation):
    def m1(self):
        print("method-1 implementation")
    def m2(self):
        print("method-2 implementation")
         
class ConcreteClass(AbsClass):
    def m3(self):
        print("method-3 implementation")

obj =  ConcreteClass()
obj.m1()
obj.m2()
obj.m3()