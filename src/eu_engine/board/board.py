import pygame

from pathlib import Path

from ..utils import load_image

from ..backend.provinces import PROVINCES

MOUSEWHEEL_CLICK = 1
SCALE_FACTOR = 0.05

class Board(pygame.Surface):
    def __init__(self, size, bg_img):
        super().__init__(size)

        self.bg = load_image(Path(bg_img))
        self.bg = pygame.transform.smoothscale(self.bg, size)
        self.blit(self.bg, (0,0))
        
        self.pos = (0,0)
        self.scale = 1
        self.provinces = PROVINCES
        
    def event_handler(self, event):
        if event.type == pygame.MOUSEMOTION and event.buttons[MOUSEWHEEL_CLICK]:
            self.pos = (
                self.pos[0] + event.rel[0],
                self.pos[1] + event.rel[1],
            )
        elif event.type == pygame.MOUSEWHEEL and pygame.key.get_pressed()[pygame.K_LCTRL]:
            self.scale += event.y * SCALE_FACTOR
            if self.scale < 0.9:
                self.scale = 0.9
            elif self.scale > 2:
                self.scale = 2
            else:
                self.pos = (
                    self.pos[0] - event.y * self.get_size()[0] * SCALE_FACTOR / 2,
                    self.pos[1] - event.y * self.get_size()[1] * SCALE_FACTOR / 2,
                )
        
    def render(self, screen):
        for province in self.provinces:
            self.draw_province(province)
        scaled_board = pygame.transform.smoothscale_by(self, self.scale)
        screen.blit(scaled_board, self.pos)

    def draw_province(self, province):
        pos = (
            self.get_size()[0] * province.loc[0],
            self.get_size()[1] * province.loc[1],
        )
        color = (0,0,255)
        radius = 17
        width = 0 # Fill the circle
        pygame.draw.aacircle(self, color, pos, radius, width)
