from IDBRepository.IDepartment import IDepartment
from django.db import connection

class DepartmentRepository(IDepartment):
    def get_all_departments(self):
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM department")
            columns = [column[0] for column in cursor.description]
            dept_rows = cursor.fetchall()
            depts = [dict(zip(columns, row)) for row in dept_rows]
        return depts

