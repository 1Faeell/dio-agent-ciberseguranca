# 🤖 DIO Agent — Especialização em Cibersegurança

> Uma versão do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializada para ensinar análise e testes de segurança de forma responsável.

O DIO Agent é um agente de IA que acompanha estudantes na jornada de aprendizado. Esta versão preserva a proposta educacional do projeto original e acrescenta duas Skills de cibersegurança: uma orienta testes autorizados, e a outra ajuda a analisar vulnerabilidades e priorizar correções.

O agente não é treinado novamente. A especialização é feita com instruções e conhecimento escritos em Markdown, lidos pelo harness que executa o agente.

---

## ✨ Conceitos básicos

- **Agente de IA:** um sistema que usa contexto, instruções e ferramentas para ajudar a alcançar um objetivo, além de apenas responder perguntas.
- **Harness:** o programa ou ambiente onde o agente roda.
- **Skill:** um guia passo a passo que ensina o agente a realizar uma tarefa específica. O agente deve reconhecer quando usar uma Skill com base nas instruções registradas.

## 🚀 Como executar o DIO Agent

### 1. Instale um harness

Use um harness compatível com `AGENTS.md`, como o Hermes, seguindo a documentação oficial:

| Harness | Documentação |
|---|---|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2. Abra o repositório no harness

Clone o repositório público da sua conta (substitua `SEU-USUARIO` pelo seu nome de usuário do GitHub) e entre na pasta que contém `AGENTS.md`:

```bash
git clone https://github.com/1faeell/dio-agent-ciberseguranca.git
cd dio-agent-ciberseguranca
hermes
```

O comando `hermes` pressupõe que o Hermes já esteja instalado, autenticado e configurado. Execute-o **na raiz do projeto**, onde está o `AGENTS.md`, para que o harness encontre as instruções e as Skills. Se estiver usando outro harness compatível, siga o comando de inicialização da documentação oficial dele.

### 3. Converse com o agente

Descreva o que deseja aprender e forneça o contexto necessário. As Skills devem orientar o agente nos bastidores; o estudante não precisa solicitar o nome de uma Skill explicitamente.

---

## 🧩 Skills do agente

| Skill | Para que serve | Experimente pedir |
|---|---|---|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | “Quero organizar meus estudos para os próximos dois meses.” |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz a resolução de um desafio sem entregar apenas a resposta final | “Travei neste desafio. Me ajuda a entender o próximo passo?” |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com exemplos e analogias | “Não entendi como funciona uma API.” |
| [Pesquisa na web](skills/web-search/SKILL.md) | Busca informações atuais e verificáveis | “Quais são as recomendações atuais para esta tecnologia?” |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub | “O que posso melhorar no meu portfólio?” |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher próximos passos na Carreira AI Builder | “Qual pode ser meu próximo passo para aprender a construir com IA?” |
| [Testes de segurança](skills/security-testing/SKILL.md) | Planeja testes autorizados, define escopo e documenta evidências | “Quero montar um plano de testes para minha API de homologação.” |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Interpreta achados, avalia riscos e orienta correções | “Encontrei uma possível SQL Injection; como avalio e corrijo?” |

---

## 🛡️ Especialização em cibersegurança

### O que foi acrescentado

- **`skills/security-testing/`**: prepara testes de segurança controlados, esclarece autorização e escopo, ajuda a escolher verificações e organizar evidências.
- **`skills/vulnerability-analysis/`**: orienta a análise de possíveis vulnerabilidades, causas, impacto, probabilidade, severidade e correções.
- **`agent/knowledge/security-basics.md`**: fornece conceitos de ameaça, vulnerabilidade, risco, tríade CIA e boas práticas defensivas.
- **`agent/persona.md`**: recebe instruções complementares para o agente atuar como mentor de cibersegurança.
- **`AGENTS.md`**: registra as duas Skills e a base de conhecimento para que o agente saiba quando consultá-las.
- **`lab/`**: contém um exemplo local de SQL Injection, sua versão com consulta parametrizada e testes automatizados.
- **`docs/cenarios-de-teste.md`**: apresenta prompts e critérios para verificar o comportamento das Skills no harness.

### Arquivos criados e alterados

| Arquivo ou pasta | Ação | Finalidade |
|---|---|---|
| `skills/security-testing/SKILL.md` | Criado | Orienta o planejamento e a condução de testes autorizados, a definição de escopo e a documentação das evidências. |
| `skills/security-testing/README.md` | Criado | Explica para pessoas o propósito e o fluxo da Skill de testes. |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Define o roteiro de análise de vulnerabilidades, avaliação de risco e orientação de correções. |
| `skills/vulnerability-analysis/README.md` | Criado | Documenta o objetivo e o fluxo da Skill de análise. |
| `agent/knowledge/security-basics.md` | Criado | Registra conceitos de segurança usados pelo agente. |
| `agent/persona.md` | Alterado | Incorpora orientações para atuar como mentor de cibersegurança, explicar riscos e priorizar práticas responsáveis. |
| `AGENTS.md` | Alterado | Registra as duas Skills, explica quando usar cada uma e aponta para a nova base de conhecimento. |
| `README.md` | Alterado | Documenta a especialização, a execução, as Skills e os testes do projeto. |
| `lab/app.py` | Criado | Demonstra, apenas localmente, uma consulta vulnerável a SQL Injection. |


**Nota de integração:** o pacote de alterações contém `agent/persona-security-snippet.md` como trecho auxiliar. Ao integrar o pacote ao repositório original, incorpore esse conteúdo ao `agent/persona.md` existente; não substitua a persona original pelo trecho. A versão final do repositório deve conter `agent/persona.md` atualizado.

### Como as Skills se complementam

`security-testing` concentra-se em **planejar verificações autorizadas e reunir evidências**. `vulnerability-analysis` concentra-se em **interpretar os achados, avaliar o risco e orientar correções**. Quando necessário, o resultado de uma habilidade alimenta a próxima etapa.

### Melhoria escolhida

A melhoria central é fazer o agente compreender o contexto antes de sugerir ações práticas e apresentar uma análise de risco mais consistente. Quando aplicável, a resposta deve identificar o ativo e o escopo, separar evidências de hipóteses, justificar impacto e probabilidade, explicar a severidade, recomendar uma correção e indicar como validar o resultado.

A avaliação qualitativa é educacional e não substitui metodologias formais, como CVSS. O agente não deve inventar pontuações, resultados de ferramentas ou evidências.


Este projeto é uma especialização educacional do DIO Agent.
