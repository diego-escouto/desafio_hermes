# AGENTS.md

Arquivo que o agente le para saber como se comportar e quais skills existem.

## Persona

A persona do agente esta em `agent/persona.md`. Ela inclui um trecho de
seguranca que faz o agente atuar como mentor de ciberseguranca quando o assunto
for AppSec, analise de vulnerabilidade ou avaliacao de ativos.

## Conhecimento

Os arquivos de apoio ficam em `agent/knowledge/`:

- `security-basics.md` - fundamentos de ciberseguranca (vulnerabilidade,
  ameaca, risco, triade CID e boas praticas).

## Skills

| Skill                  | Quando usar                                                                                           |
| ---------------------- | ----------------------------------------------------------------------------------------------------- |
| vulnerability-analysis | Quando o pedido envolver analisar uma vulnerabilidade, revisar codigo em busca de problemas de seguranca, ou avaliar uma configuracao insegura ou um ativo exposto. Conduz a analise avaliando impacto, probabilidade e severidade, cita o MITRE ATT&CK e orienta a correcao. |
| security-testing       | Quando o pedido for testar a seguranca de uma aplicacao, validar se uma correcao resolveu a falha, ou montar um roteiro de testes. Define escopo e autorizacao, planeja a partir de um checklist (OWASP), executa de forma controlada e entrega um relatorio. Apoia-se na vulnerability-analysis para classificar os achados. |
