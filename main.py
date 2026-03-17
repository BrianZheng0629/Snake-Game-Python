#'最終版'
#"初始設定區"
import pygame as py
import sys
import random as rm
py.init() 
py.mixer.init() 
screen=py.display.set_mode((600,390))  
py.display.set_caption('Snake') 

x,y=300,180
body=[(x,y),(x-30,y),(x-60,y)] 
speed=30 
dx=0
dy=0

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
YELLOW=(255,255,0)
EARTH_YELLOW = (210, 180, 80)

eat_sound=py.mixer.Sound("eat.wav") 
die_sound=py.mixer.Sound("gameover.wav")
current_bgm=None

score=0 
score_record=[0]
Best_score=0

font=py.font.SysFont(None,30)
Font=py.font.SysFont(None,50)

state='menu' 
menu_item=['START','MODE','HELP']
menu_index=0 

speed_factor=1.0
speed_option=[('Easy Mode(0.5x)',0.5),('Normal Mode(1.0x)',1.0),('Hard Mode(1.5x)',1.5)]
speed_index=1

def place_food(): 
        fx=rm.randrange(0,600,30)
        fy=rm.randrange(0,390,30)
        while (fx,fy)  in body:
            fx=rm.randrange(0,600,30)
            fy=rm.randrange(0,390,30)
        return fx,fy
food_x,food_y=place_food()

def reset_game():
    global x, y, dx, dy, body, food_x, food_y, score 
    x,y=300,180
    dx,dy=0,0
    body=[(x,y),(x-30,y),(x-60,y)]
    food_x,food_y=place_food()
    score=0

def draw_gameover():
    screen.fill(BLACK)
    game_over_text=Font.render('Game Over',True,RED)
    score_text=font.render(f'Score:{score}',True,WHITE)
    Best_score_text=font.render(f'Best Score:{Best_score}',True,WHITE)
    restart_text=font.render('Press ENTER to restart.',True,YELLOW)
    home_text=font.render('Press ESC to return to the Main Menu',True,YELLOW)
    screen.blit( game_over_text,(200,120))
    screen.blit(score_text,(250,180))
    screen.blit(Best_score_text,(230,210))
    screen.blit(restart_text,(190,240))
    screen.blit(home_text,(140,270))

def draw_grid():
    for i in range(0,600,30):
        py.draw.line(screen,WHITE,(i,0),(i,390),1)
    for j in range(0,390,30):
        py.draw.line(screen,WHITE,(0,j),(600,j),1)

def draw_food_snake():
    py.draw.circle(screen,RED,(food_x+15,food_y+15),13)
    for i,(bx,by) in enumerate(body):
        if i==0:
            py.draw.rect(screen,EARTH_YELLOW,(bx,by,30,30)) 
        else:
            py.draw.rect(screen,YELLOW,(bx,by,30,30))

def draw_score():
    score_text=font.render(f'Score:{score}',True,WHITE)
    Best_score_text=font.render(f'Best Score:{Best_score}',True,WHITE)
    screen.blit(score_text,(10,10))
    screen.blit(Best_score_text,(10,30))

def play_music(track):
    global current_bgm
    if current_bgm!=track:
        py.mixer.music.stop()
        if track is not None:
           py.mixer.music.load(track) 
           py.mixer.music.play(-1)
        current_bgm=track

def draw_menu():
    screen.fill(BLACK)
    title_text=Font.render('Snake Game',True,RED) 
    screen.blit(title_text,(200,80))
    for i,text in enumerate(menu_item):
        color=(YELLOW if i==menu_index else WHITE)
        items=font.render(text,True,color)
        screen.blit(items,(220,150+40*i))

def draw_speed_setting():
    screen.fill(BLACK)
    title_speed=Font.render('Speed Setting',True,RED)
    screen.blit(title_speed,(190,80))
   
    for i,(Text,factor) in enumerate(speed_option):
        Color=(YELLOW if i==speed_index else WHITE)
        line=font.render(Text,True,Color)
        screen.blit(line,(220,130+40*i))
        
    hint=font.render('Press ENTER to confirm',True,YELLOW)
    screen.blit(hint,(200,130+40*3))

