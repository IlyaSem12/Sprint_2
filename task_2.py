class Movie:
    #Объявляем метод __init__
    def __init__(self):
        self.movies = []

    def add_movie(self, movie:str):
        """Метод добавляет в конец списока фильм"""
        self.movies.append(movie)
    
class Comedy(Movie):    
    def add_movie(self, movie:str) -> str:
        """Метод добавляет в список фильмов комедии"""
        super().add_movie(movie) #вызываем add_movie
        return f"Комедии: {self.movies}"

class Drama(Movie):
    def add_movie(self, movie:str) -> str:
        """Метод добавляет в список фильмов драму"""
        super().add_movie(movie) #вызываем add_movie
        return f"Драмы: {self.movies}"
    

#Создаем объект класса
comedy = Comedy()
print(comedy.add_movie('Большой куш'))
#Создаем объект класса
drama = Drama()
print(drama.add_movie('Оружейный барон'))