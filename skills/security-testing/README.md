# security-testing

Skill que faz o DIO Agent **planejar e conduzir testes de seguranca** com
metodo, sempre de forma autorizada e defensiva.

## O que ela faz

1. Define escopo e confirma autorizacao antes de qualquer teste.
2. Monta um plano a partir de um checklist conhecido (OWASP Top 10).
3. Executa de forma controlada, do menos ao mais invasivo.
4. Registra evidencia de cada achado.
5. Classifica cada achado (apoiada na skill `vulnerability-analysis`).
6. Faz o reteste apos a correcao e entrega um relatorio padronizado.

## Por que ela e assim

Teste de seguranca sem metodo vira bagunca e pode causar dano. O `SKILL.md` e um
roteiro com regras firmes: autorizacao e escopo primeiro, ambiente controlado,
nada destrutivo por padrao e um relatorio padronizado para comparar execucoes.

## Relacao com as outras skills

- `security-testing` (esta) **encontra e valida** as falhas.
- `vulnerability-analysis` **analisa e classifica** cada achado (impacto,
  probabilidade, severidade, OWASP/CWE/MITRE ATT&CK).

Elas se complementam: a de testes chama a de analise na hora de classificar.

## Quando o agente usa

- Testar a seguranca de uma aplicacao ou ambiente autorizado.
- Validar se uma correcao realmente resolveu a falha (reteste).
- Montar um roteiro de testes de seguranca.

## Arquivos

- `SKILL.md` - o roteiro que o agente segue.
- `README.md` - este arquivo, a explicacao para pessoas.

## Como testar

Com o Hermes rodando na pasta do projeto, peca algo como:

> "Monte um plano de testes de seguranca para esta aplicacao de login."

O agente deve primeiro perguntar o escopo e a autorizacao, depois propor o plano
baseado no checklist, e so entao conduzir os testes, encerrando no formato do
relatorio.
