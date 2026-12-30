# Daily Diet API

API para registrar refeições e marcar se cada uma está dentro ou fora da dieta.

## Rotas

| Método | Rota | O que faz |
|---|---|---|
| POST | `/meals` | Registra uma refeição |
| GET | `/meals` | Lista as refeições |
| GET | `/meals/<id>` | Mostra uma refeição |
| PUT | `/meals/<id>` | Atualiza uma refeição |
| DELETE | `/meals/<id>` | Apaga uma refeição |

Campos: `name` (obrigatório), `description`, `date_time` e `is_on_diet`.

## Tecnologias

Python, Flask, SQLAlchemy, SQLite e Pytest.

## Como rodar

```bash
git clone https://github.com/mvitoriaaa/Daily-Diet-API.git
cd Daily-Diet-API
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

A API fica em `http://localhost:5000`. O banco SQLite é criado sozinho na primeira vez.

## Testes

Com a API rodando, abra outro terminal:

```bash
pytest testes.py
```

---

Mais projetos no meu [portfólio](https://portifolio-arkill.vercel.app).
