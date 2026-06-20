import pygame
import pygame_gui

from ..utils import LabeledEntry

class ColorEditor(pygame_gui.elements.UIAutoResizingContainer):
    def __init__(self, pos, container, manager):
        size = (container.rect.width-10, 30)
        super().__init__(
            relative_rect = pygame.Rect((pos[0]+5, pos[1]), size),
            manager = manager,
            container = container,
            resize_left = False,
            resize_right = False,
            resize_top = False,
            resize_bottom = False,
        )
        
        self.color_picker = None
        self.color_image = None
        self.color = (255,255,255)

        self.label = pygame_gui.elements.UILabel(
            relative_rect = (0,0,-1,30),
            text = "Color:",
            manager = manager,
            container = self,
        )

        self.color_surface = pygame.Surface((30,30))
        self.draw_color_image()

        self.color_edit_btn = pygame_gui.elements.UIButton(
            relative_rect = (self.color_image.rect.x + self.color_image.rect.width + 10,0,-1,30),
            text = "Edit",
            manager = manager,
            container = self,
            command = self.show_color_picker,
        )

    def show_color_picker(self):
        self.color_picker = pygame_gui.windows.ui_colour_picker_dialog.UIColourPickerDialog(
            rect = (50,70,390,390),
        )

    def draw_color_image(self):
        pygame.draw.rect(self.color_surface, self.color, (0,0,30,30))
        if self.color_image:
            self.color_image.kill()
        self.color_image = pygame_gui.elements.UIImage(
            relative_rect = (self.label.rect.width + 10,0,30,30),
            image_surface = self.color_surface,
            container = self,
        )

    def process_event(self, event):
        if self.color_picker:
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.color_picker.ok_button:
                    self.color = self.color_picker.get_colour()
                    self.draw_color_image()
                    return True
        return False
        

class RealmEditor(pygame_gui.elements.UIAutoResizingContainer):
    """The realms editor is a container that can only resize in the
    bottom direction.

    """
    def __init__(self, pos, width, container, manager):
        super().__init__(
            relative_rect = pygame.Rect((pos[0]+5, pos[1]), (width-10,1)),
            manager = manager,
            container = container,
            resize_left = False,
            resize_right = False,
            resize_top = False,
        )

        self.title = pygame_gui.elements.UILabel(
            relative_rect = (0,0,-1,30),
            text = "REALM",
            manager = manager,
            container = self,
        )
        
        self.name_entry = LabeledEntry("Name:", (0,35), self, manager)
        self.color_editor = ColorEditor((0,70), self, manager)

        
    def draw_ui(self, screen):
        pygame.draw.rect(screen, (50,50,50), self.rect)

class ScenarioContainer(pygame_gui.elements.UIScrollingContainer):
    def __init__(self, pos, manager):
        screen_h = pygame.display.get_surface().get_rect().height
        super().__init__(
            relative_rect = pygame.Rect(pos, (400,screen_h)),
            manager = manager,
        )
        self.realms_editor = []
        self.add_realm_editor()

    def add_realm_editor(self):
        self.realms_editor.append(RealmEditor(
            (0,0), self.rect.width, self, self.ui_manager
        ))
        
    def draw_ui(self, screen):
        pygame.draw.rect(screen, (30,30,30), self.rect)
        for elem in self.realms_editor:
            elem.draw_ui(screen)
        

class ScenarioBuilder(pygame_gui.UIManager):
    def __init__(self, size):
        super().__init__(size)
        self.scenario_container = ScenarioContainer((0,0), self)

    def draw_ui(self, screen):
        self.scenario_container.draw_ui(screen)
        super().draw_ui(screen)
