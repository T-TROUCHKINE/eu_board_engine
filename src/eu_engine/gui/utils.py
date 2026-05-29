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

        entry_pos = (self.label.relative_rect.width, 0)
        self.text = pygame_gui.elements.UILabel(
            relative_rect = (self.label.rect.width,0,-1,-1),
            text = text,
            manager = manager,
            container = self,
        )
