from IDBRepository.IEmployee import IEmployee
from django.db import connection

class Employee(IEmployee):
    def get_all_employees(self):
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employee")
            columns = [column[0] for column in cursor.description]
            emp_rows = cursor.fetchall()
            emps = [dict(zip(columns, row)) for row in emp_rows]
        return emps

    def get_employee_columns(self):
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employee LIMIT 0")
            columns = [column[0] for column in cursor.description]
        return columns

    def get_employee_by_id(self, emp_id):
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employee WHERE EmpId = %s", [emp_id])
            columns = [column[0] for column in cursor.description]
            emp_row = cursor.fetchone()
            if emp_row:
                emp_data = dict(zip(columns, emp_row))
                return emp_data
            else:
                return None

    def add_employee(self, employee_data):
        with connection.cursor() as cursor:
            query = "INSERT INTO employee (Ename, Password, Gender, Phone, Email, DOB, Salary, Address, DeptNo) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (
                employee_data["Ename"],
                employee_data["Password"],
                employee_data["Gender"],
                employee_data["Phone"],
                employee_data["Email"],
                employee_data["DOB"],
                float(employee_data["Salary"]),
                employee_data["Address"],
                int(employee_data["DeptNo"])
            ))

    def update_employee(self, emp_id, employee_data):
        with connection.cursor() as cursor:
            query = "UPDATE employee SET Ename=%s, Password=%s, Gender=%s, Phone=%s, Email=%s, DOB=%s, Salary=%s, Address=%s, DeptNo=%s WHERE EmpId=%s"
            cursor.execute(query, (
                employee_data["Ename"],
                employee_data["Password"],
                employee_data["Gender"],
                employee_data["Phone"],
                employee_data["Email"],
                employee_data["DOB"],
                float(employee_data["Salary"]),
                employee_data["Address"],
                int(employee_data["DeptNo"]),
                emp_id
            ))

    def delete_employee(self, emp_id):
        with connection.cursor() as cursor:
            query = "DELETE FROM employee WHERE EmpId=%s"
            cursor.execute(query, [emp_id])