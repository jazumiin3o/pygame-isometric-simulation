import pygame_menu

FONT_PATH = '../graphics/fonts/AsepriteFont.ttf'

death_theme = pygame_menu.Theme(
    background_color=(0, 0, 0),           # white background
    title_background_color=(255, 0, 0),     # pink title bar
    title_font_color=(255, 255, 255),           # white text on title bar
    widget_font_color=(255, 255, 255),             # dark grey widget text
    selection_color=(255, 0, 0),            # pink selection highlight
    title_bar_style=pygame_menu.widgets.MENUBAR_STYLE_SIMPLE,
    title_font=FONT_PATH,  # title font
    widget_font=FONT_PATH,
    title_font_size=60,
    widget_font_size=60,
)

main_theme = pygame_menu.Theme(
    background_color=(255, 255, 255),           # white background
    title_background_color=(255, 105, 180),     # pink title bar
    title_font_color=(255, 255, 255),           # white text on title bar
    widget_font_color=(64, 64, 64),             # dark grey widget text
    selection_color=(255, 105, 180),            # pink selection highlight
    title_bar_style=pygame_menu.widgets.MENUBAR_STYLE_SIMPLE,
    title_font=FONT_PATH,  # title font
    widget_font=FONT_PATH,
    title_font_size=60,
    widget_font_size=60,
)

def set_difficulty(difficulty):
    import settings
    match difficulty:
        case 3:  # hard
            settings.NPC_MOVESPEED = 4
            settings.NPC_ANGRY_MOVESPEED = 4.5
            settings.NPC_SIGHT = 100
            settings.NPC_ANGRY_SIGHT = 144
        case 2:  # medium
            settings.NPC_MOVESPEED = 3.5
            settings.NPC_ANGRY_MOVESPEED = 4
            settings.NPC_SIGHT = 36
            settings.NPC_ANGRY_SIGHT = 81
        case 1:  # easy
            settings.NPC_MOVESPEED = 2.5
            settings.NPC_ANGRY_MOVESPEED = 3
            settings.NPC_SIGHT = 25
            settings.NPC_ANGRY_SIGHT = 64

def set_render_distance(dist):
    import settings
    settings.RENDER_DISTANCE = dist

def set_map(level, selected):
    level.map_name = selected

def toggle_debug(selected):
    import settings
    settings.DEBUG = selected

def create_main_menu(surface, level, clock):
    menu = pygame_menu.Menu('Man Bun Simulator', 800, 600, theme=main_theme)
    menu.add.button('Play', lambda: (level.setup(), level.run(clock)))
    menu.add.button('Settings', create_settings_menu(level))
    menu.add.button('Quit', pygame_menu.events.EXIT)
    return menu

def create_pause_menu(level, clock):
    menu = pygame_menu.Menu('Paused', 400, 300, theme=main_theme)
    menu.add.button('Resume', lambda: level.run(clock))
    menu.add.button('Main Menu', menu.disable)
    return menu

def create_settings_menu(level):
    import settings
    menu = pygame_menu.Menu('Settings', 800, 600, theme=main_theme)
    menu.add.selector('Difficulty', [('Easy', 1), ('Medium', 2), ('Hard', 3)],
                      onchange=lambda val, difficulty: set_difficulty(difficulty))
    menu.add.selector('Map', [('Maze', 'map.txt'), ('River', '../levels/river_map.txt'), ('Forest', '../levels/forest_map.txt')],
                      onchange=lambda value, selected: set_map(level, selected))
    menu.add.selector('DEBUG', [('Off', False), ('On', True)],
                      onchange=lambda value, selected: toggle_debug(selected))
    menu.add.range_slider('Render Distance', settings.RENDER_DISTANCE, [i for i in range (4,21)], 1, range_text_value_enabled=False,
                          onchange=lambda val: set_render_distance(val))
    menu.add.button('Back', pygame_menu.events.BACK)
    return menu

def create_death_screen(level, clock):
    menu = pygame_menu.Menu('You died!', 400, 300, theme=death_theme)
    menu.add.label('oh no!!')
    menu.add.button('Retry', lambda: (level.setup(), level.run(clock), menu.disable()))
    menu.add.button('Main Menu', menu.disable)
    return menu

def create_win_screen(level, clock):
    menu = pygame_menu.Menu('You won!!', 400, 300, theme=main_theme)
    menu.add.label(f'Points: {level.player.points}')
    menu.add.button('Retry', lambda: (level.setup(), level.run(clock), menu.disable()))
    menu.add.button('Main Menu', menu.disable)
    return menu