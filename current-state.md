# Current State Summary

This document summarizes all changes made during the current session.

## Overall Direction Locked In
- Migrated toward a modern SQLAlchemy 2-style model package in `server/app/models/`.
- Kept a single `User` actor model with role flag `is_lead`.
- Designed relationships so:
  - A lead can lead only one team.
  - Users can be members of many teams.
  - Schedule rows belong to one user and one team.
  - A user can only be scheduled once per Sunday/date.

## Files Added
- `suggestion-box.md`
  - Rewritten to contain Team-focused diff guidance and relationship recommendations.
- `server/app/models/team_membership.py`
  - Added `user_team_memberships` many-to-many join table between `users` and `teams`.
- `current-state.md`
  - This state summary file.

## Files Updated
- `server/app/models/user.py`
  - Relationship model updated to:
    - `teams` many-to-many membership via `user_team_memberships`.
    - `leading` one-to-one-ish lead relationship to `Team` (`uselist=False`, `Team.leader_id` FK target).
    - `schedules` one-to-many relationship.
  - Added password helpers:
    - `generate_password_hash(self, pw)` stores bcrypt hash as UTF-8 string.
    - `validate_password_hash(self, pw) -> bool` validates plaintext against stored hash.
  - Removed unused imports.

- `server/app/models/team.py`
  - `leader_id` FK to `users.id` with `unique=True` and `nullable=False`.
  - Added/updated relationships:
    - `members` many-to-many users.
    - `leader` relationship back to user.
    - `schedules` one-to-many relationship.
  - Removed unused imports.

- `server/app/models/schedule.py`
  - Added `UniqueConstraint("user_id", "date", name="uq_schedule_user_date")`.
  - Ensured both foreign keys are present:
    - `user_id -> users.id`
    - `team_id -> teams.id`
  - Set `date` default to `DTDate.today`.
  - Added Sunday-only model validation:
    - `@validates("date")` rejects non-Sunday dates.
  - Relationship names aligned to plural parent attrs:
    - `back_populates="schedules"` for both `user` and `team`.
  - Removed extra/unused datetime imports.

- `server/app/models/__init__.py`
  - Updated exports to include:
    - `Base`, `User`, `Schedule`, `Team`, `user_team_memberships`.

- `server/app/services/sunday.py`
  - Implemented `list_sundays_in_month(month: int, year: int) -> list[date]`.
  - Added input validation:
    - Month must be `1..12`
    - Year must be `> 0`
  - Returns all Sundays in the provided month/year as `date` objects.

## Rule Clarifications Agreed
- `User -> Schedule` is one-to-many (not one-to-one).
- Scheduling uniqueness rule is:
  - One user cannot be scheduled for two teams on the same Sunday/date.
  - Enforced by unique constraint on `(user_id, date)`.
- Role policy:
  - `is_lead=True` users may still volunteer in other teams.
  - `is_lead=False` users must not be assigned as team lead.
  - Expected enforcement location: API/service layer (not DB trigger).

## Not Yet Changed (By Choice)
- API endpoints are still legacy-oriented and not yet migrated to new model package usage.
- `suggestion-box.md` is guidance text only and intentionally not executable code.
