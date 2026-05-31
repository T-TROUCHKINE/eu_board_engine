from .data import BOARD_DATA

class Province():
    def __init__(self, name, loc, owner, size, on_distant_continent, explore_to_claim):
        self.name = name
        self.loc = loc
        self.owner = owner
        self.size = size
        self.on_distant_continent = on_distant_continent
        self.explore_to_claim = explore_to_claim
        
        self.unrest = False
        self.occupied = None

    def to_dict(self):
        return {
            "name": self.name,
            "loc": self.loc,
            "owner": self.owner,
            "size": self.size,
            "on_distant_continent": self.on_distant_continent,
            "explore_to_claim": self.explore_to_claim
        }

class Provinces():
    def __init__(self):
        self.cnt = 0
        self.provinces = []
        for province in BOARD_DATA.get_provinces():
            self.provinces.append(
                Province(
                    province["name"],
                    tuple(province["loc"]),
                    province["owner"],
                    province["size"],
                    province["on_distant_continent"],
                    province["explore_to_claim"],
                )
            )

    def __iter__(self):
        self.cnt = 0
        return self

    def __next__(self):
        if self.cnt < len(self.provinces):
            val = self.provinces[self.cnt]
            self.cnt += 1
            return val
        raise StopIteration

    def to_dict(self):
        d = {"provinces": []}
        for province in self.provinces:
            d["provinces"].append(province.to_dict())
        return d

    def add_province(self, province):
        self.provinces.append(province)

PROVINCES = Provinces()
