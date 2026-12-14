# Loja Virtual de Roupas — Backend

API REST desenvolvida com **Python + FastAPI** e banco de dados **SQLite**.

## Estrutura do Projeto

```
loja_virtual/
├── main.py           # Ponto de entrada da aplicação
├── database.py       # Configuração do SQLite + SQLAlchemy
├── models.py         # Modelos das tabelas do banco de dados
├── schemas.py        # Schemas Pydantic (validação e serialização)
├── auth.py           # Autenticação JWT e hashing de senha
├── routers/
│   ├── auth.py       # POST /auth/register  |  POST /auth/login
│   ├── clientes.py   # CRUD de clientes
│   ├── produtos.py   # CRUD de produtos
│   └── roupas.py     # CRUD de roupas
└── requirements.txt
```

## Instalação

```bash
# 1. Clone o repositório e entre na pasta
cd loja_virtual

# 2. Crie e ative um ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Rode o servidor
uvicorn main:app --reload
```

Acesse:
- **Swagger UI (docs interativos):** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

---

## Banco de Dados

O arquivo `loja_virtual.db` é gerado automaticamente na raiz do projeto na
primeira execução. As tabelas são criadas via SQLAlchemy ORM.

### Diagrama de relacionamento

```
Cliente
  id | nome | email | senha_hash | created_at

Produto
  id | nome | descricao | preco | categoria | created_at
  └── tem várias Roupas (1:N)

Roupa
  id | nome | tamanho | cor | material | quantidade_estoque | produto_id | created_at
       ↑ (P/M/G/GG/XGG)                                         ↑ FK → Produto
```

---

## Autenticação

A API usa **JWT (JSON Web Token)**. O fluxo é:

1. **Cadastro:** `POST /auth/register`
2. **Login:** `POST /auth/login` → retorna `access_token`
3. **Rotas protegidas:** envie o token no header:
   ```
   Authorization: Bearer <seu_token>
   ```

---

## Endpoints

### Autenticação
| Método | Rota | Descrição | Auth? |
|--------|------|-----------|-------|
| POST | `/auth/register` | Cadastrar cliente | Não |
| POST | `/auth/login` | Login (retorna JWT) | Não |

### Clientes
| Método | Rota | Descrição | Auth? |
|--------|------|-----------|-------|
| GET | `/clientes/` | Listar clientes | Sim |
| GET | `/clientes/{id}` | Buscar cliente | Sim |
| PUT | `/clientes/{id}` | Atualizar cliente | Sim |
| DELETE | `/clientes/{id}` | Excluir cliente | Sim |

### Produtos
| Método | Rota | Descrição | Auth? |
|--------|------|-----------|-------|
| GET | `/produtos/` | Listar produtos | Não |
| GET | `/produtos/{id}` | Buscar produto + roupas | Não |
| GET | `/produtos/{id}/roupas` | Roupas de um produto | Não |
| POST | `/produtos/` | Criar produto | Sim |
| PUT | `/produtos/{id}` | Atualizar produto | Sim |
| DELETE | `/produtos/{id}` | Excluir produto | Sim |

### Roupas
| Método | Rota | Descrição | Auth? |
|--------|------|-----------|-------|
| GET | `/roupas/` | Listar roupas | Não |
| GET | `/roupas/{id}` | Buscar roupa | Não |
| POST | `/roupas/` | Criar roupa | Sim |
| PUT | `/roupas/{id}` | Atualizar roupa | Sim |
| DELETE | `/roupas/{id}` | Excluir roupa | Sim |

---

## Exemplos de uso

### Cadastro
```json
POST /auth/register
{
  "nome": "João Silva",
  "email": "joao@email.com",
  "senha": "minhasenha123"
}
```

### Login
```json
POST /auth/login
{
  "email": "joao@email.com",
  "senha": "minhasenha123"
}
```

### Criar produto
```json
POST /produtos/
Authorization: Bearer <token>

{
  "nome": "Camiseta Básica",
  "descricao": "100% algodão, confortável para o dia a dia",
  "preco": 49.90,
  "categoria": "Camisetas"
}
```

### Criar roupa (vinculada ao produto)
```json
POST /roupas/
Authorization: Bearer <token>

{
  "nome": "Camiseta Básica Branca M",
  "tamanho": "M",
  "cor": "Branco",
  "material": "100% Algodão",
  "quantidade_estoque": 50,
  "produto_id": 1
}
```

---

## Tecnologias utilizadas

- **FastAPI** — framework web moderno e rápido
- **SQLAlchemy** — ORM para banco de dados relacional
- **SQLite** — banco de dados leve e sem instalação
- **Pydantic v2** — validação de dados
- **python-jose** — geração e verificação de tokens JWT
- **passlib + bcrypt** — hashing seguro de senhas
- **Uvicorn** — servidor ASGI para rodar a aplicação

---

## Desenvolvido para

Faculdade CCI — Curso de Análise e Desenvolvimento de Sistemas
Disciplina: Desenvolvimento de APIs REST
