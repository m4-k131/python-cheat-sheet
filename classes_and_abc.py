import abc


class AMetaClass(abc.ABCMeta):
    def __init__(self):
        self.some_public_attribute = 0
        self._some_protected_attribute = 1
        pass

    @abc.abstractmethod
    def some_abstract_function(self, argument:int):
        pass

    @classmethod
    def some_class_function(argument:int):
        return argument
    

class InheritedClass(AMetaClass):
    def __init__(self):
        pass 

    def some_abstract_function(self, argument:int):
        pass

    