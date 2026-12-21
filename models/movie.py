from dataclasses import dataclass
from .media import Media

@dataclass
class Movie(Media):
    def get_details(self):
        return f"MOVIE\n{super().get_details()}"