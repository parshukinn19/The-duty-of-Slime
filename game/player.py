import pygame

from settings import *

class Player:

    def __init__(self, x, y):

        self.rect = pygame.Rect(x,y,48,48)

        self.vel_y = 0

        self.on_ground = False

    def jump(self):

        if self.on_ground:

            self.vel_y = JUMP_POWER

    def update(self, platforms):

        keys = pygame.key.get_pressed()

        dx = 0

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:

            dx -= PLAYER_SPEED

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:

            dx += PLAYER_SPEED

        self.rect.x += dx

        for platform in platforms:

            if self.rect.colliderect(platform):

                if dx > 0:

                    self.rect.right = platform.left

                elif dx < 0:

                    self.rect.left = platform.right

        self.vel_y += GRAVITY

        self.rect.y += self.vel_y

        self.on_ground = False

        for platform in platforms:

            if self.rect.colliderect(platform):

                if self.vel_y > 0:

                    self.rect.bottom = platform.top

                    self.vel_y = 0

                    self.on_ground = True

                elif self.vel_y < 0:

                    self.rect.top = platform.bottom

                    self.vel_y = 0


