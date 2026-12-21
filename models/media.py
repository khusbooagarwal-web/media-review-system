from dataclasses import dataclass
from typing import Optional

@dataclass
class Media:
    media_id:Optional[int]
    title:str
    media_type:str
    genre:Optional[str]=None
    release_year:Optional[int]=None

    def get_details(self):
        return{
            f"Title: {self.title}\n"
            f"Type: {self.media_type}\n"
            f"Genre: {self.genre}\n"
            f"Release Year: {self.release_year}"
        }
