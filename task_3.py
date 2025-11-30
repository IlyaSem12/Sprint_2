class PointsForPlace:
    @staticmethod
    def get_points_for_place(place:int) -> int | str:
        """Метод возвращает очки за место участника"""
        points = 0
        if place > 100:
            return 'Баллы начисляются только первым 100 участникам'
        elif place < 1: 
            return 'Спортсмен не может занять нулевое или отрицательное место'
        
        points = 101 - place
        return points
    
class PointsForMeters:
    @staticmethod
    def get_points_for_meters(meters:int) -> float | str:
        """Метод возвращает очки за метры"""
        points = 0
        if meters < 0: 
            return'Количество метров не может быть отрицательным'

        points = 0.5 * meters 
        return points


class TotalPoints(PointsForPlace, PointsForMeters):
    def get_total_points(self, meters:int, place:int) -> float:
        """Метод возвращает суммарное колличество очков"""
        total = self.get_points_for_place(place) + self.get_points_for_meters(meters)
        return total

points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10)) 