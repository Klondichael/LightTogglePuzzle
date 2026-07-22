import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 600))

clock = pygame.time.Clock()
running = True

grid_size = 10
scale = 600/grid_size

squares = pygame.sprite.Group()

class Square(pygame.sprite.Sprite):

    def __init__(self, state, border=5):
        super().__init__()
        self.state = state
        self.border = border
        self.image = pygame.Surface([scale-self.border*2, scale-self.border*2])
        self.color = "lightblue"
        if self.state:
            self.color = "yellow"
        self.image.fill(self.color)

        self.rect = self.image.get_rect()

    def mouse_down(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            square_list = squares.sprites()
            s_index = square_list.index(self)
            affected_indices = [s_index-grid_size, s_index-1, s_index, s_index+1, s_index+grid_size]
            for index in affected_indices:
                if (index >= 0 and index < grid_size*grid_size) and (index%grid_size == s_index%grid_size or index//grid_size == s_index//grid_size):
                    square = square_list[index]
                    square.state = not square.state
                    square.color = "lightblue"
                    if square.state:
                        square.color = "yellow"
                    square.image.fill(square.color)



for i in range(grid_size*grid_size):
    state = False
    if random.random() < 0.33:
        state = True
    square = Square(state, 4)
    square.rect.x = (i%grid_size)*scale+square.border
    square.rect.y = (i//grid_size)*scale+square.border
    squares.add(square)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            for square in squares:
                square.mouse_down()

    screen.fill("skyblue")

    squares.draw(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()