from PIL import Image
import pygame

def load_image(filename):
    pilImage = Image.open(filename)
    return pygame.image.fromstring(pilImage.tobytes(), pilImage.size, pilImage.mode).convert()
