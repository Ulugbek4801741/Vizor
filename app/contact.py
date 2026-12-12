"""Admin-managed public contact settings for VIZOR."""
import re
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, Session


def install_contact_routes(app):
    # Import after app.main has finished defining its shared DB/auth objects.
    from app.main import Base, get_db, require_roles

    class ContactSetting(Base):
        __tablename__ = "contact_settings"
        key: Mapped[str] = mapped_column(String(80), primary_key=True)
        value: Mapped[str] = mapped_column(String(500), default="")
        updated_at: Mapped[datetime] = mapped_column(
            DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
        )

    class ContactUpdate(BaseModel):
        phone: str = Field(min_length=7, max_length=24)

    router = APIRouter()

    def normalized_phone(value: str) -> str:
        phone = re.sub(r"[\\s()\\-]", "", value)
        if not re.fullmatch(r"\\+[1-9][0-9]{7,14}", phone):
            raise HTTPException(422, "Phone must use international format, e.g. +998919797236")
        return phone

    @router.get("/api/contact")
    def public_contact(db: Session = Depends(get_db)):
        row = db.get(ContactSetting, "phone")
        return {"phone": row.value if row else "+998919797236"}

    @router.get("/api/admin/contact")
    def admin_get_contact(
        db: Session = Depends(get_db),
        user=Depends(require_roles("admin")),
    ):
        row = db.get(ContactSetting, "phone")
        return {"phone": row.value if row else "+998919797236"}

    @router.put("/api/admin/contact")
    def admin_update_contact(
        data: ContactUpdate,
        db: Session = Depends(get_db),
        user=Depends(require_roles("admin")),
    ):
        phone = normalized_phone(data.phone)
        row = db.get(ContactSetting, "phone")
        if row is None:
            row = ContactSetting(key="phone", value=phone)
            db.add(row)
        else:
            row.value = phone
        db.commit()
        db.refresh(row)
        return {"saved": True, "phone": row.value}

    app.include_router(router)
