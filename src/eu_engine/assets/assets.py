from pathlib import Path

ASSETS_DIR = Path(__file__).parent

def get_asset_path(filename):
    return ASSETS_DIR / filename

class Assets():
    def __init__(self):
        self.board_1444 = get_asset_path("1444.jpg")

assets = Assets()
