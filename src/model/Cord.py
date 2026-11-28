from dataclasses import dataclass


@dataclass
class Coordinates:
    def __init__(self, lat, lon, ht=0):
        self.lat = lat
        self.lon = lon
        self.ht = ht