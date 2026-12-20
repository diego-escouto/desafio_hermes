# Desafio DIO - Mentor de Ciberseguranca com o DIO Agent

Especializacao do DIO Agent (rodando no Hermes) para atuar como **mentor de
ciberseguranca**. Em vez de responder direto, o agente entende o contexto,
avalia impacto, probabilidade e severidade, e orienta a correcao. Nenhum modelo
e treinado: o agente aprende pelo que esta escrito nos arquivos.

## O que foi adicionado

- `skills/vulnerability-analysis/` - a skill nova (`SKILL.md` com o roteiro que o
  agente segue e `README.md` que a explica para pessoas).
- `skills/security-testing/` - skill de evolucao: planeja e conduz testes de
  seguranca de forma autorizada, e faz o reteste de uma correcao.
- `agent/knowledge/security-basics.md` - conhecimento com vulnerabilidade,
  ameaca, risco, a triade CID e boas praticas.
- `agent/persona.md` - trecho de seguranca na persona.
- `AGENTS.md` - linha na tabela de skills, para o agente saber quando usar.
- `app.py` - codigo vulneravel (SQL Injection) para teste.
- `app_corrigido.py` - versao segura, com consulta parametrizada.

## Estrutura

```
desafio_hemes/
├── AGENTS.md
├── README.md
├── app.py                 # versao vulneravel (SQL Injection)
├── app_corrigido.py       # versao segura (consulta parametrizada)
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
└── skills/
    ├── vulnerability-analysis/
    │   ├── SKILL.md
    │   └── README.md
    └── security-testing/
        ├── SKILL.md
        └── README.md
```

## Como reproduzir o caminho da Expert

> Importante: abra o terminal **na pasta deste projeto** antes de rodar o
> `hermes`. Aberto em outro lugar, ele nao encontra estes arquivos.

1. **Ambiente.** Instale o Hermes pela documentacao do repositorio base
   (`digitalinnovationone/dio-agent`) e baixe o DIO Agent (git clone ou ZIP).
2. **Testar com codigo vulneravel.** Peca ao agente, como especialista em AppSec:
   *"Analise o arquivo app.py."* Ele deve encontrar o SQL Injection, explicar a
   exploracao, citar a tecnica do MITRE ATT&CK e recomendar a correcao.
3. **Corrigir e validar.** Use `app_corrigido.py` (consulta parametrizada) e peca
   uma nova varredura, para confirmar que o SQL Injection foi mitigado.
4. **Conversar com o agente.** Descreva um cenario (ex.: um servidor Ubuntu de
   laboratorio exposto na internet) e confira se ele **pergunta o contexto**
   antes de sugerir qualquer comando.

## A falha de exemplo (SQL Injection)

Em `app.py`, o login monta a query concatenando a entrada do usuario:

```python
query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Digitando o usuario `admin' --` (sem senha), a query vira:

```sql
SELECT * FROM usuarios WHERE usuario = 'admin' --' AND senha = ''
```

O `--` comenta o resto, e o atacante entra como `admin` sem saber a senha.

**Correcao** (em `app_corrigido.py`): consulta parametrizada, onde a entrada vira
parametro (`?`) e nunca codigo SQL.

| Item         | Classificacao                               |
| ------------ | ------------------------------------------- |
| Categoria    | OWASP A03:2021 - Injection / CWE-89         |
| MITRE ATT&CK | T1190 - Exploit Public-Facing Application   |
| Impacto      | Alto (quebra Confidencialidade e Integridade) |
| Severidade   | Critica (se exposto na internet)            |

## Rodar os exemplos (opcional, so Python)

```bash
python app.py            # tente o usuario:  admin' --  (sem senha)
python app_corrigido.py  # a mesma entrada nao funciona mais
```
