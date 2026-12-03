from abc import ABC, abstractmethod

class IDepartment(ABC):
    @abstractmethod
    def get_all_departments(self):
        pass