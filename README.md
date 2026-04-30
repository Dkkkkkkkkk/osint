<h1 align="center"><b>OSINT SCANNER</b></h1>

<p align="center">
  <b>🕵️‍♂️ Uma suíte de Inteligência de Fontes Abertas (OSINT) e auditoria de segurança, otimizada para terminais mobile. 📱</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Versão-V1.5-00FFFF?style=flat-square&logo=android" alt="Versão V1.5">
  <img src="https://img.shields.io/badge/Platform-TERMUX-black?style=flat-square&logo=linux" alt="Plataforma Termux">
  <img src="https://img.shields.io/badge/Language-Python%203.x-blue?style=flat-square&logo=python" alt="Python 3">
</p>

---

## 📋 Visão Geral

O **OSINT Scanner** é uma ferramenta de linha de comando (CLI) desenvolvida para auxiliar pesquisadores em auditorias de segurança e validação de informações de fontes abertas, focada em performance e compatibilidade com terminais móveis (Termux).

---

## 💀 Funcionalidades Detalhadas

| Módulo | Ação | Descrição Técnica |
| :---: | :--- | :--- |
| **RECON** | 🔍 Rastreamento | Mapeamento de usuários em plataformas como GitHub, Instagram, Reddit, entre outras, de forma assíncrona. |
| **BREACH** | ☣️ Auditoria | Integração com o Hunter para verificação de credenciais e integridade de e-mails. |
| **CRYPT** | 🗜️ Criptografia | Geração de hashes de segurança (MD5 e SHA256) diretamente no terminal. |
| **DORKS** | 📡 Segurança | Geração de consultas (dorks) avançadas para encontrar arquivos e diretórios expostos. |

---

## ⚙️ Protocolos de Instalação

Para que o script funcione corretamente, instale as bibliotecas necessárias para requisições e estilização do terminal:

```bash
pip install aiohttp colorama
