from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    user_id: Optional[int]
    username: str
    email: str
    password_hash:Optional[str]=None
    created_at:Optional[datetime]=None
