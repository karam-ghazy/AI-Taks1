# شرح إعادة هيكلة برنامج حساب رواتب الموظفين باستخدام OOP

## 1. فكرة البرنامج

البرنامج يحسب رواتب الموظفين حسب نوع العمل:

- FullTimeEmployee: الراتب = عدد الساعات × 25 + 500.
- PartTimeEmployee: الراتب = عدد الساعات × 20.

تمت إعادة هيكلة البرنامج باستخدام البرمجة كائنية التوجه (OOP)، مع الحفاظ على المعادلات والنتائج الأصلية.

## 2. الكود الكامل

```python
from abc import ABC, abstractmethod


class Employee(ABC):
    """Base class defining the common employee interface."""

    def __init__(self, name: str, hours: int):
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        pass


class FullTimeEmployee(Employee):
    """Represents a full-time employee."""

    def calculate_salary(self) -> float:
        return self.hours * 25 + 500


class PartTimeEmployee(Employee):
    """Represents a part-time employee."""

    def calculate_salary(self) -> float:
        return self.hours * 20


class PayrollService:
    """Responsible for processing employee payroll."""

    def calculate_payroll(self, employees: list) -> list:
        return [
            (employee.name, employee.calculate_salary())
            for employee in employees
        ]


def main():
    employees = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150)
    ]

    payroll_service = PayrollService()
    payroll_results = payroll_service.calculate_payroll(employees)

    for name, salary in payroll_results:
        print(name, salary)


if __name__ == "__main__":
    main()
```

## 3. شرح أجزاء الكود

### 3.1 استيراد أدوات الكلاس المجرد

```python
from abc import ABC, abstractmethod
```

- ABC: لإنشاء Abstract Base Class.
- abstractmethod: لتحديد الدوال التي يجب على الكلاسات الفرعية تنفيذها.

هذه الأدوات موجودة ضمن مكتبات Python القياسية، ولا تحتاج إلى تثبيت خارجي.

### 3.2 الكلاس الأساسي Employee

```python
class Employee(ABC):
    def __init__(self, name: str, hours: int):
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        pass
```

يمثل الكلاس الأساسي لجميع الموظفين.

الخصائص:

- name: اسم الموظف.
- hours: عدد ساعات العمل.

الدالة calculate_salary():

دالة مجردة تحدد الواجهة المشتركة لجميع أنواع الموظفين، وتجبر الكلاسات الفرعية على تنفيذ طريقة حساب الراتب الخاصة بها.

لا يمكن إنشاء كائن مباشرة من Employee لأنه يحتوي على دالة مجردة غير منفذة.

### 3.3 كلاس FullTimeEmployee

```python
class FullTimeEmployee(Employee):
    def calculate_salary(self) -> float:
        return self.hours * 25 + 500
```

يرث من Employee ويستخدم معادلة حساب راتب الموظف بدوام كامل:

Salary = Hours × 25 + 500

مثال:

160 × 25 + 500 = 4500

### 3.4 كلاس PartTimeEmployee

```python
class PartTimeEmployee(Employee):
    def calculate_salary(self) -> float:
        return self.hours * 20
```

يرث من Employee ويستخدم معادلة حساب راتب الموظف بدوام جزئي:

Salary = Hours × 20

مثال:

80 × 20 = 1600

### 3.5 كلاس PayrollService

```python
class PayrollService:
    def calculate_payroll(self, employees: list) -> list:
        return [
            (employee.name, employee.calculate_salary())
            for employee in employees
        ]
```

مسؤول عن معالجة رواتب الموظفين.

يقوم بالمرور على قائمة الموظفين واستدعاء calculate_salary() لكل موظف.

لا يحتاج إلى معرفة نوع الموظف، ولا يستخدم if/elif، لأن كل كائن ينفذ الدالة الخاصة بنوعه.

### 3.6 الدالة الرئيسية main()

```python
def main():
    employees = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150)
    ]

    payroll_service = PayrollService()
    payroll_results = payroll_service.calculate_payroll(employees)

    for name, salary in payroll_results:
        print(name, salary)


if __name__ == "__main__":
    main()
```

تقوم الدالة الرئيسية بالخطوات التالية:

1. إنشاء كائنات الموظفين.
2. تجميع الموظفين في قائمة واحدة.
3. إنشاء كائن من PayrollService.
4. حساب رواتب الموظفين.
5. طباعة أسماء الموظفين ورواتبهم.

