from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models
import schemas
from auth import get_cliente_atual

router = APIRouter(prefix="/produtos", tags=["Produtos"])


@router.get(
    "/",
    response_model=List[schemas.ProdutoOut],
    summary="Listar todos os produtos",
)
def listar_produtos(db: Session = Depends(get_db)):
    """Retorna todos os produtos da loja. Rota pública."""
    return db.query(models.Produto).all()


@router.get(
    "/{produto_id}",
    response_model=schemas.ProdutoComRoupas,
    summary="Buscar produto por ID (com roupas vinculadas)",
)
def obter_produto(produto_id: int, db: Session = Depends(get_db)):
    """
    Retorna os dados de um produto, incluindo todas as roupas vinculadas a ele.
    Rota pública.
    """
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )
    return produto


@router.get(
    "/{produto_id}/roupas",
    response_model=List[schemas.RoupaOut],
    summary="Listar roupas de um produto",
)
def listar_roupas_do_produto(produto_id: int, db: Session = Depends(get_db)):
    """Retorna todas as roupas vinculadas a um produto específico. Rota pública."""
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )
    return produto.roupas


@router.post(
    "/",
    response_model=schemas.ProdutoOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar novo produto",
)
def criar_produto(
    dados: schemas.ProdutoCreate,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),  # requer login
):
    """Cadastra um novo produto. Requer autenticação."""
    produto = models.Produto(**dados.model_dump())
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto


@router.put(
    "/{produto_id}",
    response_model=schemas.ProdutoOut,
    summary="Atualizar produto",
)
def atualizar_produto(
    produto_id: int,
    dados: schemas.ProdutoUpdate,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Atualiza os dados de um produto. Requer autenticação."""
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    # Atualiza apenas os campos enviados na requisição
    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(produto, campo, valor)

    db.commit()
    db.refresh(produto)
    return produto


@router.delete(
    "/{produto_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Excluir produto",
)
def deletar_produto(
    produto_id: int,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """
    Remove um produto e todas as roupas vinculadas (cascade).
    Requer autenticação.
    """
    produto = db.query(models.Produto).filter(models.Produto.id == produto_id).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )
    db.delete(produto)
    db.commit()
