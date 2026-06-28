from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models
import schemas
from auth import get_cliente_atual

router = APIRouter(prefix="/roupas", tags=["Roupas"])


@router.get(
    "/",
    response_model=List[schemas.RoupaOut],
    summary="Listar todas as roupas",
)
def listar_roupas(db: Session = Depends(get_db)):
    """Retorna todas as roupas cadastradas. Rota pública."""
    return db.query(models.Roupa).all()


@router.get(
    "/{roupa_id}",
    response_model=schemas.RoupaOut,
    summary="Buscar roupa por ID",
)
def obter_roupa(roupa_id: int, db: Session = Depends(get_db)):
    """Retorna os dados de uma roupa específica. Rota pública."""
    roupa = db.query(models.Roupa).filter(models.Roupa.id == roupa_id).first()
    if not roupa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Roupa não encontrada.",
        )
    return roupa


@router.post(
    "/",
    response_model=schemas.RoupaOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar nova roupa",
)
def criar_roupa(
    dados: schemas.RoupaCreate,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),  # requer login
):
    """
    Cadastra uma nova roupa e a vincula a um produto existente.
    Requer autenticação.
    """
    # Verifica se o produto existe antes de criar a roupa
    produto = db.query(models.Produto).filter(models.Produto.id == dados.produto_id).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id={dados.produto_id} não encontrado.",
        )

    roupa = models.Roupa(**dados.model_dump())
    db.add(roupa)
    db.commit()
    db.refresh(roupa)
    return roupa


@router.put(
    "/{roupa_id}",
    response_model=schemas.RoupaOut,
    summary="Atualizar roupa",
)
def atualizar_roupa(
    roupa_id: int,
    dados: schemas.RoupaUpdate,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Atualiza os dados de uma roupa. Requer autenticação."""
    roupa = db.query(models.Roupa).filter(models.Roupa.id == roupa_id).first()
    if not roupa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Roupa não encontrada.",
        )

    # Se mudar o produto, verifica se o novo produto existe
    if dados.produto_id is not None:
        produto = db.query(models.Produto).filter(models.Produto.id == dados.produto_id).first()
        if not produto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto com id={dados.produto_id} não encontrado.",
            )

    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(roupa, campo, valor)

    db.commit()
    db.refresh(roupa)
    return roupa


@router.delete(
    "/{roupa_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Excluir roupa",
)
def deletar_roupa(
    roupa_id: int,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Remove uma roupa do sistema. Requer autenticação."""
    roupa = db.query(models.Roupa).filter(models.Roupa.id == roupa_id).first()
    if not roupa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Roupa não encontrada.",
        )
    db.delete(roupa)
    db.commit()
