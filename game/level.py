import json
import pygame

from player import Player

def load_level(path):

    with open(path,"r",encoding="utf-8") as file:

        data = json.load(file)

    player = Player(data["player"][0],data["player"][1])

    platforms = []

    spikes = []

    for p in data["platforms"]:

        platforms.append(

            pygame.Rect(p[0],p[1],p[2],p[3]))

    for s in data["spikes"]:

        spikes.append(

            pygame.Rect(s[0],s[1],s[2],s[3]))

    exit_rect = pygame.Rect(data["exit"][0],data["exit"][1],50,50)

    wife = data.get("wife")

    daughter = data.get("daughter")

    level_width = 0

    for platform in platforms:

        level_width = max(level_width,platform.right)

    if exit_rect:

        level_width = max(level_width,exit_rect.right)

    level_width += 500

    return (player,platforms,spikes,exit_rect,wife,daughter,level_width)