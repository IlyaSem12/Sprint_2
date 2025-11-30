class Results:
    def __init__(self, victories:int, draws:int, losses:int):
        self.victories = victories
        self.draws = draws
        self.losses = losses


class Football(Results):
    def  __init__(self, victories, draws, losses):
        super().__init__(victories, draws, losses)
    
    def number_of_wins(self) -> str:
        '''Метод возвращает колличество футбольных побед'''
        return f'Футбольных побед: {self.victories}'
    
    def number_of_draws(self) -> str:
        '''Метод возвращает колличество футбольных ничьих'''
        return f'Футбольных ничьих: {self.draws}'
    
    def number_of_losses(self) -> str:
        '''Метод возвращает колличество футбольных поражений'''
        return f'Футбольных поражений: {self.losses}'

    def total_points(self) -> str:
        '''Метод возвращает колличество общее количество очков'''
        return f'Общее количество очков: {3 * self.victories + self.draws}'
    

class Hockey(Results):
    def  __init__(self, victories, draws, losses):
        super().__init__(victories, draws, losses)
    
    def number_of_wins(self) -> str:
        '''Метод возвращает колличество хоккейных побед'''
        return f'Хоккейных побед: {self.victories}'
    
    def number_of_draws(self) -> str:
        '''Метод возвращает колличество хоккейных ничьих'''
        return f'Хоккейных ничьих: {self.draws}'
    
    def number_of_losses(self) -> str:
        '''Метод возвращает колличество хоккейных поражений'''
        return f'Хоккейных поражений: {self.losses}'

    def total_points(self) -> str:
        '''Метод возвращает колличество общее количество очков'''
        return f'Общее количество очков: {2 * self.victories + self.draws}'
    
#Создаем объекты классов
football_team = Football(2, 2, 2)
hockey_team = Hockey(2, 2, 2)

for team in (football_team, hockey_team):
    print(team.number_of_wins())
    print(team.number_of_draws())
    print(team.number_of_losses())
    print(team.total_points())