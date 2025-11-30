class EmployeeSalary:
    def __init__(self, name:int, hours:int, rest_days:int, email:str):
        self.hourly_payment = 400
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name:int, hours:int, rest_days:int, email:str):
        """Метод рассчитывает часы работы, исходя из количества выходных"""
        if hours is None:
            hours = (7 - rest_days) * 8
        
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name:int, hours:int, rest_days:int, email:str):
        """Метод генерирует email"""
        if email is None:
            self.email = f"{self.name}@email.com"

        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, value:int | float):
        """Метод меняет значение переменной hourly_payment"""
        cls.hourly_payment = value
    
    def salary(self) -> int | float:
        return self.hours * self.hourly_payment
    

