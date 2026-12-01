from datetime import datetime
from enum import Enum
from sqlalchemy import (
    Boolean,
    DateTime,
    Enum as SAEnum,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class RoleEnum(str, Enum):
    GESTIONNAIRE = "gestionnaire"
    IT_AGENT = "it_agent"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"


class AssignmentEventType(str, Enum):
    ASSIGNED = "assigned"
    TRANSFERRED = "transferred"
    MULTI_SITE_ADDED = "multi_site_added"
    UNASSIGNED = "unassigned"


class Person(Base):
    __tablename__ = "m1_persons"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    cin: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True)
    employee_id: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)
    phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
    email: Mapped[str | None] = mapped_column(String(150), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    assignments: Mapped[list["PersonChantierAssignment"]] = relationship(
        back_populates="person", cascade="all, delete-orphan"
    )


class Chantier(Base):
    __tablename__ = "m1_chantiers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    location: Mapped[str | None] = mapped_column(String(200), nullable=True)
    gestionnaire_person_id: Mapped[int | None] = mapped_column(
        ForeignKey("m1_persons.id", ondelete="SET NULL"), nullable=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    assignments: Mapped[list["PersonChantierAssignment"]] = relationship(
        back_populates="chantier", cascade="all, delete-orphan"
    )


class PersonChantierAssignment(Base):
    __tablename__ = "m1_person_chantier_assignments"
    __table_args__ = (
        UniqueConstraint("person_id", "chantier_id", "is_active", name="uq_person_chantier_active"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    person_id: Mapped[int] = mapped_column(
        ForeignKey("m1_persons.id", ondelete="CASCADE"), nullable=False, index=True
    )
    chantier_id: Mapped[int] = mapped_column(
        ForeignKey("m1_chantiers.id", ondelete="CASCADE"), nullable=False, index=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    assigned_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    person: Mapped["Person"] = relationship(back_populates="assignments")
    chantier: Mapped["Chantier"] = relationship(back_populates="assignments")


class AccessNotification(Base):
    __tablename__ = "m1_access_notifications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    person_id: Mapped[int] = mapped_column(
        ForeignKey("m1_persons.id", ondelete="CASCADE"), nullable=False, index=True
    )
    chantier_id: Mapped[int] = mapped_column(
        ForeignKey("m1_chantiers.id", ondelete="CASCADE"), nullable=False, index=True
    )
    event_type: Mapped[AssignmentEventType] = mapped_column(
        SAEnum(AssignmentEventType), nullable=False
    )
    message: Mapped[str] = mapped_column(Text, nullable=False)
    is_multi_site: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_seen_on_access: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())