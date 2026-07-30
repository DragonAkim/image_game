import random

class Apple():
    def __init__(self, spawnmin, spawnmax, y, floor, gravityforce, width =32, height=32):
        self.__min = spawnmin
        self.__max = spawnmax
        self.__floory = floor
        
        self.x = random.uniform(self.__min + width, self.__max - width)
        self.y = y
        self.width = width
        self.height = height
        self.__gravityforce = gravityforce
        self.__gravity = 10
        self.__rotationdir = random.choice([1, -1])
        self._direction = 0
        
    def update(self) -> bool:
        self.__gravity += self.__gravityforce
        self._direction += self.__rotationdir * self.__gravity
        self.y += self.__gravity
        if self.y >= self.__floory: return True
        return False