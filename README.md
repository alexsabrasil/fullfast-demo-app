# FullFast Demo App

Laboratorio DevOps e DevSecOps | FAP 2026 | Terabits

## Objetivo

Validar o ciclo de publicacao de aplicacoes na plataforma
FullFast, incluindo CI/CD, gerenciamento de segredos,
deploy, logs e rollback.

## Stack

- Python 3.12
- Flask
- Gunicorn
- Pytest
- Docker
- GitHub Actions
- GitHub Container Registry

## Endpoints

| Endpoint | Finalidade |
|---|---|
| / | Interface principal |
| /health | Health Check |
| /api/version | Versao da aplicacao |
| /api/status | Estado operacional |

## Validacao local

- 7 testes automatizados aprovados.
- Container Docker com status healthy.
- Gunicorn com dois workers.
- Usuario nao root: UID 10001.
- Endpoints REST operacionais.

## Testes

    python -m pip install -r requirements-dev.txt
    python -m pytest -v

## Docker

    docker build -t fullfast-demo-app:1.0.0 .
    docker run --rm -p 127.0.0.1:3001:3000 fullfast-demo-app:1.0.0

Acesse http://localhost:3001.

## Controles de seguranca

- Execucao com usuario nao privilegiado.
- Health Check automatizado.
- Exclusao de arquivos .env do Git e do build.
- Dependencias diretas com versoes fixadas.
- Segredos protegidos nas respostas testadas.
- Permissoes restritas no workflow.

## Integracao FullFast

- Branch: main
- Workflow: deploy.yml
- Porta interna: 3000
- Registry: GHCR

## Variaveis de ambiente

- APP_ENV: ambiente de execucao.
- DEMO_SECRET: segredo ficticio para testes.
- APP_RUNTIME: ambiente de infraestrutura.

Nao utilize credenciais reais neste laboratorio.

## Status

Validacao local concluida.
Integracao com FullFast em andamento.

## Autoria

Alexsandra Tavares
DevOps e DevSecOps
Projeto Integrador FAP 2026 - Equipe Terabits
