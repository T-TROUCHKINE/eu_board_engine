import pygame
import pygame_gui

from .utils import LabeledEntry, LabeledText

MOUSE_LEFT_BTN = 1
MENU_LEFT_WIDTH = 200

class ProvinceForm(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, pos, container, manager):
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,50)),
            manager = manager,
            container = container
        )
        y = 0
        
        self.name = LabeledEntry("Name", (0,y), self, manager)
        y += self.name.rect.height
        
        self.owner = LabeledEntry("Owner", (0,y), self, manager)
        y += self.owner.rect.height

        # We assume this is created when the mouse is clicked on the
        # province
        self.province_pos = pygame.mouse.get_pos()
        self.province_pos_txt = LabeledText("Location", str(self.province_pos), (0,y), self, manager)
        y += self.province_pos_txt.rect.height

        self.sizes = ["Small", "Large"]
        self.size = pygame_gui.elements.UIDropDownMenu(
            options_list=self.sizes,
            starting_option=self.sizes[0],
            relative_rect = pygame.Rect((0,y), (200,30)),
            manager=manager,
            expansion_height_limit=100,
            container=self,
        )

class BoardElementAdder(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, manager, pos):
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,50)),
            manager = manager,
        )
        
        # self.add_btn = pygame_gui.elements.UIButton(
        #     relative_rect = pygame.Rect((150,40), (50,40)),
        #     text = "Add",
        #     manager=manager,
        #     container=self,
        # )

        self.board_elements = ["Province", "Trade node", "Religion", "Trade boat"]
        self.drop_down_menu = pygame_gui.elements.UIDropDownMenu(
            options_list=self.board_elements,
            starting_option=self.board_elements[0],
            relative_rect = pygame.Rect((0,0), (200,40)),
            manager=manager,
            expansion_height_limit=100,
            container=self,
        )

        self.province_form = ProvinceForm(
            (0, self.drop_down_menu.rect.height),
            self,
            manager
        )

    def get_text(self):
        return self.txt_entry.get_text()

    def draw(self, screen):
        pygame.draw.rect(screen, (30,30,30), self.rect)

class BoardElementManager(pygame_gui.UIManager):
    def __init__(self, size):
        super().__init__(size)
        self.board_elem_adder = None
        
    def remove_board_elem_adder(self):
        if self.board_elem_adder != None:
            self.board_elem_adder.kill()
        
    def draw_board_elem_adder(self, pos):
        self.remove_board_elem_adder()
        self.board_elem_adder = BoardElementAdder(self, pos)

    def is_mouse_on_board_elem_adder(self):
        if self.board_elem_adder == None:
            return False
        return self.board_elem_adder.rect.collidepoint(pygame.mouse.get_pos())

    def display_board_elem_adder(self):
        """Display the adder only we are not already clicking on an
        existing adder.

        """
        if not self.is_mouse_on_board_elem_adder():
            pos = pygame.mouse.get_pos()
            self.draw_board_elem_adder((pos[0] + 20, pos[1] - 20))
        
    def process_events(self, event):
        # if event.type == pygame_gui.UI_BUTTON_PRESSED:
        #     if event.ui_element == self.board_elem_adder.add_btn:
        #         print(self.board_elem_adder.get_text())
        if event.type == pygame.MOUSEBUTTONUP and event.button == MOUSE_LEFT_BTN:
            self.display_board_elem_adder()
        super().process_events(event)

    def draw_ui(self, screen):
        if self.board_elem_adder:
            self.board_elem_adder.draw(screen)
        super().draw_ui(screen)
    
        
