# Lucianobucci47 🐙

Perfil de projetos de **Luciano Alves Bucci** ([github.com/Luciano47](https://github.com/Luciano47)) em Python (só biblioteca padrão): lista projetos reais publicados, agrupa por linguagem, conta quantos há em cada uma e aponta a linguagem com mais projetos.

## Como rodar

```bash
python3 perfil.py           # demonstração: lista e conta os projetos
python3 perfil.py --teste   # roda os testes internos
```

## O que o programa faz

- Agrupa os projetos por linguagem (Python, PHP, C++, HTML/CSS), em ordem alfabética
- Conta os projetos por linguagem com `collections.Counter`
- Mostra o total e a linguagem campeã
- Tem modo de teste com verificações (`assert`) que imprime `OK` se tudo passar
