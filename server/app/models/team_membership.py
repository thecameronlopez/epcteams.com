from sqlalchemy import Table, Column, ForeignKey, Integer
from .base import Base

user_team_memberships = Table(
    "user_team_memberships",
    Base.metadata,
    Column(
        "user_id", 
        Integer, 
        ForeignKey("users.id"), 
        primary_key=True
    ),
    Column(
        "team_id", 
        Integer, 
        ForeignKey("teams.id"), 
        primary_key=True
    )
)