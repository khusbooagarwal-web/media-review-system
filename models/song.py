from dataclasses import dataclass
from .media import Media


@dataclass
class Song(Media):

    def get_details(self):
        return f"SONG\n{super().get_details()}"