## 4. مفاهيم OOP المطبقة

### 4.1 Abstraction (التجريد)

استخدمنا Employee ككلاس مجرد يحدد الواجهة المشتركة calculate_salary().

يحدد التجريد ما يجب أن يوفره كل نوع موظف دون فرض طريقة حساب واحدة على الجميع.

### 4.2 Inheritance (الوراثة)

يرث كل من:

- FullTimeEmployee
- PartTimeEmployee

من الكلاس الأساسي Employee.

وبذلك تتم مشاركة الخصائص المشتركة مثل name وhours دون تكرار تعريفها.

### 4.3 Polymorphism (تعدد الأشكال)

يتم استدعاء الدالة نفسها لجميع الموظفين:

```python
employee.calculate_salary()
```

لكن التنفيذ يختلف حسب نوع الكائن:

- FullTimeEmployee يستخدم معادلة الدوام الكامل.
- PartTimeEmployee يستخدم معادلة الدوام الجزئي.

وهذا يحقق تعدد الأشكال دون الحاجة إلى شروط لتحديد نوع الموظف.

### 4.4 Encapsulation (التغليف)

يتم تجميع بيانات الموظف وسلوكه داخل كلاس واحد.

فالخصائص name وhours والدالة calculate_salary() مرتبطة بكائن الموظف.

ملاحظة: الخصائص في هذا الكود عامة وليست مخفية بشكل صارم.

## 5. مبادئ التصميم المستخدمة

### 5.1 Single Responsibility Principle (SRP)

لكل كلاس مسؤولية واضحة:

| Class            | المسؤولية                       |
| ---------------- | ------------------------------- |
| Employee         | تحديد الخصائص والواجهة المشتركة |
| FullTimeEmployee | حساب راتب الدوام الكامل         |
| PartTimeEmployee | حساب راتب الدوام الجزئي         |
| PayrollService   | معالجة رواتب الموظفين           |

### 5.2 Open/Closed Principle (OCP)

يمكن إضافة نوع جديد من الموظفين دون تعديل منطق PayrollService.

مثال: إضافة موظف براتب شهري ثابت.

```python
class FixedSalaryEmployee(Employee):

    def __init__(self, name: str, hours: int, monthly_salary: float):
        super().__init__(name, hours)
        self.monthly_salary = monthly_salary

    def calculate_salary(self) -> float:
        return self.monthly_salary
```

يمكن إضافته إلى قائمة الموظفين:

```python
employees.append(
    FixedSalaryEmployee("Khaled", 0, 3000)
)
```

سيتمكن PayrollService من حساب راتبه دون أي تعديل داخله.

هذا المثال يوضح قابلية التوسّع، وهو إضافة توضيحية وليس جزءاً من البيانات الأصلية.

## 6. نتائج التشغيل

```text
Ahmad 4500
Sarah 1600
Omar 4250
```

### جدول نتائج الرواتب

| Employee  | Type     | Hours |    Salary |
| --------- | -------- | ----: | --------: |
| Ahmad     | FullTime |   160 |      4500 |
| Sarah     | PartTime |    80 |      1600 |
| Omar      | FullTime |   150 |      4250 |
| **Total** |          |       | **10350** |

النتائج مطابقة تماماً للكود الأصلي، ولم تتغير معادلات حساب الرواتب.

## 7. الخلاصة

تم تحويل البرنامج من أسلوب إجرائي يعتمد على قوائم منفصلة وشروط لتحديد نوع الموظف إلى تصميم كائني يعتمد على:

- Abstract Base Class باستخدام Employee.
- Inheritance لتنظيم أنواع الموظفين.
- Abstract Method باستخدام calculate_salary().
- Polymorphism لتوحيد طريقة حساب الرواتب.
- SRP لفصل مسؤوليات الكلاسات.
- OCP لإمكانية إضافة أنواع جديدة من الموظفين دون تعديل منطق معالجة الرواتب.

**معيار النجاح:**

تم تعريف كلاس أساسي مجرد Employee يحتوي على الدالة calculate_salary()، وأعيد تعريف الدالة في FullTimeEmployee وPartTimeEmployee، مع الحفاظ على معادلات الرواتب والنتائج الأصلية.
