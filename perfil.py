#!/usr/bin/env python3
"""Perfil de projetos de Luciano47: lista projetos por linguagem e conta.

Uso:
    python3 perfil.py           # demo: lista e conta os projetos
    python3 perfil.py --teste   # roda os testes internos
"""

import sys
from collections import Counter

# Projetos reais publicados no GitHub do Luciano (nome, linguagem)
PROJETOS = [
    ("analisador-logs-seguranca", "Python"),
    ("financas-pessoais", "Python"),
    ("controlador-de-linha-gas", "Python"),
    ("simulador-eletrotecnica", "Python"),
    ("seguran-a-PHP", "PHP"),
    ("vulnerabilidade-php", "PHP"),
    ("php-security-scanner", "PHP"),
    ("prevenir-bypass-automacao", "PHP"),
    ("monitor-integridade-arquivos-cpp", "C++"),
    ("rate-limiter-autenticacao-cpp", "C++"),
    ("sinalizador-conexao-banco-exposto-cpp", "C++"),
    ("html-css", "HTML/CSS"),
]


def agrupar_por_linguagem(projetos=PROJETOS):
    """Retorna dict linguagem -> lista de nomes, em ordem alfabética."""
    grupos = {}
    for nome, linguagem in projetos:
        grupos.setdefault(linguagem, []).append(nome)
    return {ling: sorted(nomes) for ling, nomes in sorted(grupos.items())}


def contar_por_linguagem(projetos=PROJETOS):
    """Retorna Counter com a quantidade de projetos por linguagem."""
    return Counter(linguagem for _, linguagem in projetos)


def linguagem_mais_usada(projetos=PROJETOS):
    contagem = contar_por_linguagem(projetos)
    return contagem.most_common(1)[0] if contagem else (None, 0)


def mostrar_perfil(projetos=PROJETOS):
    print("🐙 Perfil de projetos — Luciano Alves Bucci (github.com/Luciano47)")
    print(f"Total de projetos listados: {len(projetos)}\n")
    for linguagem, nomes in agrupar_por_linguagem(projetos).items():
        print(f"{linguagem} ({len(nomes)}):")
        for nome in nomes:
            print(f"   • {nome}")
    lingua, qtd = linguagem_mais_usada(projetos)
    print(f"\n🏆 Linguagem com mais projetos: {lingua} ({qtd})")


def testar():
    grupos = agrupar_por_linguagem()
    assert sum(len(n) for n in grupos.values()) == len(PROJETOS)
    assert grupos["C++"] == sorted(grupos["C++"]), "nomes devem vir ordenados"
    contagem = contar_por_linguagem()
    assert contagem["Python"] == 4 and contagem["PHP"] == 4 and contagem["C++"] == 3
    lingua, qtd = linguagem_mais_usada()
    assert qtd == 4 and lingua in ("Python", "PHP")
    assert agrupar_por_linguagem([]) == {}
    assert linguagem_mais_usada([]) == (None, 0)
    print("OK - perfil.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        mostrar_perfil()
