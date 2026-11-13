## 01. Method Overriding in Python

The problem can be found at the following link: [Question Link](https://www.geeksforgeeks.org/problems/method-overriding-in-python/1)

### Problem Description

**Task:** Implement the following classes to understand method overriding in Python:
Class Name: Employee
Attributes:
id (integer)
salary (integer)
Constructor:
__init__(self, id, salary): Initializes the id and salary attributes with the given values.
Methods/Functions:
get_info(self):
Parameters: None
Task: Returns a string formatted as: "EmployeeID:{id} Salary:{salary}".
Class Name: SalesEmployee (Subclass of Employee)
Attributes:
Inherited from Employee: id, salary
New attribute: sales (integer, optional, defaults to 0)
Constructor:
__init__(self, id, salary, sales = 0): Calls super().__init__(id, salary) to initialize the inherited attributes, and initializes the sales attribute. The sales parameter defaults to 0 if not provided.
Methods/Functions:
get_info(self):
Parameters: None
Task: Overrides the get_info method to include the sales attribute in the output.
Return Format: "EmployeeID:{id} Salary:{salary} Sales:{sales}".

#### Examples

##### Example 1

- **Input:**
```text
id = 103, salary = 70000, sales = 300Output: EmployeeID:103 Salary:70000EmployeeID:103 Salary:70000 Sales:300
```

### Time and Auxiliary Space Complexity

- **Expected Time Complexity:** Not found
- **Expected Auxiliary Space Complexity:** Not found

### Accepted Solutions (5)

#### Solution 1 (Python)

- **Submitted:** 2026-11-13 16:42:12
- **Status:** Correct
- **Marks:** 0

```python
# Implement Employee and SalesEmployee class
class Employee:
    def __init__ (self,id,salary):
        self.id=id
        self.salary=salary
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary}"
    
    
class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        
        self.sales=sales
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary} Sales:{self.sales}"
```

#### Solution 2 (Python)

- **Submitted:** 2026-11-13 16:39:04
- **Status:** Correct
- **Marks:** 0

```python
# Implement Employee and SalesEmployee class
class Employee:
    def __init__ (self,id,salary):
        self.id=id
        self.salary=salary
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary}"
    
    
class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        
        self.sales=sales
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary} Sales:{self.sales}"
```

#### Solution 3 (Python)

- **Submitted:** 2026-11-13 16:24:59
- **Status:** Correct
- **Marks:** 0

```python
# Implement Employee and SalesEmployee class
class Employee:
    def __init__ (self,id,salary):
        self.id=id
        self.salary=salary
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary}"
    
    
class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        
        self.sales=sales
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary} Sales:{self.sales}"
```

#### Solution 4 (Python)

- **Submitted:** 2026-11-13 14:59:23
- **Status:** Correct
- **Marks:** 0

```python
# Implement Employee and SalesEmployee class
class Employee:
    def __init__ (self,id,salary):
        self.id=id
        self.salary=salary
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary}"
    
    
class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        
        self.sales=sales
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary} Sales:{self.sales}"
```

#### Solution 5 (Python)

- **Submitted:** 2026-11-13 14:58:50
- **Status:** Correct
- **Marks:** 4

```python
# Implement Employee and SalesEmployee class
class Employee:
    def __init__ (self,id,salary):
        self.id=id
        self.salary=salary
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary}"
    
    
class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        
        self.sales=sales
    def get_info(self):
        return f"EmployeeID:{self.id} Salary:{self.salary} Sales:{self.sales}"
```

*Generated on: 13/11/2026, 4:42:23 pm*