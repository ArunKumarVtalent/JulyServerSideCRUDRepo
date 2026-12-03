from abc import ABC, abstractmethod

class IEmployee(ABC):
    @abstractmethod
    def get_all_employees(self):
        pass

    @abstractmethod
    def get_employee_columns(self):
        pass

    @abstractmethod
    def get_employee_by_id(self, emp_id):
        pass

    @abstractmethod
    def add_employee(self, employee_data):
        pass

    @abstractmethod
    def update_employee(self, emp_id, employee_data):
        pass

    @abstractmethod
    def delete_employee(self, emp_id):
        pass