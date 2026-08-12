from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class TraineeBase(BaseModel):
    tipo_doc: str = Field(
        ..., description="Tipo de documento del aprendiz (CC, TI, CE)",
        pattern="^(CC|TI|CE)$"
    )
    documento: str = Field(
        ..., description="Número de documento del aprendiz",
        min_length=6, max_length=12, pattern="^[0-9]+$"
    )
    nombre: str = Field(
        ..., description="Nombre completo del aprendiz",
        min_length=2, max_length=100
    )
    ficha: str = Field(
        ..., description="Número de ficha del aprendiz",
        pattern="^[0-9]+$"
    )
    programa: str = Field(
        ..., description="Programa de formación del aprendiz",
        min_length=2, max_length=100
    )
    email: EmailStr = Field(..., description="Correo electrónico del aprendiz")


class TraineeCreate(TraineeBase):
    """Datos requeridos para registrar un nuevo aprendiz."""
    pass


class TraineeUpdate(BaseModel):
    """Datos opcionales para editar un aprendiz existente.
    El documento no se incluye porque es el identificador del registro.
    """
    tipo_doc: Optional[str] = Field(None, pattern="^(CC|TI|CE)$")
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    ficha: Optional[str] = Field(None, pattern="^[0-9]+$")
    programa: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None


class TraineeResponse(TraineeBase):
    """Representación de un aprendiz devuelta por la API."""
    pass