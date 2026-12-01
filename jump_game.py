import pygame
import math
from pygame import *
import pyglet
import time
import random
import keyboard

win = pyglet.window.Window(width = 480, height = 480)
pygame.init()

def get_pygame_events():
    pygame_events = pygame.event.get()
    return pygame_events

def get_keys_pressed(self):
    keys_pressed = get_pygame_events()
    keys_pressed_list = []
    for event in keys_pressed:
        if event.type == pygame.KEYDOWN:
            if event.key == K_w:
                keys_pressed_list.append("w")
