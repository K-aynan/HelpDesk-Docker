from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


Priority = Literal["baixa", "media", "alta"]
Status = Literal["aberto", "em_andamento", "resolvido"]
Category = Literal["hardware", "software", "rede", "acesso", "outros"]


class TicketCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str = Field(..., min_length=5)
    requester: str = Field(..., min_length=2, max_length=100)
    category: Category = "hardware"
    assigned_to: str = Field("Não atribuído", min_length=2, max_length=100)
    priority: Priority = "media"


class TicketUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=120)
    description: Optional[str] = Field(None, min_length=5)
    requester: Optional[str] = Field(None, min_length=2, max_length=100)
    category: Optional[Category] = None
    assigned_to: Optional[str] = Field(None, min_length=2, max_length=100)
    priority: Optional[Priority] = None
    status: Optional[Status] = None


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    requester: str
    category: str
    assigned_to: str
    priority: str
    status: str
    created_at: datetime
    updated_at: datetime


class TicketStatsResponse(BaseModel):
    total: int
    abertos: int
    em_andamento: int
    resolvidos: int
    prioridade_baixa: int
    prioridade_media: int
    prioridade_alta: int
    hardware: int
    software: int
    rede: int
    acesso: int
    outros: int
    nao_atribuidos: int