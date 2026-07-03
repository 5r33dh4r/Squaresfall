import pygame

pygame.init()
screenWidth=800
screenHeight=600
caption='squarefall'
screen=pygame.display.set_mode((screenWidth,screenHeight))
display_screen=pygame.display.set_caption(caption)
running = True

clock = pygame.time.Clock()
game_start_time = pygame.time.get_ticks()
fps=60



red=(252, 3, 3)