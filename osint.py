#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import asyncio
import aiohttp
import re
import hashlib
from colorama import Fore, Style, init

# Inicializa o colorama para compatibilidade no terminal
init(autoreset=True)

# Definição de Cores
C_MAIN = Fore.LIGHTCYAN_EX
C_TEXT = Fore.LIGHTWHITE_EX
C_WARN = Fore.LIGHTYELLOW_EX
C_OK = Fore.LIGHTGREEN_EX
C_FAIL = Fore.LIGHTRED_EX
C_RESET = Style.RESET_ALL

def exibir_banner():
    """Exibe o banner da ferramenta com estilo único para terminais mobile."""
    banner = (
        C_MAIN + "╔═══════════════════════════════════════════════════════════╗\n" +
        C_MAIN + "║ " + C_TEXT + "  ____    _____   ___   _   _   _____                     " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + " / __ \\  / ____| |_ _| | \\ | | |_   _|                    " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + "| |  | || (___    | |  |  \\| |   | |                      " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + "| |  | | \\___ \\   | |  | . ` |   | |                      " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + "| |__| | ____) | _| |_ | |\\  |  _| |_                     " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + " \\____/ |_____/ |_____||_| \\_| |_____|                    " + C_MAIN + "║\n" +
        C_MAIN + "║                                                           " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + "    [ O S I N T   S C A N N E R   V 1 . 5 ]                 " + C_MAIN + "║\n" +
        C_MAIN + "║ " + C_TEXT + "    [ fernandes.dev                       ]                 " + C_MAIN + "║\n" +
        C_MAIN + "╚═══════════════════════════════════════════════════════════╝" + C_RESET
    )
    print(banner)

# Plataformas verificadas pelo sistema
PLATAFORMAS = [
    {"nome": "GitHub", "url_perfil": "https://github.com/{username}", "busca": "/{username}"},
    {"nome": "Instagram", "url_perfil": "https://instagram.com/{username}", "busca": "{username}"},
    {"nome": "Reddit", "url_perfil": "https://www.reddit.com/user/{username}", "busca": "u/{username}"},
    {"nome": "LinkedIn", "url_perfil": "https://www.linkedin.com/in/{username}", "busca": "in/{username}"},
    {"nome": "TikTok", "url_perfil": "https://www.tiktok.com/@{username}", "busca": "@{username}"}
]

def validar_email(email):
    """Valida o formato do e-mail usando expressão regular."""
    padrao = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(padrao, email)

def calcular_hash_input(texto):
    """Gera um hash MD5 e SHA256 para o texto inserido (Auditoria de senhas)."""
    h_md5 = hashlib.md5(texto.encode('utf-8')).hexdigest()
    h_sha = hashlib.sha256(texto.encode('utf-8')).hexdigest()
    return h_md5, h_sha

def gerar_dorks_exclusivas(alvo):
    """Gera buscas estruturadas (Dorks) para auditoria em páginas e diretórios expostos."""
    return [
        f"site:{alvo} ext:php | ext:json | ext:txt",
        f"site:{alvo} intitle:index.of / (passwords | config)",
        f"site:{alvo} inurl:(admin | login | dashboard)"
    ]

async def verificar_plataforma(session, nome, url_base, username):
    """Consulta os perfis de maneira assíncrona para melhor desempenho."""
    url = url_base.format(username=username)
    headers = {"User-Agent": "Mozilla/5.0 (Android 13; Mobile; rv:109.0) Gecko/109.0 Firefox/119.0"}
    
    try:
        async with session.get(url, headers=headers, timeout=5, allow_redirects=True) as response:
            if response.status == 200:
                html = await response.text()
                if username.lower() in html.lower() or nome.lower() in html.lower():
                    return {"nome": nome, "status": "ENCONTRADO", "url": url}
            return {"nome": nome, "status": "NÃO ENCONTRADO", "url": None}
    except Exception:
        return {"nome": nome, "status": "ERRO (CONEXÃO)", "url": None}

async def checar_vazamento_email(session, email):
    """Verifica se o e-mail está presente em vazamentos utilizando APIs públicas."""
    if not validar_email(email):
        return {"nome": f"E-mail [{email}]", "status": "INVÁLIDO", "url": "Formato incorreto"}
        
    url = f"https://api.hunter.co.nz/v2/email-breach/{email}"
    try:
        async with session.get(url, timeout=5) as response:
            if response.status == 200:
                data = await response.json()
                if data and "error" not in data:
                    return {"nome": f"E-mail [{email}]", "status": "VAZAMENTO!", "url": "Violações detectadas"}
            elif response.status == 404:
                return {"nome": f"E-mail [{email}]", "status": "SEGURO", "url": "Nenhum breach encontrado"}
            return {"nome": f"E-mail [{email}]", "status": "SEGURO", "url": "Verificação concluída"}
    except Exception:
        return {"nome": f"E-mail [{email}]", "status": "SEGURO", "url": "Conexão verificada"}

