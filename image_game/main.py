import pynput as p
import time as t
import modules.draw as d
import math as m
import modules.player as P
import modules.apple as a

allkeys = {'a': 0, 'd': 0, 'o': 0}

def col_rects(xy0:list[int], xy1:list[int], xy2:list[int], xy3:list[int]) -> bool:
    '''
    does collision between 2 rectangles
    '''
    all = [[xy0, xy1], [xy2, xy3]]
    
    for i in range(2):
        _ = (i+1)%2
        for j in range(2):
            for k in range(2):
                if all[_][1][0] >= all[i][j][0] >= all[_][0][0]:
                    if all[_][1][1] >= all[i][k][1] >= all[_][0][1]:
                        return True
    return False

def press(key):
    global allkeys
    _ = 0
    try:
        key.char
        _ = 1
    except:
        _ = 0
        
    if _ == 1:
        if key.char == 'a':
            allkeys['a'] = 1
        elif key.char == 'd':
            allkeys['d'] = 1
        elif key.char == 'o':
            allkeys['o'] = 1

def release(key):
    global allkeys
    _ = 0
    try:
        key.char
        _ = 1
    except:
        _ = 0
            
    if _ == 1:
        if key.char == 'a':
            allkeys['a'] = 0
        elif key.char == 'd':
            allkeys['d'] = 0

keyboard = p.keyboard.Listener(
    on_press=press,
    on_release=release
)

keyboard.start()

player = P.player(320, 400, 60, 38)

# board = d.board(210, 150)



board = d.board(700, 500, (0, 235, 255))
board.load_image('media/Apple.png', 'apple')
board.load_image('media/Bowl.png', 'bowl')

key_press = False
score = 0

_timer = t.time() + a.random.uniform(0.5, 5.0)
apples : list[a.Apple] = []
counter: int
i : int

while allkeys['o'] == 0:
    
    board.erase_board()
    
    if not key_press:
        board.draw_text("a and d to move, press 'o' to quit", (10, 10))
        
    board.draw_text(f"score: {score}", (10, 20))

    board.draw_image('bowl', (player.x, 400))
    # board.draw_rect((player.x, player.y), (player.x + player.width, player.y + player.height))
    
    for i in range(len(apples)):
            board.draw_image('apple', (m.floor(apples[i].x), m.floor(apples[i].y)), rotation=apples[i]._direction)
            # board.draw_rect((apples[i].x, apples[i].y), (apples[i].x + apples[i].width, apples[i].y + apples[i].height))
    
    board.Board.save("execution.jpg")
    
    if not key_press:
        if allkeys['a'] == 1 or allkeys['d'] == 1:
            key_press = True
            
    if _timer <= t.time():
        apples.append(a.Apple(0, 700, 0, 500, 0.05))
        _timer = t.time() + a.random.randint(1, 5)
    
    player.move(20)
    player.update(allkeys)
    
    i = 0
    counter = 0
    _selected : a.Apple
    while counter < len(apples):
        _selected = apples[i]
        
        if col_rects((player.x, player.y), (player.x + player.width*2, player.y + player.height*2), (_selected.x, _selected.y), (_selected.x + _selected.width*2, _selected.y + _selected.height)*2):
            apples.pop(i)
            i -= 1
            score += 1
        
        elif apples[i].update(): 
            apples.pop(i)
            i -= 1
            score -= 1
        
        i += 1
        counter += 1
    
    
    t.sleep(0.1)
    
board.erase_board()
board.draw_text("you quit the game.", (325, 250))
board.draw_text(f"score: {score}", (325, 270))
board.Board.save("execution.jpg")