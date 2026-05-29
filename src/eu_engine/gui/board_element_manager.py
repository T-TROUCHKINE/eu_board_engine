import pygame
import pygame_gui

from .utils import LabeledEntry

MOUSE_LEFT_BTN = 1
MENU_LEFT_WIDTH = 200

class BoardElementAddButton(pygame_gui.elements.UIAutoResizingContainer):    
    def __init__(self, manager, pos):
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,50)),
            manager = manager,
        )
        self.txt_entry = pygame_gui.elements.UITextEntryLine(
            relative_rect = pygame.Rect((0,40), (150,40)),
            manager=manager,
            container = self,
        )
        self.add_btn = pygame_gui.elements.UIButton(
            relative_rect = pygame.Rect((150,40), (50,40)),
            text = "Add",
            manager=manager,
            container=self,
        )

        self.board_elements = ["Little province", "Big province", "Explore province", "Trade node", "Religion", "Trade boat"]
        self.drop_down_menu = pygame_gui.elements.UIDropDownMenu(
            options_list=self.board_elements,
            starting_option=self.board_elements[0],
            relative_rect = pygame.Rect((0,0), (200,40)),
            manager=manager,
            expansion_height_limit=100,
            container=self,
        )

    def get_text(self):
        return self.txt_entry.get_text()

class BoardElementManager(pygame_gui.UIManager):
    def __init__(self, size):
        super().__init__(size)
        self.add_btn = None
        
    def remove_btn(self):
        if self.add_btn != None:
            self.add_btn.kill()
        
    def draw_btn(self, pos):
        self.remove_btn()
        self.add_btn = BoardElementAddButton(self, pos)

    def is_mouse_on_add_btn(self):
        if self.add_btn == None:
            return False
        return self.add_btn.rect.collidepoint(pygame.mouse.get_pos())

    def display_add_btn(self):
        """Display the add bouton at the mouse position only if we are
        not clicking on an existing button.

        """
        if not self.is_mouse_on_add_btn():
            m_pos = pygame.mouse.get_pos()
            pos = (
                m_pos[0],
                # Minus height of AddButton si it appears above the
                # mouse pointer
                m_pos[1] - 80,
            )
            self.draw_btn(pos)
        
    def process_events(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.add_btn.add_btn:
                print(self.add_btn.get_text())
        elif event.type == pygame.MOUSEBUTTONUP and event.button == MOUSE_LEFT_BTN:
            self.display_add_btn()
        super().process_events(event)

    
        
