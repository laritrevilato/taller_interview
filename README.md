# API de sucesso

API simples em Python 3, sem dependências externas.

Para iniciar localmente:

```sh
python3 server.py
```

Para consultar:

```sh
curl -i http://127.0.0.1:8000/api/sucesso
```

A rota `GET /api/sucesso` retorna HTTP `200` e JSON:

```json
{"sucesso": true}
```

Rotas inexistentes retornam HTTP `404` com uma mensagem em JSON.
Use as variáveis de ambiente `HOST` e `PORT` para alterar o endereço e a porta.
Encerre o servidor com `Ctrl+C`.
