import pygame
pygame.init()

screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Oops")
class Rect():
    def __init__(self,x,y,width,height,c):
        self.colour = c
        self.x = x 
        self.y = y
        self.w = width
        self.h = height
        self.dim = (self.x,y,width,height)
    def draw(self):
        pygame.draw.rect(screen,self.colour,self.dim)
    def move(self):
        self.x += 1
        pygame.draw.rect(screen,self.colour,(self.x,self.y,self.w,self.h))
        
            
#red = Rect(100,100,100,100,"red")
#red.colour = "blue"
#red.draw()
#red.move()
r = []
while True:
    screen.fill("black")
    for e in pygame.event.get():
        if e.type == pygame.MOUSEBUTTONDOWN:
            print(e.pos)
            red = Rect(e.pos[0],e.pos[1],100,100,"red")
            red.colour = "blue"
            r.append(red)
            red.draw()
            
        if e.type == pygame.QUIT:
            pygame.quit()
    for i in r:
        i.move()        
    pygame.display.update()

        
        
