import pygame,pyautogui
pygame.init()
WIDTH,HEIGHT=pyautogui.size()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
class Recycle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("bin.png")
        self.image=pygame.transform.scale(self.image,(60,80))
        self.rect=self.image.get_rect()
Better_world=pygame.sprite.Group()
bin=Recycle()
Better_world.add(bin)
Recycling=pygame.image.load("green.png")
Recycling=pygame.transform.scale(Recycling,(WIDTH,HEIGHT))
while True:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            pygame.quit()
    screen.blit(Recycling,(0,0))
    Better_world.draw(screen)
    pygame.display.update()
    movement=pygame.key.get_pressed()
    if movement[pygame.K_RIGHT]:
        if bin.rect.x<WIDTH-60:
            bin.rect.x+=5
    if movement[pygame.K_LEFT]:
        if bin.rect.x>0:
            bin.rect.x-=5
    if movement[pygame.K_UP]:
        if bin.rect.y>0:
            bin.rect.y-=5
    if movement[pygame.K_DOWN]:
        if bin.rect.y<HEIGHT-60:
            bin.rect.y+=5
        