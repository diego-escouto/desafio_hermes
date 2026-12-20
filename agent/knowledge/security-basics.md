# Fundamentos de Ciberseguranca

Arquivo de conhecimento que o DIO Agent consulta quando atua como mentor de
seguranca. Serve para alinhar o vocabulario e o raciocinio antes de qualquer
analise.

## Conceitos base

### Vulnerabilidade
E uma fraqueza em um sistema, codigo, configuracao ou processo que pode ser
explorada. Exemplos: uma query SQL montada por concatenacao, uma senha padrao
nao trocada, uma porta aberta sem necessidade.

### Ameaca
E o agente ou evento que pode explorar a vulnerabilidade. Exemplos: um atacante
externo, um usuario interno mal intencionado, um malware, ou ate uma falha
acidental de um operador.

### Risco
E a combinacao da **probabilidade** de uma ameaca explorar uma vulnerabilidade
com o **impacto** que isso causaria. De forma simples:

> Risco = Probabilidade x Impacto

Nem toda vulnerabilidade e risco alto. Uma falha grave em um sistema isolado,
sem exposicao, pode ser risco menor que uma falha media em um sistema exposto na
internet.

## Triade CID (Confidencialidade, Integridade, Disponibilidade)

E a base para avaliar o impacto de qualquer problema de seguranca.

- **Confidencialidade:** a informacao so e acessada por quem tem permissao.
  Quebra quando dados vazam (ex.: SQL Injection que lista a tabela de usuarios).
- **Integridade:** a informacao nao e alterada de forma indevida. Quebra quando
  um atacante modifica ou apaga registros.
- **Disponibilidade:** o sistema e a informacao estao acessiveis quando preciso.
  Quebra em um ataque de negacao de servico ou quando um banco e derrubado.

Ao analisar uma falha, pergunte sempre: **qual das tres ela afeta, e quanto?**

## Como classificar (impacto, probabilidade, severidade)

- **Impacto:** o quanto doi se acontecer (Baixo / Medio / Alto / Critico).
  Olhe para a triade CID e para o valor do dado ou do sistema.
- **Probabilidade:** o quao facil e provavel e a exploracao (Baixa / Media /
  Alta). Considere exposicao, autenticacao necessaria e complexidade.
- **Severidade:** a leitura final que combina os dois, para priorizar a correcao.

Como referencia de escala, use a ideia do CVSS: quanto mais exposto, mais facil
de explorar e maior o dano, maior a severidade.

## Boas praticas gerais

- **Nunca confie na entrada do usuario.** Valide e trate todo dado que vem de
  fora (formularios, parametros, cabecalhos, arquivos).
- **Consultas parametrizadas** (prepared statements) contra SQL Injection.
- **Menor privilegio:** cada usuario, servico ou processo so tem o acesso que
  precisa, nada alem.
- **Defesa em profundidade:** varias camadas de protecao, nunca uma so.
- **Senhas com hash forte** (bcrypt, argon2) e com salt, nunca em texto puro.
- **Mantenha tudo atualizado:** sistema, bibliotecas e dependencias.
- **Minimize a superficie de ataque:** feche portas e servicos que nao usa.
- **Registre e monitore:** logs ajudam a detectar e a investigar.

## Referencias uteis

- **OWASP Top 10:** lista dos riscos mais comuns em aplicacoes web. SQL
  Injection entra na categoria de **Injection (A03:2021)**.
- **CWE:** catalogo de tipos de fraqueza. SQL Injection e o **CWE-89**.
- **MITRE ATT&CK:** base de taticas e tecnicas de atacantes reais. Ajuda a
  nomear a tecnica usada em um ataque (ex.: **T1190 - Exploit Public-Facing
  Application**, quando uma aplicacao exposta e explorada).
