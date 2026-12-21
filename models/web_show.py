from dataclasses import dataclass
from .media import Media

@dataclass
class WebShow(Media):
    def get_details(self):
        return f"WEB SHOW\n{super().get_details()}"