from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from .models import AssignmentEventType, RoleEnum


class PersonCreate(BaseModel):
    cin: str = Field(..., min_length=4, max_length=32)
    employee_id: str = Field(..., min_length=1, max_length=64)
    full_name: str = Field(..., min_length=2, max_length=150)
    phone: str | None = Field(default=None, max_length=32)
    email: str | None = Field(default=None, max_length=150)


class PersonRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cin: str
    employee_id: str
    full_name: str
    phone: str | None
    email: str | None
    is_active: bool
    created_at: datetime


class ChantierCreate(BaseModel):
    code: str = Field(..., min_length=2, max_length=50)
    name: str = Field(..., min_length=2, max_length=180)
    location: str | None = Field(default=None, max_length=200)
    gestionnaire_person_id: int | None = None


class ChantierRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    name: str
    location: str | None
    gestionnaire_person_id: int | None
    is_active: bool
    created_at: datetime


class AssignChantierRequest(BaseModel):
    person_id: int
    chantier_id: int
    allow_multi_site: bool = True
    note: str | None = None


class AccessNotificationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    person_id: int
    chantier_id: int
    event_type: AssignmentEventType
    message: str
    is_multi_site: bool
    is_seen_on_access: bool
    created_at: datetime


class ActorContext(BaseModel):
    role: RoleEnum
    scoped_chantier_ids: list[int] = Field(default_factory=list)