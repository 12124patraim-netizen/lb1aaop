from abc import ABC, abstractmethod

class Position(ABC):
    @abstractmethod
    def get_title(self) -> str:
        pass

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

class DepartmentHead(Position):
    def get_title(self) -> str: return "Начальник відділу"
    def calculate_salary(self) -> float: return 45000.0

class ChiefEngineer(Position):
    def get_title(self) -> str: return "Головний інженер"
    def calculate_salary(self) -> float: return 36000.0

class SoftwareEngineer(Position):
    def get_title(self) -> str: return "Інженер-програміст"
    def calculate_salary(self) -> float: return 35000.0

class SystemAdministrator(Position):
    def get_title(self) -> str: return "Системний адміністратор"
    def calculate_salary(self) -> float: return 22000.0


#(Делегатор)

class Employee:
    def __init__(self, name: str, age: int, experience_years: int, position: Position):
        self.name = name
        self.age = age
        self.experience_years = experience_years
        self._position = position # Делегований об'єкт

    def promote(self, new_position: Position):
        self._position = new_position
        print(f"\n[Успіх] {self.name} переведений на посаду: {self._position.get_title()}!")

    def get_position_title(self) -> str:
        return self._position.get_title()

    def get_salary(self) -> float:
        return self._position.calculate_salary()

    def get_personal_info(self) -> str:
        return (f"Працівник: {self.name}, {self.age} років (Досвід: {self.experience_years} р.) | "
                f"Посада: {self.get_position_title()} | Зарплата: {self.get_salary()} грн")


def get_position_choice():
    """Допоміжна функція для вибору посади користувачем"""
    positions = {
        '1': DepartmentHead(),
        '2': ChiefEngineer(),
        '3': SoftwareEngineer(),
        '4': SystemAdministrator()
    }
    
    print("\nДоступні посади:")
    print("1. Начальник відділу")
    print("2. Головний інженер")
    print("3. Інженер-програміст")
    print("4. Системний адміністратор")
    
    while True:
        choice = input("Оберіть номер посади (1-4): ").strip()
        if choice in positions:
            return positions[choice]
        print("[Помилка] Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    employees = []
    
    print("=== Система управління персоналом ІТ-відділу (Delegation Pattern) ===")
    
    while True:
        print("\n--- Головне меню ---")
        print("1. Додати нового працівника")
        print("2. Показати всіх працівників та їх зарплати")
        print("3. Змінити посаду працівнику (Демонстрація делегування)")
        print("4. Вийти")
        
        action = input("Оберіть дію (1-4): ").strip()
        
        if action == '1':
            print("\n--- Додавання працівника ---")
            name = input("Введіть ПІБ: ").strip()
            try:
                age = int(input("Введіть вік: ").strip())
                exp = int(input("Введіть досвід роботи (років): ").strip())
            except ValueError:
                print("[Помилка] Вік та досвід мають бути числами. Спробуйте ще раз з головного меню.")
                continue
                
            position = get_position_choice()
            new_employee = Employee(name, age, exp, position)
            employees.append(new_employee)
            print(f"\n[Успіх] Працівника {name} успішно додано!")
            
        elif action == '2':
            print("\n--- Список працівників ---")
            if not employees:
                print("Список порожній.")
            else:
                for i, emp in enumerate(employees, start=1):
                    # Виклик get_personal_info автоматично використовує делегування
                    print(f"{i}. {emp.get_personal_info()}")
                    
        elif action == '3':
            if not employees:
                print("\n[Інфо] Спочатку додайте хоча б одного працівника.")
                continue
                
            print("\n--- Зміна посади ---")
            for i, emp in enumerate(employees, start=1):
                print(f"{i}. {emp.name} (Поточна посада: {emp.get_position_title()})")
                
            try:
                emp_index = int(input(f"Оберіть номер працівника (1-{len(employees)}): ").strip()) - 1
                if 0 <= emp_index < len(employees):
                    selected_emp = employees[emp_index]
                    print(f"\nОберіть нову посаду для {selected_emp.name}:")
                    new_position = get_position_choice()
                    
                    # ДЕМОНСТРАЦІЯ ШАБЛОНУ
                    selected_emp.promote(new_position)
                else:
                    print("[Помилка] Невірний номер працівника.")
            except ValueError:
                print("[Помилка] Введіть коректне число.")
                
        elif action == '4':
            print("Роботу завершено. До побачення!")
            break
            
        else:
            print("[Помилка] Невідома команда. Оберіть число від 1 до 4.")