from abc import ABC, abstractmethod

class package_template(ABC):
    @abstractmethod
    def install(self, package:str): ...
    
    @abstractmethod
    def remove(self, package:str): ...


    @abstractmethod
    def search(self, package:str): ...