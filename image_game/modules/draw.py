import PIL as p
import PIL.Image as im
import PIL.ImageDraw as draw
from copy import *


# _ = im.open("media/Apple.png")

# _ = _.resize((64, 64))

# _.save("media/Apple.png")

# print (_.width, _.height)

class board():
    def __init__(self, width: int, height: int, bgcolor: tuple[int] = (255, 255, 255)):
        self.width = width
        self.height = height
        self.bg = bgcolor
        self.__board = im.new("RGB",(width, height), bgcolor)
        self.Board = im.new("RGB",(width, height), bgcolor)
        self.__drawmode = "RGB"
        self.__draw = draw.Draw(self.Board, self.__drawmode)
        self.__loadedimages = []

    def erase_board(self):
        self.__draw.rectangle((0, 0, self.width, self.height), self.bg, self.bg)
        
    def draw_rect(self, coords: tuple[int, int] = (0, 0), coords2 : tuple[int, int] = (1, 1), fill: str = (0, 0, 0), outline: str = (0, 0, 0)):
        self.__draw.rectangle((coords[0], coords[1], coords2[0], coords2[1]), fill=fill, outline=outline)
    
    def draw_text(self, text, coords: tuple[int, int] = (0, 0), fill: str = (0, 0, 0)):
        self.__draw.text(coords, text, fill)
        
    def load_image(self, imageFileName, imageName):
        self.__loadedimages.append((imageName, im.open((imageFileName))))
        
    def draw_image(self, imageName, coords: tuple[int, int] = (0, 0), rotation = 0):
        imageFile : im.Image
        for i in range(len(self.__loadedimages)):
            if self.__loadedimages[i][0] == imageName:
                imageFile = self.__loadedimages[i][1]
        
        _other = imageFile.rotate(rotation)       
        self.Board.paste(_other, coords)
