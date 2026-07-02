import math


class Workout:
    def __init__(self):
        pass

    def angle_calculator(self, p1, p2, p3):
        return math.degrees(math.atan2(p3.y - p2.y, p3.x - p2.x) - math.atan2(p1.y - p2.y, p1.x - p2.x))
        
