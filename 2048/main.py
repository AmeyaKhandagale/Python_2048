import pygame
import sys
import helpers as game

# hard coding some variables
block_size=90
border_size=10
cell_size=block_size+border_size
cell_number=4


# initialization
pygame.init()
pygame.mixer.init()
screen=pygame.display.set_mode(((cell_size * cell_number)+border_size+330, (cell_size * cell_number)+border_size))
pygame.display.set_caption("2048")
clock=pygame.time.Clock()
game_screen=pygame.Surface(((cell_size * cell_number)+border_size,(cell_size * cell_number)+border_size))
GAME_STATE="MAIN_MENU"

# used to draw common elements
class drawer :
    def __init__(self,grid:list):
        self.grid=grid
        self.light_tile_Colors = {2 : (238, 228, 218),
                                  4 : (237, 224, 200),
                                  8 : (242, 177, 121),
                                  16 : (245, 149, 99),
                                  32 : (246, 124, 95),
                                  64 : (246, 94, 59),
                                  128 : (237, 207, 114),
                                  256 : (237, 204, 97),
                                  512 : (243, 200, 80),
                                  1024 : (249, 197, 63),
                                  2048 : (255, 194, 46),
                                  4096 : (96, 60, 184),
                                  8192 : (72, 118, 255),
                                  16384 : (0, 180, 216),
                                  32768 : (0, 200, 140),
                                  65536 : (255, 176, 0),
                                  131072 : (255, 136, 0)}
        
        self.dark_tile_Colors = {2 : (17, 27, 37),
                                 4 : (18, 31, 55),
                                 8 : (13, 78, 134),
                                 16 : (10, 106, 156),
                                 32 : (9, 131, 160),
                                 64 : (9, 161, 196),
                                 128 : (18, 48, 141),
                                 256 : (18, 51, 158),
                                 512 : (12, 55, 170),
                                 1024 : (6, 58, 192),
                                 2048 : (0, 61, 209),
                                 4096 : (159, 190, 71),
                                 8192 : (183, 137, 0),
                                 16384 : (255, 75, 39),
                                 32768 : (255, 55, 115),
                                 65536 : (0, 79, 255),
                                 131072 : (0, 119, 255)}


    def drawGrid(self,colorMode) : # used to draw the main grid
        if colorMode=='light' :
            bg_color=(187, 173, 160)
            blank_color=(205, 193, 180)
        elif colorMode=='dark' :
            bg_color=(68, 82, 95)
            blank_color=(50, 62, 75)
        font = pygame.font.Font(None, 36)
        game_screen.fill(bg_color)
        for x in range(len(self.grid)) :
            for y in range(len(self.grid[x])) :
                if self.grid[x][y]!=0 :
                    if colorMode=='light' :
                        if self.grid[x][y] in [2,4] :
                            text_color=(119, 110, 101)
                        else :
                            text_color=(249, 246, 242)
                        bg_color = self.light_tile_Colors[self.grid[x][y]]
                    elif colorMode=='dark' :
                        if self.grid[x][y] in [2,4] :
                            text_color=(136, 145, 154)
                        else :
                            text_color=(6, 9, 13)
                        bg_color = self.dark_tile_Colors[self.grid[x][y]]
                    y_pos=int(x * cell_size+border_size)
                    x_pos=int(y * cell_size+border_size)
                    block_rect=pygame.Rect(x_pos, y_pos, block_size, block_size)
                    text = font.render(str(self.grid[x][y]), True, text_color)
                    text_rect = text.get_rect(center=block_rect.center)
                    pygame.draw.rect(game_screen, bg_color, block_rect)
                    game_screen.blit(text, text_rect)
                else :
                    y_pos=int(x * cell_size+border_size)
                    x_pos=int(y * cell_size+border_size)
                    block_rect=pygame.Rect(x_pos, y_pos, block_size, block_size)
                    pygame.draw.rect(game_screen, blank_color, block_rect)

    def drawMessage(self,message:str) : # used to draw small text / information
        messageFont = pygame.font.Font(None, 60)
        message_bgRect=pygame.Rect(80,145,250,120)
        messageSurface=messageFont.render(message, True, (0,0,0))
        messageRect=messageSurface.get_rect(center=(205,205))
        pygame.draw.rect(game_screen, (255,255,255), message_bgRect)
        game_screen.blit(messageSurface, messageRect)

    def drawText(self,fontSize,x,y,bgW,bgH,bgColor,textColor,text) : # same as drawMessage but you can adjust the variables
        infoFont=pygame.font.Font(None, fontSize)
        info_bgRect=pygame.Rect(x,y,bgW,bgH)
        info_surface=infoFont.render(text, True, textColor)
        info_rect=info_surface.get_rect(topleft=(x,y))
        pygame.draw.rect(screen,bgColor,info_bgRect)
        screen.blit(info_surface,info_rect)

    def drawScore(self,x,y,w,h,text_xy,score_xy,score,score_size,score_text_color,score_color,score_bg_color,text,text_size) : # draws score (that is a number) with a background
        scoreTextFont=pygame.font.Font(None, text_size)
        score_bgRect=pygame.Rect(x,y,w,h)
        scoreText_surface=scoreTextFont.render(text, True, score_text_color)
        scoreText_rect=scoreText_surface.get_rect(topleft=text_xy)
        pygame.draw.rect(screen,score_bg_color,score_bgRect)
        screen.blit(scoreText_surface,scoreText_rect)

        scoreFont=pygame.font.Font(None, score_size)
        score_surface=scoreFont.render(str(score), True, score_color)
        score_rect=score_surface.get_rect(center=score_xy)
        screen.blit(score_surface,score_rect)

    def drawScoreboard(self,score:int,highScore:int,colorMode) : # draws the side panel on the left of the main grid
        if colorMode=='light' :
            title_bg_color=(227, 213, 200)
            title_text_color=(82, 78, 75)
            text_bg_color=(227, 213, 200)
            text_text_color=(0,0,0)
            score_color=(255,255,255)
            score_bg_color=(160, 150, 140)
            score_text_color=(235,235,235)
        elif colorMode=='dark' :
            title_bg_color=(28,42,55)
            title_text_color=(173, 177, 180)
            text_bg_color=(28,42,55)
            text_text_color=(255,255,255)
            score_color=(0,0,0)
            score_bg_color=(95, 105, 115)
            score_text_color=(20,20,20)
        self.drawText(168,24,10,275,95,title_bg_color,title_text_color,"2048")
        self.drawText(24,15,120,300,17,text_bg_color,text_text_color,"Make 2048 by merging tiles to win")
        self.drawScore(50,170,90,50,(72,175),(93,204),score,24,score_text_color,score_color,score_bg_color,"SCORE",18)
        self.drawScore(190,170,90,50,(197,175),(233,204),highScore,24,score_text_color,score_color,score_bg_color,"HIGH SCORE",18)

    def drawAlphaTitle(self,fontSize,x,y,bgW,bgH,bgColor,textColor,text) : # draws text that can be transparent
        titleFont=pygame.font.Font(None, fontSize)
        title_bgSurface=pygame.Surface((bgW,bgH), pygame.SRCALPHA)
        title_bgSurface.fill(bgColor)
        title_bgRect=title_bgSurface.get_rect(topleft=(x,y))
        title_surface=titleFont.render(text, True, textColor)
        title_rect=title_surface.get_rect(topleft=(x,y))
        screen.blit(title_bgSurface,title_bgRect)
        screen.blit(title_surface,title_rect)