def draw_help():
    screen.fill(BLACK)
    title=Font.render('How to Play',True,RED)
    line1=font.render('1.Use the Arrow Keys to control the snake.',True,WHITE)
    line2=font.render("P.S. The snake's head is earth-yellow, ",True,YELLOW)
    line3=font.render('       and the snake cannot reverse direction.',True,YELLOW)
    line4=font.render('2.Eat the red food to grow longer and increase ',True,WHITE)
    line5=font.render('   your score.',True,WHITE)
    line6=font.render('3.Avoid hitting the walls or your own body ',True,WHITE)
    line7=font.render('   — doing so will cause a Game Over.',True,WHITE)
    line8=font.render("4.In the Main Menu, you can select MODE ",True,WHITE)
    line9=font.render("   to adjust the snake's movement speed.",True,WHITE)
    line10=font.render('5.ESC — Return to the Main Menu',True,YELLOW)

    screen.blit(title,(200,40))
    lines=[line1,line2,line3,line4,line5,line6,line7,line8,line9,line10]
    for i,texts in enumerate(lines):
        screen.blit(texts,(55,80+i*30))    

clock=py.time.Clock() 

#"核心邏輯區"
while True:  
    for event in py.event.get():
        if event.type==py.QUIT:
           py.quit() 
           sys.exit()

        if event.type==py.KEYDOWN:
            if state=='menu':
                if event.key==py.K_UP:
                    menu_index-=1
                elif event.key==py.K_DOWN:
                    menu_index+=1
                if menu_index<0:
                    menu_index=2
                elif menu_index>2:
                    menu_index=0
                if event.key==py.K_RETURN:
                    if menu_index==0:
                        reset_game()
                        state='playing'
                    elif menu_index==1:
                        state='speed_setting'
                    else:
                        state='help'
            
            elif state=='speed_setting':
                if event.key==py.K_UP:
                    speed_index-=1
                elif event.key==py.K_DOWN:
                    speed_index+=1
                if speed_index<0:
                    speed_index=2
                elif speed_index>2:
                    speed_index=0
                if event.key==py.K_RETURN:
                    _,factor=speed_option[speed_index]
                    speed_factor=factor
                if event.key==py.K_ESCAPE:
                    state='menu'
            
            elif state=='help':
                if event.key==py.K_ESCAPE:
                    state='menu'
            
            elif state=='gameover': 
                if event.key==py.K_RETURN:
                    reset_game()
                    state='playing'
                elif event.key==py.K_ESCAPE:
                    state='menu'
            
    if state=='playing': 
        key=py.key.get_pressed()
        if key[py.K_UP] and dy!=speed: 
            dx,dy=0,-speed
        elif key[py.K_DOWN]and dy!=-speed:
            dx,dy=0,speed
        elif key[py.K_RIGHT]and dx!=-speed:
            dx,dy=speed,0
        elif key[py.K_LEFT]and dx!=speed:
                if dx==0 and dy==0:
                    pass
                else:
                    dx,dy=-speed,0
        else:
            pass

        if x<0 or x>600-30 or y<0 or y>390-30:
            die_sound.play() 
            state='gameover'    
        else: 
            if dx==0 and dy==0:
                pass
            else:
                x+=dx
                y+=dy
                body.insert(0,(x,y))
                    
                if (x,y) in body[1:]:
                    die_sound.play() 
                    state='gameover'

                if (x,y)==(food_x,food_y):
                    for i in range(3):
                        eat_sound.play()
                    score+=1
                    score_record.append(score)
                    Best_score=max(score_record)
                    food_x,food_y=place_food()
                else:
                    body.pop()

    #"背景音樂區"
    if state=='menu' or state=='speed_setting' or state=='help':
        play_music("menu_bgm.mp3")
    elif state=='playing':
        play_music("bgm.mp3")
    elif state=='gameover':
        play_music(None)

    #"遊戲繪圖區"
    if state=='menu':
        draw_menu()
       
    elif state=='speed_setting':
        draw_speed_setting()
       
    elif state=='help':               
        draw_help()
        
    elif state=='playing':
        screen.fill(BLACK)
        draw_grid()
        draw_food_snake() 
        draw_score()

    elif state=='gameover': 
        draw_gameover()
       
    py.display.flip() 
    clock.tick(int(10*speed_factor)) 