<h1 align="center"><b>OSINT SCANNER</b></h1>

<p align="center">
  <b>🕵️‍♂️ Uma suíte de Inteligência de Fontes Abertas (OSINT) e auditoria de segurança, otimizada para terminais mobile. 📱</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-V1.5-00FFFF?style=flat-square" alt="Versão V1.5">
  <img src="https://img.shields.io/badge/Platform-TERMUX-black?style=flat-square" alt="Plataforma Termux">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=flat-square" alt="Python 3">
</p>

---

## 📋 Visão Geral

O **OSINT Scanner** é uma ferramenta de linha de comando (CLI) desenvolvida para auxiliar pesquisadores em auditorias de segurança e validação de informações de fontes abertas, focada em performance e compatibilidade com terminais móveis (Termux).

---

## 💀 Funcionalidades Detalhadas

| Módulo | Ação | Descrição Técnica |
| :---: | :--- | :--- |
| **RECON** | 🔍 Rastreamento | Mapeamento de usuários em plataformas como GitHub, Instagram, Reddit, entre outras, de forma assíncrona. |
| **BREACH** | ☣️ Auditoria | Integração para verificação de credenciais e integridade de e-mails. |
| **CRYPT** | 🗜️ Criptografia | Geração de hashes de segurança (MD5 e SHA256) diretamente no terminal. |
| **DORKS** | 📡 Segurança | Geração de consultas (dorks) avançadas para encontrar arquivos e diretórios expostos. |

---

## 🛠️ Ferramentas Integradas (Awesome-OSINT Style)

Nesta versão expandida, o motor de busca do sistema suporta os mesmos alvos de inteligência utilizados na suíte Awesome-OSINT:

| Categoria | Fontes | Descrição |
| :--- | :--- | :--- |
| **Email/Pessoas** | Hunter, DeHashed, IntelX | Investigação de vazamentos e fontes de dados de domínio público. |
| **Redes Sociais** | GitHub, Instagram, Twitter | Identificação de rastros digitais e metadados de usuários. |
| **Domínios/IPs** | Shodan, Censys, VirusTotal | Verificação de infraestruturas, portas abertas e reputação de host. |

---

## ⚙️ Protocolos de Instalação

Instale as dependências executando o comando abaixo:

```bash
pip install aiohttp colorama
```

---

## 🚀 Iniciação do Sistema

| Passo | Comando | Descrição |
| :---: | :--- | :--- |
| **01** | `git clone https://github.com/Dkkkkkkkkk/osint.git` | Clona o repositório para o seu dispositivo. |
| **02** | `cd osint` | Acessa a pasta do projeto. |
| **03** | `chmod +x osint.py` | Garante a permissão de execução do script. |
| **04** | `python3 osint.py` | Inicia o painel interativo. |

---

## 💻 Interface de Exemplo

```text
╔═══════════════════════════════════════════════════════════╗
║   ____    _____   ___   _   _   _____                     ║
║  / __ \  / ____| |_ _| | \ | | |_   _|                    ║
║ | |  | || (___    | |  |  \| |   | |                      ║
║ | |  | | \___ \   | |  | . ` |   | |                      ║
║ | |__| | ____) | _| |_ | |\  |  _| |_                     ║
║  \____/ |_____/ |_____||_| \_| |_____|                    ║
║                                                           ║
║     [ OSINT SCANNER V1.5 ]                                ║
║     [ fernandes.dev     ]                                ║
╚═══════════════════════════════════════════════════════════╝
```

---

<p align="center">
  <sub>Operação OSINT Scanner | Desenvolvido com 💻 por fernandes.dev</sub>
</p>
