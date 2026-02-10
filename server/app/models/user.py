from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean
from .base import Base
from flask_login import UserMixin
from app.extensions import bcrypt

class User(Base, UserMixin):
    __tablename__ = "users"
    
    first_name: Mapped[str] = mapped_column(String(150), nullable=False)
    last_name: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    is_lead: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    
    #relationships
    teams= relationship(
        "Team", 
        secondary="user_team_memberships", 
        back_populates="members",
        lazy="selectin"
    )
    
    leading = relationship(
        "Team", 
        back_populates="leader", 
        uselist=False, 
        foreign_keys="Team.leader_id", 
        lazy="selectin"
    )
    
    schedules = relationship(
        "Schedule", 
        back_populates="user", 
        lazy="selectin", 
        cascade="all, delete-orphan"
    )
    
    
    def generate_password_hash(self, pw):
        self.password_hash = bcrypt.generate_password_hash(pw).decode("utf-8")
            
        
    
    def validate_password_hash(self, pw) -> bool:
        return bcrypt.check_password_hash(self.password_hash, pw)
            
