"""
popular_banco.py
────────────────
Inicializa o banco de dados SQLite e insere dados de exemplo.
Execute uma vez antes de subir o servidor:

    python popular_banco.py
"""

from database import engine, Base, SessionLocal
import models
from auth import hash_senha

# ── 1. Cria todas as tabelas ──────────────────────────────────────────────────
print("Criando tabelas no banco de dados...")
Base.metadata.create_all(bind=engine)
print("✅ Tabelas criadas: clientes, produtos, roupas\n")

db = SessionLocal()

# ── 2. Verifica se o banco já tem dados ──────────────────────────────────────
if db.query(models.Cliente).count() > 0:
    print("⚠️  Banco já possui dados. Encerrando para não duplicar.")
    db.close()
    exit()

# ── 3. Clientes ───────────────────────────────────────────────────────────────
print("Inserindo clientes...")
clientes = [
    models.Cliente(
        nome="Admin Loja",
        email="admin@loja.com",
        senha_hash=hash_senha("admin123"),
    ),
    models.Cliente(
        nome="Maria Souza",
        email="maria@email.com",
        senha_hash=hash_senha("senha456"),
    ),
    models.Cliente(
        nome="João Silva",
        email="joao@email.com",
        senha_hash=hash_senha("senha789"),
    ),
]
db.add_all(clientes)
db.commit()
print(f"✅ {len(clientes)} clientes inseridos.\n")

# ── 4. Produtos ───────────────────────────────────────────────────────────────
print("Inserindo produtos...")
produtos = [
    models.Produto(
        nome="Camiseta Básica",
        descricao="Camiseta 100% algodão, confortável para o dia a dia.",
        preco=49.90,
        categoria="Camisetas",
    ),
    models.Produto(
        nome="Calça Jeans Skinny",
        descricao="Calça jeans com elastano, corte skinny.",
        preco=129.90,
        categoria="Calças",
    ),
    models.Produto(
        nome="Vestido Floral",
        descricao="Vestido leve com estampa floral, ideal para o verão.",
        preco=89.90,
        categoria="Vestidos",
    ),
    models.Produto(
        nome="Moletom Canguru",
        descricao="Moletom com capuz e bolso canguru, tecido felpudo.",
        preco=159.90,
        categoria="Moletons",
    ),
]
db.add_all(produtos)
db.commit()

# Recarrega para ter os IDs gerados
for p in produtos:
    db.refresh(p)
print(f"✅ {len(produtos)} produtos inseridos.\n")

# ── 5. Roupas (variações de cada produto) ─────────────────────────────────────
print("Inserindo roupas...")
roupas = [
    # Camiseta Básica
    models.Roupa(nome="Camiseta Básica Branca P",  tamanho="P",  cor="Branco",  material="100% Algodão", quantidade_estoque=30, produto_id=produtos[0].id),
    models.Roupa(nome="Camiseta Básica Branca M",  tamanho="M",  cor="Branco",  material="100% Algodão", quantidade_estoque=50, produto_id=produtos[0].id),
    models.Roupa(nome="Camiseta Básica Preta G",   tamanho="G",  cor="Preto",   material="100% Algodão", quantidade_estoque=40, produto_id=produtos[0].id),
    models.Roupa(nome="Camiseta Básica Cinza GG",  tamanho="GG", cor="Cinza",   material="100% Algodão", quantidade_estoque=20, produto_id=produtos[0].id),

    # Calça Jeans Skinny
    models.Roupa(nome="Calça Jeans Skinny Azul 36", tamanho="P",  cor="Azul Claro", material="Jeans com elastano", quantidade_estoque=15, produto_id=produtos[1].id),
    models.Roupa(nome="Calça Jeans Skinny Azul 38", tamanho="M",  cor="Azul Claro", material="Jeans com elastano", quantidade_estoque=25, produto_id=produtos[1].id),
    models.Roupa(nome="Calça Jeans Skinny Preta 40", tamanho="G", cor="Preto",      material="Jeans com elastano", quantidade_estoque=10, produto_id=produtos[1].id),

    # Vestido Floral
    models.Roupa(nome="Vestido Floral Rosa P",  tamanho="P", cor="Rosa", material="Viscose", quantidade_estoque=12, produto_id=produtos[2].id),
    models.Roupa(nome="Vestido Floral Rosa M",  tamanho="M", cor="Rosa", material="Viscose", quantidade_estoque=18, produto_id=produtos[2].id),
    models.Roupa(nome="Vestido Floral Verde G", tamanho="G", cor="Verde", material="Viscose", quantidade_estoque=8, produto_id=produtos[2].id),

    # Moletom Canguru
    models.Roupa(nome="Moletom Canguru Preto M",  tamanho="M",  cor="Preto", material="Moletom Felpudo", quantidade_estoque=22, produto_id=produtos[3].id),
    models.Roupa(nome="Moletom Canguru Preto G",  tamanho="G",  cor="Preto", material="Moletom Felpudo", quantidade_estoque=18, produto_id=produtos[3].id),
    models.Roupa(nome="Moletom Canguru Cinza GG", tamanho="GG", cor="Cinza", material="Moletom Felpudo", quantidade_estoque=10, produto_id=produtos[3].id),
]
db.add_all(roupas)
db.commit()
print(f"✅ {len(roupas)} roupas inseridas.\n")

db.close()

# ── 6. Resumo ─────────────────────────────────────────────────────────────────
print("=" * 45)
print("🎉 Banco populado com sucesso!")
print("=" * 45)
print(f"  👤 Clientes : {len(clientes)}")
print(f"  📦 Produtos : {len(produtos)}")
print(f"  👗 Roupas   : {len(roupas)}")
print()
print("Credenciais de teste:")
print("  admin@loja.com  /  admin123")
print("  maria@email.com /  senha456")
print("  joao@email.com  /  senha789")
print()
print("Rode o servidor com:  uvicorn main:app --reload")
