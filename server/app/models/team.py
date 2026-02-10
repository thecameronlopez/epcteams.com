from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey
from .base import Base

class Team(Base):
    __tablename__ = "teams"
    
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    leader_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    
    #relationships
    members = relationship(
        "User", 
        secondary="user_team_memberships", 
        back_populates="teams", 
        lazy="selectin"
    )
    leader = relationship(
        "User", 
        back_populates="leading", 
        foreign_keys=[leader_id], 
        lazy="selectin"
    )
    
    schedules = relationship(
        "Schedule",
        back_populates="team",
        lazy="selectin",
        cascade="all, delete-orphan"
    )
