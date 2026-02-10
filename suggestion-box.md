# Team Model Diff Suggestions

No files changed. Apply these manually.

## 1) Team shape + explicit membership vs leadership wiring

```diff
diff --git a/server/app/models/team.py b/server/app/models/team.py
@@
-from sqlalchemy.orm import Mapped, mapped_column, relationship
-from sqlalchemy import Integer, String, Boolean, Date, ForeignKey
+from typing import List
+from sqlalchemy.orm import Mapped, mapped_column, relationship
+from sqlalchemy import String, ForeignKey
 from .base import Base
 
 class Team(Base):
     __tablename__ = "teams"
     
     name: Mapped[str] = mapped_column(String(50), nullable=False)
-    leader_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
+    leader_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, unique=True)
     
     #relationships
-    members = relationship("User", back_populates="members", lazy="selectin")
-    leader = relationship("User", back_populates="leading", lazy="selectin")
+    members: Mapped[List["User"]] = relationship(
+        "User",
+        secondary="user_team_memberships",
+        back_populates="teams",
+        lazy="selectin",
+    )
+    leader: Mapped["User"] = relationship(
+        "User",
+        back_populates="led_team",
+        foreign_keys=[leader_id],
+        lazy="selectin",
+    )
+
+    schedules: Mapped[List["Schedule"]] = relationship(
+        "Schedule",
+        back_populates="team",
+        lazy="selectin",
+        cascade="all, delete-orphan",
+    )
```

## 2) Membership join table (needed for many-to-many team membership)

```diff
diff --git a/server/app/models/team_membership.py b/server/app/models/team_membership.py
new file mode 100644
@@
+from sqlalchemy import Table, Column, ForeignKey, Integer
+from .base import Base
+
+user_team_memberships = Table(
+    "user_team_memberships",
+    Base.metadata,
+    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
+    Column("team_id", Integer, ForeignKey("teams.id"), primary_key=True),
+)
```

## 3) Schedule side (team FK + uniqueness option)

```diff
diff --git a/server/app/models/schedule.py b/server/app/models/schedule.py
@@
-from sqlalchemy import Integer, String, Date, ForeignKey, Date
+from sqlalchemy import Integer, String, Date, ForeignKey, UniqueConstraint
@@
 class Schedule(Base):
     __tablename__ = "schedules"
+    __table_args__ = (
+        UniqueConstraint("user_id", "date", name="uq_schedule_user_date"),
+    )
@@
-    team_id: Mapped[int] = mapped_column(Integer, nullable=False)
+    team_id: Mapped[int] = mapped_column(Integer, ForeignKey("teams.id"), nullable=False)
@@
-    team = relationship("Team", back_populates="schedule", lazy="selectin", cascade="all, delete-orphan")
+    team = relationship("Team", back_populates="schedules", lazy="selectin")
```

If your rule is "one user can appear in multiple teams on same day", swap the uniqueness to:

```python
UniqueConstraint("user_id", "team_id", "date", name="uq_schedule_user_team_date")
```

## 4) Companion user wiring that team expects

```diff
diff --git a/server/app/models/user.py b/server/app/models/user.py
@@
-    team = relationship("Team", back_populates="team", lazy="selectin")
+    teams = relationship("Team", secondary="user_team_memberships", back_populates="members", lazy="selectin")
+    led_team = relationship("Team", back_populates="leader", uselist=False, foreign_keys="Team.leader_id", lazy="selectin")
+    schedules = relationship("Schedule", back_populates="user", lazy="selectin", cascade="all, delete-orphan")
```
