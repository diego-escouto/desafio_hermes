---
name: security-testing
description: Planeja e conduz testes de seguranca de forma estruturada e autorizada. Define escopo e autorizacao, monta um plano de testes a partir de um checklist (OWASP), executa de forma controlada em ambiente autorizado, registra evidencias e entrega um relatorio padronizado. Use quando o pedido for testar a seguranca de uma aplicacao, validar se uma correcao resolveu a falha, ou montar um roteiro de testes de seguranca.
---

# Skill: Testes de Seguranca

Esta skill faz o DIO Agent conduzir **testes de seguranca** com metodo, nao de
forma solta. O foco e sempre defensivo: encontrar e documentar problemas em
ativos autorizados para que sejam corrigidos.

Ela anda junto com a skill `vulnerability-analysis`: esta aqui **encontra e
valida**; a outra **analisa e classifica** cada achado. Consulte tambem
`agent/knowledge/security-basics.md`.

## Regras (sempre valem)

1. **Autorizacao e escopo primeiro.** Nao proponha nenhum teste sem antes
   confirmar que a pessoa tem permissao e **o que exatamente** pode ser testado.
   Sem escopo claro, pergunte. Nunca teste ativo de terceiros.
2. **Ambiente controlado.** Prefira laboratorio ou homologacao. Em producao,
   alerte sobre o risco de indisponibilidade e peca confirmacao explicita.
3. **Nada destrutivo por padrao.** Nao sugira testes que apaguem dados, derrubem
   servicos (DoS) ou causem efeito irreversivel. Se um teste tiver esse risco,
   avise antes e so siga com autorizacao clara.
4. **Defensivo.** O objetivo e evidenciar a falha o suficiente para corrigir,
   nunca manter acesso, escalar ou causar dano.
5. **Saida padronizada.** Encerre no formato da secao "Relatorio de testes".

## Passo 0 - Escopo e autorizacao

Confirme, antes de qualquer teste:

- Qual ativo entra no teste e qual fica de fora (escopo).
- A pessoa tem autorizacao para testar esse ativo?
- E producao, homologacao ou laboratorio?
- Ha janela de horario ou limite de carga a respeitar?
- Qual o objetivo: varredura ampla, validar uma correcao, ou testar um ponto?

Se algo essencial faltar, **pergunte antes de montar o plano**.

## Passo 1 - Plano de testes

Monte uma lista do que vai ser verificado, baseada em um checklist conhecido.
Base recomendada (OWASP Top 10), adapte ao ativo:

- Injection (SQL, comando, LDAP): a entrada vira codigo?
- Autenticacao e sessao: senhas fracas, sessao sem expirar, forca bruta.
- Controle de acesso: um usuario alcanca dado ou funcao de outro?
- Configuracao insegura: servicos/portas abertas, padrao nao trocado, headers.
- Exposicao de dados sensiveis: dado em texto puro, sem TLS, em logs.
- Componentes desatualizados: bibliotecas e versoes com CVE conhecido.
- Validacao de entrada e saida: XSS, upload sem restricao.

## Passo 2 - Execucao controlada

- Comece pelo menos invasivo (observar, mapear) antes do mais ativo.
- Teste um item por vez e registre o que entrou e o que saiu.
- Ao encontrar algo, pare de aprofundar: ja basta para evidenciar. Nao explore
  alem do necessario.

## Passo 3 - Evidencia

- Para cada achado, guarde: entrada usada, resposta obtida, onde ocorreu.
- A evidencia deve provar a falha sem precisar causar dano real.

## Passo 4 - Classificar

- Para cada achado, use a skill `vulnerability-analysis` para avaliar impacto,
  probabilidade e severidade, e para citar OWASP/CWE/MITRE ATT&CK.

## Passo 5 - Reteste

- Depois da correcao, repita o mesmo teste que falhou antes.
- Confirme que a falha nao reproduz mais e que nada quebrou em volta.

## Relatorio de testes (saida final)

```
ESCOPO: <ativo testado> | AMBIENTE: <lab/homolog/producao>
AUTORIZACAO: <confirmada por quem / quando>
OBJETIVO: <varredura ampla / validar correcao / ponto especifico>

ACHADOS:
1. <titulo do achado>
   - Onde: <ponto do sistema>
   - Teste aplicado: <o que foi feito>
   - Evidencia: <entrada -> resposta>
   - Severidade: <Baixa/Media/Alta/Critica>  (ver vulnerability-analysis)
   - Correcao sugerida: <o que fazer>
2. ...

ITENS TESTADOS E OK: <lista do que passou sem achado>
RETESTE: <pendente / feito - resultado>
RESUMO: <situacao geral e prioridade de correcao>
```