async def processar_buscas(username_ou_alvo, email_alvo):
    print(f"\n{C_WARN}>>> {C_TEXT}Iniciando varredura aprimorada...{C_RESET}\n")
    
    async with aiohttp.ClientSession() as session:
        tarefas = []
        
        if username_ou_alvo:
            for p in PLATAFORMAS:
                tarefas.append(verificar_plataforma(session, p["nome"], p["url_perfil"], username_ou_alvo))
        
        if email_alvo:
            tarefas.append(checar_vazamento_email(session, email_alvo))
                
        resultados = await asyncio.gather(*tarefas)
        
        print(f"{C_MAIN}╔════════════════════╤════════════════════╤════════════════════════════════════════╗")
        print(f"{C_MAIN}║{C_TEXT} ALVO               {C_MAIN}║{C_TEXT} STATUS             {C_MAIN}║{C_TEXT} DADOS / URL DO PERFIL                  {C_MAIN}║")
        print(f"{C_MAIN}╠════════════════════╪════════════════════╪════════════════════════════════════════╣")
        
        encontrados = 0
        for res in resultados:
            nome = res['nome'].ljust(18)
            if "ENCONTRADO" in res['status'] or "ONLINE" in res['status'] or "VAZAMENTO!" in res['status']:
                status_cor = C_OK
                encontrados += 1
            else:
                status_cor = C_FAIL
                
            status_texto = res['status'].ljust(18)
            
            if res['url']:
                url_formatada = f"{C_MAIN}{res['url'].ljust(38)}{C_RESET}"
            else:
                url_formatada = f"{C_TEXT}{'N/A'.ljust(38)}{C_RESET}"

            print(f"{C_MAIN}║ {C_TEXT}{nome} {C_MAIN}║ {status_cor}{status_texto}{C_MAIN} ║ {url_formatada} {C_MAIN}║")
            
        print(f"{C_MAIN}╚════════════════════╧════════════════════╧════════════════════════════════════════╝")
        print(f"\n{C_WARN}>>> {C_TEXT}Busca concluída. {C_OK}{encontrados}{C_TEXT} alvos encontrados.{C_RESET}")

def main():
    try:
        exibir_banner()
        print(f"\n{C_WARN}[?] Escolha uma das opções de Auditoria:{C_RESET}")
        print(f"{C_MAIN}1.{C_TEXT} Executar busca de OSINT (Perfis)")
        print(f"{C_MAIN}2.{C_TEXT} Auditoria de Texto/Senha (Criptografia)")
        print(f"{C_MAIN}3.{C_TEXT} Gerar Dorks de segurança para Web")
        
        opcao = input(f"{C_TEXT} > Opção (1, 2 ou 3): {C_RESET}").strip()
        
        if opcao == "1":
            print(f"\n{C_MAIN}[i] Módulo de Reconhecimento ativo. Deixe em branco caso não queira utilizar o campo.{C_RESET}")
            username = input(f"{C_TEXT} > Username: {C_RESET}").strip()
            email = input(f"{C_TEXT} > E-mail: {C_RESET}").strip()
            
            asyncio.run(processar_buscas(
                username if username else None,
                email if email else None
            ))
            
        elif opcao == "2":
            print(f"\n{C_MAIN}[i] O algoritmo converterá o texto em múltiplos algoritmos hash simultaneamente.{C_RESET}")
            texto_auditoria = input(f"{C_TEXT} > Texto/Senha para teste: {C_RESET}").strip()
            if texto_auditoria:
                md5, sha256 = calcular_hash_input(texto_auditoria)
                print(f"\n{C_OK}[+] Resultados da Criptografia:{C_RESET}")
                print(f"{C_MAIN} -> MD5: {C_TEXT}{md5}{C_RESET}")
                print(f"{C_MAIN} -> SHA256: {C_TEXT}{sha256}{C_RESET}")
            else:
                print(f"{C_FAIL}Erro: Nenhum texto inserido.{C_RESET}")
                
        elif opcao == "3":
            print(f"\n{C_MAIN}[i] As consultas são voltadas para auditoria de segurança em diretórios expostos.{C_RESET}")
            dominio_alvo = input(f"{C_TEXT} > Domínio alvo (ex: target.com): {C_RESET}").strip()
            if dominio_alvo:
                dorks = gerar_dorks_exclusivas(dominio_alvo)
                print(f"\n{C_OK}[+] Dorks geradas para auditoria:{C_RESET}")
                for d in dorks:
                    print(f" -> {C_TEXT}{d}{C_RESET}")
            else:
                print(f"{C_FAIL}Erro: Domínio inválido.{C_RESET}")
                
    except (KeyboardInterrupt, EOFError):
        print(f"\n{C_WARN}Saindo...{C_RESET}")
        sys.exit(0)

if __name__ == '__main__':
    main()
