import json
from pathlib import Path

DATA_DIR = Path(__file__).parent

def get_data_path(filename):
    return DATA_DIR / filename

class BoardData():
    def __init__(self):
        with open(get_data_path("board.json")) as f:
            self.data = json.loads(f.read())

    def get_provinces(self):
        return self.data["provinces"]

BOARD_DATA = BoardData()
