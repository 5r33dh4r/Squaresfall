from Config import*

class Square:

    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.screen= screen
        self.color = color
        self.width = width
        self.height= height
        self.rect.x = x
        self.rect.y = y
        self.speed = 3
        


    def sdraw(self): #Draw player Sprite

            
        pygame.draw.rect(screen, self.color, self.rect)


    def sfall(self):

        self.rect.y += 2

    def clickspawn(self):
        for event in pygame.event.get():


            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse_pos = event.pos()
                print(mouse_pos)
         

         
