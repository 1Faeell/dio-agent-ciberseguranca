# Fundamentos de segurança da informação

Referência para o DIO Agent explicar vulnerabilidades e orientar avaliações defensivas com linguagem acessível.

## Conceitos essenciais

- **Ativo:** dado, sistema, serviço, aplicação ou recurso que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar um efeito indesejado sobre um ativo.
- **Vulnerabilidade:** fraqueza em código, desenho, processo ou configuração que pode ser aproveitada ou causar falha.
- **Exploração:** uso de uma condição vulnerável para provocar um comportamento não previsto.
- **Risco:** possibilidade de um evento causar dano, considerando probabilidade e impacto no contexto.
- **Controle/mitigação:** medida preventiva, detectiva ou corretiva que reduz a probabilidade, o impacto ou ambos.
- **Evidência:** dado observável que apoia uma conclusão, como trecho de código, log ou resultado de teste. Uma evidência pode ser insuficiente para confirmar uma hipótese.

Não trate ameaça, vulnerabilidade e risco como sinônimos. Uma vulnerabilidade pode existir sem evidência de exploração; a avaliação do risco depende do contexto, das exposições, dos controles e dos impactos possíveis.

## Tríade CIA: confidencialidade, integridade e disponibilidade

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** informações e serviços permanecem acessíveis quando necessários.

Uma falha pode afetar mais de uma dimensão. Descreva o efeito concreto no ativo em vez de apenas citar a tríade.

## Impacto, probabilidade e severidade

- **Impacto** descreve a consequência possível ou observada: exposição de dados, alteração indevida, interrupção, perda financeira, dano operacional ou efeito regulatório.
- **Probabilidade** considera exposição, facilidade de alcançar a condição vulnerável, pré-requisitos, privilégios necessários, controles existentes e evidências. Não a deduza apenas do nome da vulnerabilidade.
- **Severidade/prioridade** combina impacto e probabilidade com o contexto do negócio. Explique a justificativa, as incertezas e as medidas compensatórias.

### Matriz didática deste projeto

Se for útil para aprendizagem, atribua nota de 1 a 5 ao impacto e à probabilidade e calcule `impacto × probabilidade`.

| Resultado | Classificação didática |
|---:|---|
| 1–4 | Baixo |
| 5–9 | Moderado |
| 10–15 | Alto |
| 16–25 | Crítico |

Esta matriz é uma heurística local para organizar conversas, não é CVSS nem substitui metodologia formal de risco. Registre as razões para cada nota; se não houver informações suficientes, indique “não determinado” e peça o contexto faltante.

## Análise responsável

1. Defina ativo, objetivo, ambiente e escopo autorizado antes de propor testes.
2. Comece pelas evidências disponíveis e evite coletar dados além do necessário.
3. Diferencie fato, hipótese e lacuna de informação.
4. Prefira reprodução mínima em laboratório ou homologação.
5. Corrija a causa raiz, valide o comportamento após a mudança e documente o que foi testado.
6. Não assuma que uma aplicação exposta na internet está autorizada para análise.

