# NeuroPrevent AI — Projeto integrado

Este pacote reúne o frontend enviado, a API FastAPI e o banco PostgreSQL em um único projeto.

## Estrutura

```text
NeuroPrevent_AI_Integrado/
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── config.js
│   └── script.js
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── routers/
│   └── services/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env.example
```

## O que já está conectado

1. **Frontend → API:** o formulário de autoavaliação envia as cinco respostas para `POST /api/v1/screenings/demo`.
2. **API → Banco:** a API usa SQLAlchemy para conectar ao PostgreSQL.
3. **Consulta de serviços:** a tela consulta `GET /api/v1/services`, que lê a tabela `health_services` no PostgreSQL.
4. **Documentação:** Swagger disponível em `http://127.0.0.1:8000/docs`.

## Como executar no Windows

### 1. Pré-requisitos
- Python 3.11 ou superior
- Docker Desktop em execução
- Visual Studio Code (recomendado)
- Extensão Live Server no VS Code

### 2. Preparar o backend

Abra o terminal na pasta raiz `NeuroPrevent_AI_Integrado`:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

### 3. Iniciar o PostgreSQL

```powershell
docker compose up -d db
```

Aguarde o container ficar saudável. O banco `neurop` e o usuário de desenvolvimento são criados automaticamente pelo Docker Compose.

### 4. Iniciar a API

Em outro terminal, ainda na pasta raiz:

```powershell
.venv\Scripts\activate
uvicorn app.main:app --reload
```

Abra `http://127.0.0.1:8000/docs` para conferir a API.

### 5. Abrir o frontend

No VS Code, abra a pasta `frontend`, clique com o botão direito em `index.html` e escolha **Open with Live Server**.

O Live Server normalmente abrirá `http://127.0.0.1:5500`. O arquivo `frontend/config.js` já aponta para `http://127.0.0.1:8000/api/v1`.

Se alterar a porta ou hospedar a API em outro endereço, atualize `NEUROPREVENT_API_URL` em `frontend/config.js` e inclua a origem do frontend em `FRONTEND_ORIGINS` no `.env`.

## Banco de dados

A tabela `health_services` é criada automaticamente ao iniciar a API. Ela armazena:
- nome do serviço;
- tipo (por exemplo, UBS, CAPS ou CAPS AD);
- endereço, cidade e estado;
- latitude e longitude;
- situação ativa/inativa.

**Atenção:** a tabela começa vazia. O projeto não insere endereços fictícios. Para disponibilizar resultados, importe uma base oficial e verificada, como dados do CNES/RAPS, após conferir licenças, atualização e qualidade dos registros.

## Limitações importantes desta versão

- O questionário da interface é apenas demonstrativo e usa cinco afirmações genéricas. Não é o AUDIT, não é o DAST-10, não é validado clinicamente e não deve ser usado para diagnóstico ou decisão clínica.
- As respostas do questionário não são armazenadas no banco.
- A classificação baixo/moderado/alto é ilustrativa, não representa uma avaliação clínica.
- A tabela de serviços não vem pré-preenchida.
- A criação automática das tabelas é adequada ao protótipo; para produção, use migrações Alembic.
- Antes de uso real, implemente controles de segurança, revisão clínica, governança de dados e conformidade com a LGPD.

## Parar o banco

```powershell
docker compose down
```

Para apagar também os dados persistidos no volume local (ação irreversível):

```powershell
docker compose down -v
```
