from django.shortcuts import render, redirect
from django.db import connection
from django.contrib import messages
from DBRepository.Department import DepartmentRepository
from DBRepository.Employee import Employee

# Create your views here.
def Home(request):
    if request.method == "GET":
        dept_repo = DepartmentRepository()
        depts = dept_repo.get_all_departments()

        emp_repo = Employee()
        emps = emp_repo.get_all_employees()
        columns = emp_repo.get_employee_columns()

        return render(request, "home.html", {"columns": columns, "empList": emps, "depts": depts})
    else:
        dept_repo = DepartmentRepository()
        depts = dept_repo.get_all_departments()

        gender = request.POST["Gender"]
        deptno = request.POST["DeptNo"]
        if gender and deptno:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM employee WHERE Gender = %s AND DeptNo = %s", [gender, deptno])
                columns = [column[0] for column in cursor.description]
                emp_rows = cursor.fetchall()
                emps = [dict(zip(columns, row)) for row in emp_rows]
            return render(request, "home.html", {"columns": columns, "empList": emps, "empRows": emp_rows, "depts": depts})
        return redirect('home')
    
def Create(request):
    if request.method == "GET":
        with connection.cursor() as cursor:
            cursor.execute("Select * from department")
            columns = [column[0] for column in cursor.description]
            deptList = cursor.fetchall()
            depts = [dict(zip(columns, row)) for row in deptList]
        return render(request, 'create.html', { "depts" : depts})
    else:
        try:
            if request.POST["Register"] == "Register" :
                # Insert DB Logic
                Ename = request.POST["txtEName"]
                Password = request.POST["txtPwd"]
                Gender = request.POST["Gender"]
                Phone = request.POST["txtPhone"]
                Email = request.POST["txtEmail"]
                DOB = request.POST["txtDOB"]
                Salary = request.POST["txtSalary"]
                Address = request.POST["txtAddress"]
                DeptNo = request.POST["ddlDeptNo"]
                if ValidateEmployee(Ename, Password, Gender, Phone, Email, DOB, Salary, Address, DeptNo): 
                    query = "INSERT INTO employee (Ename, Password, Gender, Phone, Email, DOB, Salary, Address, DeptNo) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
                    with connection.cursor() as cursor:
                        cursor.execute(query, (Ename, Password, Gender, Phone, Email, DOB, float(Salary), Address, int(DeptNo)))
                    messages.success(request, "Employee registered successfully.")
                    return redirect('success')
                else:
                    return render(request, 'exception.html', {"error": "Validation failed. Please check your input."})
            else:
                return redirect('home') 
        except Exception as e:
            return render(request, 'exception.html', {"error": str(e)})
        
        
def Edit(request, empid):
    if request.method == "GET":
            with connection.cursor() as cursor:
                cursor.execute("Select * from department")
                columns = [column[0] for column in cursor.description]
                deptList = cursor.fetchall()
                depts = [dict(zip(columns, row)) for row in deptList]

            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM employee WHERE EmpId = %s", [empid])
                emp_row = cursor.fetchone()
                if emp_row:
                    emp_columns = [column[0] for column in cursor.description]
                    emp_data = dict(zip(emp_columns, emp_row))
                else:
                    return render(request, 'exception.html', {"error": "Employee not found."})
            return render(request, 'edit.html', { "depts" : depts, "empData" : emp_data })
    else:
            try:
                if request.POST["Update"] == "Update" :
                    # Update DB Logic
                    Ename = request.POST["txtEName"]
                    Password = request.POST["txtPwd"]
                    Gender = request.POST["Gender"]
                    Phone = request.POST["txtPhone"]
                    Email = request.POST["txtEmail"]
                    DOB = request.POST["txtDOB"]
                    Salary = request.POST["txtSalary"]
                    Address = request.POST["txtAddress"]
                    DeptNo = request.POST["ddlDeptNo"]
                    if ValidateEmployee(Ename, Password, Gender, Phone, Email, DOB, Salary, Address, DeptNo): 
                        query = "UPDATE employee SET Ename=%s, Password=%s, Gender=%s, Phone=%s, Email=%s, DOB=%s, Salary=%s, Address=%s, DeptNo=%s WHERE EmpId=%s"
                        with connection.cursor() as cursor:
                            cursor.execute(query, (Ename, Password, Gender, Phone, Email, DOB, float(Salary), Address, int(DeptNo), empid))
                        messages.success(request, "Employee updated successfully.")
                        return redirect('success')
                    else:
                        return render(request, 'exception.html', {"error": "Validation failed. Please check your input."})
                else:
                    return redirect('home') 
            except Exception as e:
                return render(request, 'exception.html', {"error": str(e)})

def Delete(request, empid):
    if request.method == "GET":
            with connection.cursor() as cursor:
                cursor.execute("Select * from department")
                columns = [column[0] for column in cursor.description]
                deptList = cursor.fetchall()
                depts = [dict(zip(columns, row)) for row in deptList]

            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM employee WHERE EmpId = %s", [empid])
                emp_row = cursor.fetchone()
                if emp_row:
                    emp_columns = [column[0] for column in cursor.description]
                    emp_data = dict(zip(emp_columns, emp_row))
                else:
                    return render(request, 'exception.html', {"error": "Employee not found."})
            return render(request, 'delete.html', { "depts" : depts, "empData" : emp_data })
    else:
            try:
                if request.POST["Delete"] == "Do you really want to delete this record?" :
                    # Delete DB Logic
                        query = "DELETE FROM employee WHERE EmpId=%s"
                        with connection.cursor() as cursor:
                            cursor.execute(query, (empid,))
                        messages.success(request, "Employee deleted successfully.")
                        return redirect('success')
                else:
                    return redirect('home') 
            except Exception as e:
                return render(request, 'exception.html', {"error": str(e)})


def ExceptionView(request):
    return render(request, 'exception.html', {"error": "An unexpected error occurred."})

def Success(request):
    return render(request, 'success.html')

def ValidateEmployee(Ename, Password, Gender, Phone, Email, DOB, Salary, Address, DeptNo):
    # Perform validation checks on the employee data
    if not Ename or not Password or not Gender or not Phone or not Email or not DOB or float(Salary) <= 0 or not Address or int(DeptNo) <= 0:
        return False
    # Additional validation logic can be added here (e.g., regex for email, phone number format, etc.)
    return True
