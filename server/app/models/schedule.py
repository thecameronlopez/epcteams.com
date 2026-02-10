from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from sqlalchemy import Integer, String, Date, ForeignKey, UniqueConstraint
from .base import Base
from datetime import date as DTDate

class Schedule(Base):
    __tablename__ = "schedules"
    
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "date",
            name="uq_schedule_user_date"
        ),
    )
    
    user_id: Mapped[int] = mapped_column(Integer,ForeignKey("users.id"), nullable=False)
    team_id: Mapped[int] = mapped_column(Integer, ForeignKey("teams.id"), nullable=False)
    date: Mapped[DTDate] = mapped_column(Date, nullable=False, default=DTDate.today)
    note: Mapped[str] = mapped_column(String(50), nullable=True)

    @validates("date")
    def validate_sunday(self, key, value):
        if value.weekday() != 6:  # Monday=0 ... Sunday=6
            raise ValueError("Schedule date must be a Sunday.")
        return value
    
    user = relationship(
        "User", 
        back_populates="schedules", 
        lazy="selectin"
    )
    team = relationship(
        "Team", 
        back_populates="schedules", 
        lazy="selectin"
    )
