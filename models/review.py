from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Review:
    review_id: Optional[int]
    user_id: int
    media_id: int
    rating: int
    comment: Optional[str] = None
    created_at: Optional[datetime] = None