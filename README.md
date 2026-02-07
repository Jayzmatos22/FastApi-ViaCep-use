<div align="center">

# 🚀 FastAPI ViaCEP Use

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

<p align="center">
  <b>Uma API moderna e assíncrona para consulta de endereços brasileiros.</b>
</p>

<img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" width="250">

</div>

---

## 📝 Sobre o Projeto
Este projeto foi desenvolvido para aprender a integração do **FastAPI** com serviços externos. Ele consome a API do [ViaCEP](https://viacep.com.br/) de forma assíncrona, permitindo que o servidor lide com múltiplas requisições sem travar.

### 🌟 Funcionalidades
- [x] Consulta de CEP em tempo real.
- [x] Logs automáticos no terminal a cada busca.
- [x] Estrutura modular usando `APIRouter`.

---

## 🛠️ Tecnologias e Bibliotecas
<table>
  <tr>
    <td><b>Biblioteca</b></td>
    <td><b>Função</b></td>
  </tr>
  <tr>
    <td><code>fastapi</code></td>
    <td>Framework principal da API</td>
  </tr>
  <tr>
    <td><code>httpx</code></td>
    <td>Cliente HTTP assíncrono</td>
  </tr>
  <tr>
    <td><code>uvicorn</code></td>
    <td>Servidor de aplicação ASGI</td>
  </tr>
</table>

---

## 🚀 Como Rodar
```bash
# 1. Instale as dependências
pip install fastapi uvicorn httpx

# 2. Execute o servidor
uvicorn main:app --reload