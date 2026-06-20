import pygame
import pygame_gui
from pathlib import Path

from .assets import assets
from .board import Board
# from .gui.board_element_manager import BoardElementManager
from .gui.scenario_builder.scenario_builder import ScenarioBuilder

def get_dbg_info():
    s = str(pygame.mouse.get_pos())
    s += "\n" + str(board.get_size())
    return s

pygame.init()

display_info = pygame.display.Info()
screen = pygame.display.set_mode((display_info.current_w, display_info.current_h))
clock = pygame.time.Clock()
running = True

board = Board(screen.get_size(), assets.board_1444)

dbg_font = pygame.font.SysFont("Monospace", 20)

gui_manager = ScenarioBuilder(screen.get_size())

while running:
    # limits FPS to 60 and return the number of seconds since last
    # frame
    time_delta = clock.tick(60)/1000.0 
    
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False            
        board.event_handler(event)
        gui_manager.process_events(event)
        
    gui_manager.update(time_delta)
        
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # RENDER YOUR GAME
    board.render(screen)
    
    txt_surface = dbg_font.render(get_dbg_info(), False, (255,0,0))
    screen.blit(txt_surface, (0,0))
    gui_manager.draw_ui(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

pygame.quit()
