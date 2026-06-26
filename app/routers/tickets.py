from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Ticket
from app.schemas import TicketCreate, TicketResponse, TicketStatsResponse, TicketUpdate


router = APIRouter(
    prefix="/tickets",
    tags=["Chamados"]
)


@router.post(
    "/",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_ticket(ticket_data: TicketCreate, db: Session = Depends(get_db)):
    assigned_to = ticket_data.assigned_to.strip()

    if not assigned_to:
        assigned_to = "Não atribuído"

    ticket = Ticket(
        title=ticket_data.title,
        description=ticket_data.description,
        requester=ticket_data.requester,
        category=ticket_data.category,
        assigned_to=assigned_to,
        priority=ticket_data.priority,
        status="aberto"
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


@router.get("/", response_model=list[TicketResponse])
def list_tickets(
    status_filter: Optional[str] = Query(None, alias="status"),
    priority: Optional[str] = None,
    category: Optional[str] = None,
    assigned_to: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Ticket)

    if status_filter:
        query = query.filter(Ticket.status == status_filter)

    if priority:
        query = query.filter(Ticket.priority == priority)

    if category:
        query = query.filter(Ticket.category == category)

    if assigned_to:
        query = query.filter(Ticket.assigned_to.ilike(f"%{assigned_to}%"))

    return query.order_by(Ticket.id.desc()).all()


@router.get("/stats", response_model=TicketStatsResponse)
def get_ticket_stats(db: Session = Depends(get_db)):
    total = db.query(Ticket).count()

    abertos = db.query(Ticket).filter(Ticket.status == "aberto").count()
    em_andamento = db.query(Ticket).filter(Ticket.status == "em_andamento").count()
    resolvidos = db.query(Ticket).filter(Ticket.status == "resolvido").count()

    prioridade_baixa = db.query(Ticket).filter(Ticket.priority == "baixa").count()
    prioridade_media = db.query(Ticket).filter(Ticket.priority == "media").count()
    prioridade_alta = db.query(Ticket).filter(Ticket.priority == "alta").count()

    hardware = db.query(Ticket).filter(Ticket.category == "hardware").count()
    software = db.query(Ticket).filter(Ticket.category == "software").count()
    rede = db.query(Ticket).filter(Ticket.category == "rede").count()
    acesso = db.query(Ticket).filter(Ticket.category == "acesso").count()
    outros = db.query(Ticket).filter(Ticket.category == "outros").count()

    nao_atribuidos = db.query(Ticket).filter(Ticket.assigned_to == "Não atribuído").count()

    return {
        "total": total,
        "abertos": abertos,
        "em_andamento": em_andamento,
        "resolvidos": resolvidos,
        "prioridade_baixa": prioridade_baixa,
        "prioridade_media": prioridade_media,
        "prioridade_alta": prioridade_alta,
        "hardware": hardware,
        "software": software,
        "rede": rede,
        "acesso": acesso,
        "outros": outros,
        "nao_atribuidos": nao_atribuidos
    }


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chamado não encontrado"
        )

    return ticket


@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    ticket_data: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chamado não encontrado"
        )

    update_data = ticket_data.model_dump(exclude_unset=True)

    if "assigned_to" in update_data and update_data["assigned_to"]:
        update_data["assigned_to"] = update_data["assigned_to"].strip()

    for field, value in update_data.items():
        setattr(ticket, field, value)

    db.commit()
    db.refresh(ticket)

    return ticket


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chamado não encontrado"
        )

    db.delete(ticket)
    db.commit()

    return None