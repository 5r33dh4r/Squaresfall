from Config import *
from Square import *

square_instances = []

while running:
    clock.tick(fps)
    screen.fill((0, 0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEMOTION:
            mouse_x, mouse_y = event.pos
            
            spawned_square = Square(mouse_x, mouse_y, 40, 60, red)
            square_instances.append(spawned_square)
        
    
    for square in square_instances:
        square.sfall()   
        square.sdraw()
      
    pygame.display.flip()

pygame.quit()