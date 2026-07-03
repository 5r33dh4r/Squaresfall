from Config import *
from Square import *

square_instances = []
falling_enabled = True

while running:
    clock.tick(fps)
    screen.fill((0, 0, 0))
    
    
    mouse_buttons = pygame.mouse.get_pressed()
    
    if mouse_buttons[0]: 
        mouse_x, mouse_y = pygame.mouse.get_pos() 
        spawned_square = Square(mouse_x, mouse_y, 20, 20, red)
        square_instances.append(spawned_square)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                falling_enabled = not falling_enabled
        
    for square in square_instances:
        if falling_enabled:
            square.sfall()   
        square.sdraw()
      
    pygame.display.flip()

pygame.quit()