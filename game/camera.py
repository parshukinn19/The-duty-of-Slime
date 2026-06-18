class Camera:

   def __init__(self):
       self.offset_x = 0

   def update(self,player,level_width,screen_width):

       self.offset_x = (
           player.rect.centerx - screen_width // 2)

       self.offset_x = max(0,self.offset_x)

       self.offset_x = min(self.offset_x,max(0,level_width - screen_width))