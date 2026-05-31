import pygame
import pygame_gui

LABEL_ENTRY_H = 30

class LabeledEntry(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, label, pos, container, manager):        
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,30)),
            manager = manager,
            container = container,
        )
        
        # -1 means the width is automatically adjust to fit text
        self.label = pygame_gui.elements.UILabel(
            relative_rect = (0,0,-1,LABEL_ENTRY_H),
            text = label,
            manager = manager,
            container = self,
        )

        entry_size = (200, self.label.relative_rect.height)
        entry_pos = (self.label.rect.width, 0)
        self.entry = pygame_gui.elements.UITextEntryLine(
            relative_rect = pygame.Rect(entry_pos, entry_size),
            manager = manager,
            container = self,
        )

    def get_text(self):
        return self.entry.get_text()
        
class LabeledText(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, label, text, pos, container, manager):        
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,30)),
            manager = manager,
            container = container,
        )
        
        self.label = pygame_gui.elements.UILabel(
            relative_rect = (0,0,-1,-1),
            text = f"{label}: ",
            manager = manager,
            container = self,
        )

        self.text = pygame_gui.elements.UILabel(
            relative_rect = (self.label.rect.width,0,-1,-1),
            text = text,
            manager = manager,
            container = self,
        )

class LabeledDropDown(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, label, options, pos, container, manager):        
        super().__init__(
            relative_rect = pygame.Rect(pos, (50,30)),
            manager = manager,
            container = container,
        )
        
        self.label = pygame_gui.elements.UILabel(
            relative_rect = (0,5,-1,-1),
            text = f"{label}: ",
            manager = manager,
            container = self,
        )
        
        dropdown_size = (200, 30)
        dropdown_pos = (self.label.rect.width, 0)
        self.dropdown = pygame_gui.elements.UIDropDownMenu(
            options_list=options,
            starting_option=options[0],
            relative_rect = pygame.Rect(dropdown_pos, dropdown_size),
            manager=manager,
            expansion_height_limit=100,
            container=self,
        )
        self.value = options[0]

    def get_size(self):
        return (
            self.label.rect.width + self.dropdown.rect.width,
            self.label.rect.height + self.dropdown.rect.height,
        )

    def process_events(self, event):
        if event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED and event.ui_element == self:
            self.value = event.text

    def get_value(self):
        return self.value
