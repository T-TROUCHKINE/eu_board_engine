import json
import pygame
import pygame_gui

from .utils import LabeledEntry, LabeledText, LabeledDropDown

from ..backend.provinces import PROVINCES, Province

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

        self.size = LabeledDropDown("Size", ["Small", "Large"], (0,y), self, manager)
        y += self.size.rect.height

        self.distant = LabeledDropDown("Distant", ["False", "True"], (0,y), self, manager)
        y += self.distant.rect.height

        self.explore = LabeledDropDown("Explore", ["False", "True"], (0,y), self, manager)

    def process_events(self, event):
        self.size.process_events(event)
        self.distant.process_events(event)
        self.explore.process_events(event)

class BoardElementAdder(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, manager, pos, board):
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,50)),
            manager = manager,
        )
        self.board = board
        
        self.board_elements = ["Province", "Trade node", "Religion", "Trade boat"]
        self.elements_menu = LabeledDropDown("Type", self.board_elements, (0,0), self, manager)
        
        self.add_btn = pygame_gui.elements.UIButton(
            relative_rect = pygame.Rect((self.elements_menu.get_size()[0],0), (50,40)),
            text = "Add",
            manager=manager,
            container=self,
        )

        y = self.elements_menu.rect.height
        self.pos = pygame.mouse.get_pos()
        self.pos_txt = LabeledText("Location", str(self.pos), (0,y), self, manager)
        y += self.pos_txt.rect.height

        self.province_form = ProvinceForm((0, y), self, manager)

    def draw(self, screen):
        pygame.draw.rect(screen, (30,30,30), self.rect)

    def get_board_relative_pos(self, pos):
        r_x = pos[0] - self.board.pos[0]
        r_y = pos[1] - self.board.pos[1]
        return (
            r_x / self.board.get_width() / self.board.scale,
            r_y / self.board.get_height() / self.board.scale,
        )
        
    def add_province(self):
        province = Province(
            self.province_form.name.get_text(),
            self.get_board_relative_pos(self.pos),
            self.province_form.owner.get_text(),
            self.province_form.size.get_value(),
            # Little trick for converting the string "True" into a
            # bool True
            self.province_form.distant.get_value() == "True",
            self.province_form.explore.get_value() == "True"
        )
        self.board.provinces.add_province(province)
        print(province.to_dict())
        
    def add_board_element(self):
        print(self.elements_menu.get_value())
        if self.elements_menu.get_value() == "Province":
            self.add_province()
        
    def process_events(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.add_btn:
                self.add_board_element()
        self.elements_menu.process_events(event)
        self.province_form.process_events(event)

class BoardElementManager(pygame_gui.UIManager):
    def __init__(self, size, board, save_file="data.json"):
        super().__init__(size)
        self.board_elem_adder = None
        self.board = board
        self.save_file = save_file
     
        self.save_btn = pygame_gui.elements.UIButton(
            relative_rect = pygame.Rect(((size[0] - 50) / 2,0), (50,40)),
            text = "Save",
            manager=self,
        )
        
    def remove_board_elem_adder(self):
        if self.board_elem_adder != None:
            self.board_elem_adder.kill()
        
    def draw_board_elem_adder(self, pos):
        self.remove_board_elem_adder()
        self.board_elem_adder = BoardElementAdder(self, pos, self.board)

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

    def save_provinces(self):
        with open(self.save_file, "w") as f:
            json.dump(self.board.provinces.to_dict(), f)
        print(f"Data saved in {self.save_file}")
            
    def process_events(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.save_btn:
                self.save_provinces()
        if event.type == pygame.MOUSEBUTTONUP and event.button == MOUSE_LEFT_BTN and pygame.key.get_pressed()[pygame.K_LALT]:
            self.display_board_elem_adder()
        if self.board_elem_adder:
            self.board_elem_adder.process_events(event)
        super().process_events(event)

    def draw_ui(self, screen):
        if self.board_elem_adder:
            self.board_elem_adder.draw(screen)
        super().draw_ui(screen)       
