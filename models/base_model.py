from abc import ABC, abstractmethod

# A parent model that other child models (user, customer, sale, and product models)
# will inherit

class BaseModel(ABC):

    @abstractmethod
    def add(self, **kwargs): 
        pass
    
    @abstractmethod
    def update(self, id: int, **kwargs):
        pass

    @abstractmethod
    def get_by_id(self, id: int):
        pass
    
    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def delete(self, id: int):
        pass

    