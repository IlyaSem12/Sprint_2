class Case:
    def __init__(self, test_case_id:str, name:str, step_description:str, expected_result:str):
        self.test_case_id = test_case_id
        self.name = name
        self.step_description = step_description
        self.expected_result = expected_result

    def print_test_case_info(self):
        """Метод выводит информацию по кейсам"""
        print(f"ID тест-кейса:  {self.test_case_id}"
            f"\nНазвание: {self.name}"
            f"\nОписание шага: {self.step_description}"
            f"\nОжидаемый результат: {self.expected_result}")
        

#Наследуемся от Case
class ExtendedCase(Case):
    #Объявляем метод __init__
    def __init__(self, test_case_id:str, name:str, step_description:str, expected_result:str, precondition:str, environment:str):
        super().__init__(test_case_id, name, step_description, expected_result)
        self.precondition = precondition
        self.environment =  environment
    
    #Переопределяем метод print_test_case_info()
    def print_test_case_info(self):
        """Метод выводит информацию по кейсам"""
        print(f"ID тест-кейса:  {self.test_case_id}"
            f"\nНазвание: {self.name}"
            f"\nОписание шага: {self.step_description}"
            f"\nОжидаемый результат: {self.expected_result}"
            f"\nПредусловие: {self.precondition}"
            f"\nОжидаемый результат: {self.environment}"
        )

#Создаем объект case класса ExtendedCase
case = ExtendedCase('1', 'Наличие кнопки Принять', '1. Открыть вкладку приёма документов 2. Проверить наличие кнопки ', 'Кнопка доступна', 'Открыть сервис', 'Яндекс Браузер')
case.print_test_case_info()