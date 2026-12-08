# NeuroPrevent AI — Backend

API inicial em Python 3.11, FastAPI, Pydantic e PostgreSQL 16/PostGIS, seguindo a arquitetura descrita no projeto.

Vídeo: https://drive.google.com/file/d/1gVvoTJWf7hIAQpZbKA0vZgDTTTC8oU9P/view

## Endpoints

- `GET /` — informações básicas.
- `GET /api/v1/health` — disponibilidade da API.
- `POST /api/v1/screenings/demo` — questionário educativo demonstrativo; não salva respostas.
- `GET /api/v1/services` — consulta unidades cadastradas por cidade, tipo e proximidade.
- `/docs` — documentação interativa Swagger.

## Aviso clínico importante

`/screenings/demo` usa cinco respostas sim/não e faixas exclusivamente ilustrativas. **Não implementa AUDIT nem DAST-10**, não é instrumento validado e não fornece diagnóstico ou triagem clínica real. Antes de usar esses instrumentos, implemente as perguntas, regras e versões corretas com revisão de profissionais habilitados e verifique permissões/licenças aplicáveis. O endpoint não persiste as respostas.

## Executar localmente

Requer Python 3.11+ e Docker Desktop.

1. `python -m venv .venv`
2. Ative o ambiente:
   - Windows: `.venv\\Scripts\\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. Copie `.env.example` para `.env`.
5. Inicie o banco: `docker compose up -d db`
6. Inicie a API: `uvicorn app.main:app --reload`
7. Acesse `http://127.0.0.1:8000/docs`.

## Testar

Health check:
```bash
curl http://127.0.0.1:8000/api/v1/health
```

Questionário demonstrativo:
```bash
curl -X POST http://127.0.0.1:8000/api/v1/screenings/demo -H "Content-Type: application/json" -d "{\"answers\":[false,true,false,true,false]}"
```

Consulta de serviços:
```bash
curl "http://127.0.0.1:8000/api/v1/services?city=Embu%20das%20Artes&service_type=CAPS"
```

A tabela de serviços começa vazia. Cadastre unidades a partir de fonte oficial, como CNES, e valide os dados; não use endereços fictícios.

## Estrutura

```text
app/
  main.py
  config.py
  database.py
  models.py
  schemas.py
  routers/health.py
  routers/screenings.py
  routers/services.py
  services/screening.py
requirements.txt
.env.example
docker-compose.yml
Dockerfile
```

## Próximas etapas

1. Implementar AUDIT e DAST-10 com validação profissional.
2. Adicionar Alembic para migrações e consultas geoespaciais PostGIS.
3. Importar e atualizar dados CNES/RAPS com fonte e data de atualização.
4. Criar autenticação e autorização para o painel de gestão.
5. Aplicar controles LGPD, retenção, auditoria, criptografia e testes de segurança.
6. Criar testes automatizados e CI/CD.

## Privacidade

Protótipo acadêmico. Não armazena respostas nem dados pessoais. Não conecte dados de saúde identificáveis nem publique o serviço sem avaliação de segurança, privacidade e governança clínica.