class Button : # very handy
    def __init__(self,x,y,text,w,h,text_size,play_sound) :
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.text=text
        self.text_size=text_size
        self.button_bgRect=pygame.Rect(self.x,self.y,self.w,self.h)
        self.clicked=False
        self.pressed=False
        self.click_sound=pygame.mixer.Sound(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\click-sound.mp3")
        self.play_sound=play_sound

    def drawButton(self,bg_color,text_color,hover_color,hover_textColor) :
        m_pos=pygame.mouse.get_pos()
        buttonFont=pygame.font.Font(None, self.text_size)
        if self.button_bgRect.collidepoint(m_pos) :
            b_color=hover_color
            t_color=hover_textColor
        else :
            b_color=bg_color
            t_color=text_color
        button_surface=buttonFont.render(self.text, True, t_color)
        button_rect=button_surface.get_rect(center=(self.button_bgRect.centerx,self.button_bgRect.centery))
        pygame.draw.rect(screen,b_color,self.button_bgRect)
        screen.blit(button_surface,button_rect)

    def is_clicked(self) :
        m_pos=pygame.mouse.get_pos()
        if pygame.mouse.get_pressed()[0]==1 and self.button_bgRect.collidepoint(m_pos) :
            self.pressed=True
        if pygame.mouse.get_pressed()[0]==0 and self.button_bgRect.collidepoint(m_pos) and self.pressed :
            if self.pressed :
                self.pressed=False
                self.clicked=True
        if self.clicked :
            self.clicked=False
            if self.play_sound :
                self.click_sound.play()
            return True
        return False

    def updateSound(self,soundState) :
        self.play_sound=soundState

class Switch : # very handy
    def __init__(self,x,y,w,h,state,play_sound):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.background=pygame.Rect(self.x,self.y,self.w*2,self.h)
        self.triggered=False
        self.state=state
        self.click_sound=pygame.mixer.Sound(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\click-sound.mp3")
        self.play_sound=play_sound

    def drawSwitch(self,switch_color,bg_color_on,bg_color_off) :
        if self.state=='on' :
            bg_color=bg_color_on
            switch_x=self.x+self.w
        elif self.state=='off' :
            bg_color=bg_color_off
            switch_x=self.x
        switch=pygame.Rect(switch_x,self.y,self.w,self.h)
        pygame.draw.rect(screen,bg_color,self.background)
        pygame.draw.rect(screen,switch_color,switch)

    def updateState(self) :
        m_pos=pygame.mouse.get_pos()
        if pygame.mouse.get_pressed()[0]==1 and not self.background.collidepoint(m_pos) :
            self.triggered=True
        if self.background.collidepoint(m_pos) :
            if pygame.mouse.get_pressed()[0]==1 and self.triggered==False and self.state=='off':
                self.triggered=True
                if self.play_sound :
                    self.click_sound.play()
                self.state='on'
            if pygame.mouse.get_pressed()[0]==1 and self.triggered==False and self.state=='on':
                self.triggered=True
                if self.play_sound :
                    self.click_sound.play()
                self.state='off'
        if pygame.mouse.get_pressed()[0]==0 :
            self.triggered=False

    def get_state(self) :
        return self.state

    def updateSound(self,soundState) :
        self.play_sound=soundState

class GAME : # this class contains all the states of the game
    def __init__(self):
        self.gameGrid=[[0 for _ in range(4)] for _ in range(4)] # make the grid with all blank spaces
        self.proceed=False # flag for if the user wants to play even after making 2048
        self.play_bg_sound=False # flag to help communicate between different states about whether to play the background sound
        self.play_sound_effects=False # flag to help communicate between different states about whether to play the sound effects
        # initialization
        pygame.mixer.music.load(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\2048background_sound.mp3")
        self.gameOver_sound=pygame.mixer.Sound(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\game-over-sound.wav")
        self.win_sound=pygame.mixer.Sound(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\win-sound.wav")
        self.click_sound=pygame.mixer.Sound(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\audio\click-sound.mp3")
        self.color_mode='light'
        self.dark_mode_switch_state='off'
        self.sound_effects_switch_state='off'
        self.bg_sound_switch_state='off'
        pygame.mixer.music.play(-1) # starts the background sound
        pygame.mixer.music.pause() # pauses the background sound by default if the game is started

    def main_menu(self,game_state) :
        # set the colors according to the mode
        if self.color_mode=='light' :
            bg_color=(248, 235, 228)
            button_bg_color=(176, 92, 50)
            button_text_color=(255, 255, 255)
            button_hover_bg_color=(156, 78, 40)
            button_hover_text_color=(248, 235, 228)
            title_text_color=(60, 55, 50)
            title_bg_color=(248, 235, 228)
        elif self.color_mode=='dark' :
            bg_color=(7, 20, 27)
            button_bg_color=(79, 163, 205)
            button_text_color=(0, 0, 0)
            button_hover_bg_color=(99, 172, 215)
            button_hover_text_color=(7, 20, 27)
            title_text_color=(195, 200, 205)
            title_bg_color=(7, 20, 27)
        if self.play_bg_sound : # play background sound if it is switched on
            pygame.mixer.music.unpause()
        # initialization
        screen.fill(bg_color)
        play_button=Button(275,165,"PLAY",180,60,60,self.play_sound_effects)
        options_button=Button(235,245,"OPTIONS",260,60,60,self.play_sound_effects)
        exit_button=Button(275,325,"EXIT",180,60,60,self.play_sound_effects)
        while True : # main loop
            for event in pygame.event.get() : # event loop
                if event.type==pygame.QUIT :
                    pygame.quit()
                    sys.exit()
                if play_button.is_clicked() :
                    game_state="NEW_GAME"
                    pygame.mixer.music.pause()
                    return game_state
                if options_button.is_clicked() :
                    game_state="OPTIONS_MENU"
                    pygame.mixer.music.pause()
                    return game_state
                if exit_button.is_clicked() :
                    pygame.quit()
                    sys.exit()
            # drawing title and buttons
            paint.drawText(220,185,15,360,125,title_bg_color,title_text_color,"2048")
            play_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            options_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            exit_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            pygame.display.update() 
            clock.tick(60)
    
    def options_menu(self,game_state) :
        # set the colors according to the mode
        if self.color_mode=='light' :
            bg_color=(248, 235, 228)
            button_bg_color=(176, 92, 50)
            button_text_color=(255, 255, 255)
            button_hover_bg_color=(156, 78, 40)
            button_hover_text_color=(248, 235, 228)
            text_text_color=(0,0,0)
            text_bg_color=(248, 235, 228)
            switch_color=(185,185,185)
            switch_bg_color_on=(170, 220, 170)
            switch_bg_color_off=(220, 220, 220)
        elif self.color_mode=='dark' :
            bg_color=(7, 20, 27)
            button_bg_color=(79, 163, 205)
            button_text_color=(0, 0, 0)
            button_hover_bg_color=(99, 172, 215)
            button_hover_text_color=(7, 20, 27)
            text_text_color=(255,255,255)
            text_bg_color=(7, 20, 27)
            switch_color=(70,70,70)
            switch_bg_color_on=(85,35,85)
            switch_bg_color_off=(35,35,35)
        if self.play_bg_sound : # play the background sound if it is switched on
            pygame.mixer.music.unpause()
        # initialization
        screen.fill(bg_color)
        Oback_button=Button(275,325,"Back",180,60,60,self.play_sound_effects)
        bg_sound_switch=Switch(520,100,35,35,self.bg_sound_switch_state,self.play_sound_effects)
        sound_effects_switch=Switch(520,160,35,35,self.sound_effects_switch_state,self.play_sound_effects)
        dark_mode_switch=Switch(520,220,35,35,self.dark_mode_switch_state,self.play_sound_effects)
        while True : # main loop
            for event in pygame.event.get() : # event loop
                if event.type==pygame.QUIT :
                    pygame.quit()
                    sys.exit()
                if Oback_button.is_clicked() :
                    game_state="MAIN_MENU"
                    if not self.play_bg_sound :
                        self.bg_sound_switch_state='off'
                    if not self.play_sound_effects :
                        self.sound_effects_switch_state='off'
                    pygame.mixer.music.pause()
                    return game_state
                if bg_sound_switch.get_state()=='off' :
                    self.play_bg_sound=False
                    pygame.mixer.music.pause()
                    self.bg_sound_switch_state='off'
                if bg_sound_switch.get_state()=='on' :
                    self.play_bg_sound=True
                    pygame.mixer.music.unpause()
                    self.bg_sound_switch_state='on'
                if sound_effects_switch.get_state()=='off' :
                    self.play_sound_effects=False
                    Oback_button.updateSound(self.play_sound_effects)
                    bg_sound_switch.updateSound(self.play_sound_effects)
                    sound_effects_switch.updateSound(self.play_sound_effects)
                    dark_mode_switch.updateSound(self.play_sound_effects)
                    self.sound_effects_switch_state='off'
                if sound_effects_switch.get_state()=='on' :
                    self.play_sound_effects=True
                    Oback_button.updateSound(self.play_sound_effects)
                    bg_sound_switch.updateSound(self.play_sound_effects)
                    sound_effects_switch.updateSound(self.play_sound_effects)
                    dark_mode_switch.updateSound(self.play_sound_effects)
                    self.sound_effects_switch_state='on'
                if dark_mode_switch.get_state()=='off' :
                    self.color_mode='light'
                    self.dark_mode_switch_state='off'
                if dark_mode_switch.get_state()=='on' :
                    self.color_mode='dark'
                    self.dark_mode_switch_state='on'
            # drawing all the elements
            Oback_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            paint.drawText(48,100,100,290,35,text_bg_color,text_text_color,"Background Sound")
            paint.drawText(48,100,160,290,35,text_bg_color,text_text_color,"Sound Effects")
            paint.drawText(48,100,220,290,35,text_bg_color,text_text_color,"Dark Mode")
            bg_sound_switch.updateState() # constantly checking if the switch is pressed
            bg_sound_switch.drawSwitch(switch_color,switch_bg_color_on,switch_bg_color_off)
            sound_effects_switch.updateState() # constantly checking if the switch is pressed
            sound_effects_switch.drawSwitch(switch_color,switch_bg_color_on,switch_bg_color_off)
            dark_mode_switch.updateState() # constantly checking if the switch is pressed
            dark_mode_switch.drawSwitch(switch_color,switch_bg_color_on,switch_bg_color_off)
            pygame.display.update() 
            clock.tick(60)     

    def gameOver_menu(self,game_state) :
        # set the according to the mode
        if self.color_mode=='light' :
            overlay_color=(0,0,0,160)
            button_bg_color=(176, 92, 50)
            button_text_color=(255, 255, 255)
            button_hover_bg_color=(156, 78, 40)
            button_hover_text_color=(255,255,255)
            title_text_color=(255,255,255)
            title_bg_color=(0,0,0,0)
        elif self.color_mode=='dark' :
            overlay_color=(255,255,255,160)
            button_bg_color=(79, 163, 205)
            button_text_color=(0, 0, 0)
            button_hover_bg_color=(99, 172, 215)
            button_hover_text_color=(0,0,0)
            title_text_color=(0,0,0)
            title_bg_color=(255,255,255,0)
        if self.play_bg_sound : # play the background sound if it is switched on
            pygame.mixer.music.unpause()
        if self.play_sound_effects : # play the game over sound
            pygame.mixer.music.pause()
            self.gameOver_sound.play()
        # initialization
        playAgain_button=Button(170,240,"Play Again",180,60,40,self.play_sound_effects)
        mainMenu_button=Button(385,240,"Main Menu",180,60,40,self.play_sound_effects)
        overlay=pygame.Surface((740,410), pygame.SRCALPHA)
        overlay.fill(overlay_color)
        screen.blit(overlay,(0,0))
        paint.drawAlphaTitle(124,125,90,246,80,title_bg_color,title_text_color,"Game Over!")
        while True : # main loop
            for event in pygame.event.get() : # event loop
                if event.type==pygame.QUIT :
                    pygame.quit()
                    sys.exit()
                if playAgain_button.is_clicked() :
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="NEW_GAME"
                    if not self.play_bg_sound :
                        self.bg_sound_switch_state='off'
                    if not self.play_sound_effects :
                        self.sound_effects_switch_state='off'
                    pygame.mixer.music.pause()
                    return game_state
                if mainMenu_button.is_clicked() :
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="MAIN_MENU"
                    if not self.play_bg_sound :
                        self.bg_sound_switch_state='off'
                    if not self.play_sound_effects :
                        self.sound_effects_switch_state='off'
                    pygame.mixer.music.pause()
                    return game_state
            # drawing the elements
            playAgain_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            mainMenu_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            pygame.display.update() 
            clock.tick(60)

    def win_menu(self,game_state) :
        # set the colors according to the mode
        if self.color_mode=='light' :
            overlay_color=(0,0,0,160)
            button_bg_color=(176, 92, 50)
            button_text_color=(255, 255, 255)
            button_hover_bg_color=(156, 78, 40)
            button_hover_text_color=(255,255,255)
            title_text_color=(255,255,255)
            title_bg_color=(0,0,0,0)
        elif self.color_mode=='dark' :
            overlay_color=(255,255,255,160)
            button_bg_color=(79, 163, 205)
            button_text_color=(0, 0, 0)
            button_hover_bg_color=(99, 172, 215)
            button_hover_text_color=(0,0,0)
            title_text_color=(0,0,0)
            title_bg_color=(255,255,255,0)
        if self.play_bg_sound : # play the background sound if it is switched on
            pygame.mixer.music.unpause()
        if self.play_sound_effects : # play the win sound
            self.win_sound.play()
        # initialization
        playAgain_button=Button(80,240,"Play Again",180,60,40,self.play_sound_effects)
        continue_button=Button(277.5,240,"Continue",180,60,40,self.play_sound_effects)
        mainMenu_button=Button(475,240,"Main Menu",180,60,40,self.play_sound_effects)
        overlay=pygame.Surface((740,410), pygame.SRCALPHA)
        overlay.fill(overlay_color)
        screen.blit(overlay,(0,0))
        paint.drawAlphaTitle(145,125,90,246,80,title_bg_color,title_text_color,"You Win :)")
        while True : # main loop
            for event in pygame.event.get() : # event loop
                if event.type==pygame.QUIT :
                    pygame.quit()
                    sys.exit()
                if playAgain_button.is_clicked() :
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="NEW_GAME"
                    if not self.play_bg_sound :
                        self.bg_sound_switch_state='off'
                    if not self.play_sound_effects :
                        self.sound_effects_switch_state='off'
                    pygame.mixer.music.pause()
                    return game_state
                if mainMenu_button.is_clicked() :
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="MAIN_MENU"
                    if not self.play_bg_sound :
                        self.bg_sound_switch_state='off'
                    if not self.play_sound_effects :
                        self.sound_effects_switch_state='off'
                    pygame.mixer.music.pause()
                    return game_state
                if continue_button.is_clicked() :
                    paint.grid = self.gameGrid
                    self.tempScore=self.score
                    game_state="NEW_GAME"
                    self.proceed=True
                    pygame.mixer.music.pause()
                    return game_state
            # drawing the elements
            playAgain_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            continue_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            mainMenu_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            pygame.display.update() 
            clock.tick(60)

    def launch_game(self,game_state) :
        # set the colors according to the mode
        if self.color_mode=='light' :
            bg_color=(227, 213, 200)
            button_bg_color=(170, 155, 135)
            button_text_color=(65, 60, 55)
            button_hover_bg_color=(155, 140, 120)
            button_hover_text_color=(80, 70, 60)
        elif self.color_mode=='dark' :
            bg_color=(28, 42, 55)
            button_bg_color=(85, 100, 120)
            button_text_color=(190, 195, 200)
            button_hover_bg_color=(100, 115, 135)
            button_hover_text_color=(175, 185, 195)
        if self.play_bg_sound : # play the bakground sound if it is switched on
            pygame.mixer.music.unpause()
        # initialization
        screen.fill(bg_color)
        newGame_button=Button(10,360,"New Game",150,40,28,self.play_sound_effects)
        Pback_button=Button(170,360,"Back",150,40,28,self.play_sound_effects)
        w_button=Button(142,240,"W",44,44,28,self.play_sound_effects)
        a_button=Button(92,290,"A",44,44,28,self.play_sound_effects)
        s_button=Button(142,290,"S",44,44,28,self.play_sound_effects)
        d_button=Button(192,290,"D",44,44,28,self.play_sound_effects)
        with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt") as highScore_file :
            highScore=int(highScore_file.read())
        if not self.proceed : # check if it is a new game
            self.score=0
            for _ in range(2) :
                game.updateRandomCell(self.gameGrid)
        else :
            self.score=self.tempScore
        while True : # main loop
            for event in pygame.event.get() : # event loop
                if event.type==pygame.QUIT :
                    with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt","w") as highScore_file :
                        highScore_file.write(str(highScore))
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN :
                    if event.key in [pygame.K_w,pygame.K_UP] :
                        if self.play_sound_effects :
                            self.click_sound.play()
                        self.score=game.updateGrid(self.gameGrid,'w',self.score) # this function is in another file and all the basic logic
                    if event.key in [pygame.K_a,pygame.K_LEFT] :
                        if self.play_sound_effects :
                            self.click_sound.play()
                        self.score=game.updateGrid(self.gameGrid,'a',self.score) # this function is in another file and all the basic logic
                    if event.key in [pygame.K_s,pygame.K_DOWN] :
                        if self.play_sound_effects :
                            self.click_sound.play()
                        self.score=game.updateGrid(self.gameGrid,'s',self.score) # this function is in another file and all the basic logic
                    if event.key in [pygame.K_d,pygame.K_RIGHT] :
                        if self.play_sound_effects :
                            self.click_sound.play()
                        self.score=game.updateGrid(self.gameGrid,'d',self.score) # this function is in another file and all the basic logic
                if w_button.is_clicked() :
                    self.score=game.updateGrid(self.gameGrid,'w',self.score) # this function is in another file and all the basic logic
                if a_button.is_clicked() :
                    self.score=game.updateGrid(self.gameGrid,'a',self.score) # this function is in another file and all the basic logic
                if s_button.is_clicked() :
                    self.score=game.updateGrid(self.gameGrid,'s',self.score) # this function is in another file and all the basic logic
                if d_button.is_clicked() :
                    self.score=game.updateGrid(self.gameGrid,'d',self.score) # this function is in another file and all the basic logic
                if newGame_button.is_clicked() :
                    with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt","w") as highScore_file :
                        highScore_file.write(str(highScore))
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="NEW_GAME"
                    self.proceed=False
                    pygame.mixer.music.pause()
                    return game_state
                if Pback_button.is_clicked() :
                    with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt","w") as highScore_file :
                        highScore_file.write(str(highScore))
                    self.gameGrid=[[0 for _ in range(4)] for _ in range(4)]
                    paint.grid = self.gameGrid
                    game_state="MAIN_MENU"
                    pygame.mixer.music.pause()
                    self.proceed=False
                    return game_state
            # drawing all the elements
            highScore=game.updateHighScore(self.score,highScore) # this function is in another file
            paint.drawGrid(self.color_mode)
            screen.blit(game_screen,(330,0))
            paint.drawScoreboard(self.score,highScore,self.color_mode)
            newGame_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            Pback_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            w_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            a_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            s_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            d_button.drawButton(button_bg_color,button_text_color,button_hover_bg_color,button_hover_text_color)
            pygame.display.update()
            # win detection
            if game.check_winOrLose(self.gameGrid,self.proceed)=='win' : # this function is in another file
                with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt","w") as highScore_file :
                    highScore_file.write(str(highScore))
                game_state="WIN_MENU"
                self.proceed=False
                pygame.mixer.music.pause()
                return game_state
            elif game.check_winOrLose(self.gameGrid,self.proceed)=='lose' : # this function is in another file
                with open(r"C:\Users\nilam\OneDrive\Documents\ameya\python\apps\2048\highScore_file.txt","w") as highScore_file :
                    highScore_file.write(str(highScore))
                game_state="GAME_OVER_MENU"
                self.proceed=False
                pygame.mixer.music.pause()
                return game_state
            clock.tick(60)
            
        
mainGame=GAME()
paint=drawer(mainGame.gameGrid)

while True : # state machine
    if GAME_STATE=="MAIN_MENU" :
        GAME_STATE=mainGame.main_menu(GAME_STATE)
    if GAME_STATE=="NEW_GAME" :
        GAME_STATE=mainGame.launch_game(GAME_STATE)
    if GAME_STATE=="OPTIONS_MENU" :
        GAME_STATE=mainGame.options_menu(GAME_STATE)
    if GAME_STATE=="GAME_OVER_MENU" :
        GAME_STATE=mainGame.gameOver_menu(GAME_STATE)
    if GAME_STATE=="WIN_MENU" :
        GAME_STATE=mainGame.win_menu(GAME_STATE)

