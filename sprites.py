import pygame, random
pygame.init()
SC_W, SC_H = 500, 500
SPRITE_EV = pygame.USEREVENT + 1
BG_EV = pygame.USEREVENT + 2
BG_COL = [pygame.Color('blue'), pygame.Color('lightblue'), pygame.Color('darkblue')]
SP_COL = [pygame.Color('yellow'), pygame.Color('magenta'), pygame.Color('orange'),pygame.Color
                                                                                   ('white')]
class Sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([20,30])
        self.image.fill(pygame.Color('white'))
        self.rect = self.image.get_rect(x = random.randint(0,480), y = random.randint(0, 370))
        self.vx, self.vy = random.choice([-1,1]), random.choice([-1,1])
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        hit = False
        if self.rect.left <= 0 or self.rect.right >= SC_W:
            self.vx += -1; hit = True
        if self.rect.top <= 0 or self.rect.bottom >= SC_H:
            self.vy += -1; hit = True
        if hit:
            pygame.event.post(pygame.event.Event(SPRITE_EV))
            pygame.event.post(pygame.event.Event(BG_EV))
screen = pygame.display.set_mode((SC_W, SC_H))
pygame.display.set_caption("Boundary Sprite")
clock = pygame.time.Clock()
sp = Sprite()
sprites = pygame.sprite.Group(sp)
bg = pygame.Color('blue')
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: running = False
        if e.type == SPRITE_EV: sp.image.fill(random.choice(SP_COL))
        if e.type == BG_EV: bg = random.choice(BG_COL)
    sprites.update()
    screen.fill(bg)
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()
    