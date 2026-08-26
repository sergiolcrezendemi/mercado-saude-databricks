# Mercado de Saúde Suplementar — Scorecard de Atratividade

*Parte da série **Databricks de Ponta a Ponta***

![CI](https://github.com/<seu-usuario>/mercado-saude-databricks/actions/workflows/ci.yml/badge.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Problema de negócio
Uma empresa que atua no setor de saúde suplementar precisa decidir onde investir esforço de entrada ou parceria nos próximos 12 meses — em qual região, com qual perfil de operadora. A decisão não pode se basear em intuição ou em dado desatualizado; precisa de um scorecard vivo, atualizado com dado público oficial.

## Base de dados
- **Portal de Dados Abertos da ANS** (FTP) — https://dadosabertos.ans.gov.br/FTP/PDA/ — beneficiários por operadora, cadastro de operadoras (com CNPJ próprio), sinistralidade ao longo do tempo
- **Página institucional de Dados Abertos da ANS** — https://www.gov.br/ans/pt-br/acesso-a-informacao/perfil-do-setor/dados-abertos-1

## Métrica-alvo
- **Métrica primária:** scorecard cobrindo 100% das operadoras ativas na região de interesse
- **Métrica operacional:** atualização automática em ciclo mensal, sem intervenção manual — testado por pelo menos dois ciclos consecutivos antes de considerar o pipeline validado

## Hipóteses
1. **H1 — Sinistralidade em queda com beneficiários em crescimento:** operadoras que combinam sinistralidade em queda e base de beneficiários em crescimento nos últimos 12 meses representam oportunidade de parceria mais atrativa do que operadoras com sinistralidade alta e estável.
2. **H2 — Densidade de operadoras por região:** regiões com menor densidade de operadoras ativas por habitante representam maior oportunidade de entrada do que regiões já saturadas, independentemente do tamanho absoluto do mercado.

## Perguntas de investigação
1. **Quais operadoras apresentam a combinação mais favorável** de baixa sinistralidade e crescimento de beneficiários nos últimos 12 meses?
2. **Como a sinistralidade evolui ao longo do tempo por região** — existe uma tendência sazonal recorrente ou é uma mudança estrutural que muda a leitura do mercado?
3. **Existe correlação entre porte da operadora** (número de beneficiários) e estabilidade da sinistralidade, ou operadoras grandes e pequenas se comportam de forma parecida?
4. **Quais critérios justificam excluir uma região/operadora** da lista de oportunidades — documentar o racional de exclusão com o mesmo rigor do racional de inclusão, para o scorecard não parecer só uma lista de "melhores", sem mostrar o que foi descartado e por quê

## Modelo
- **Modelo principal:** scorecard de atratividade por scoring ponderado, com justificativa de dado pré-preenchida para cada critério (abordagem já usada no MEZZO LAB) — escolhido porque o objetivo aqui é interpretabilidade e auditabilidade para uma decisão de investimento, não maximizar uma métrica preditiva
- **Componente de série temporal:** análise de tendência de sinistralidade ao longo do tempo, para diferenciar operadoras em melhora real de operadoras com queda pontual

## Arquitetura no Databricks (pipeline ponta a ponta)
1. **Bronze** — ingestão via Autoloader, adaptando o `ans_downloader.py` já existente
2. **Silver** — série temporal de sinistralidade tratada, join com cadastro de operadoras
3. **Gold** — scorecard de atratividade
4. **Consumo** — Unity Catalog como fonte única de verdade entre times; Delta Sharing se precisar compartilhar com parceiros externos
5. **Governança** — linhagem de dado auditável desde o FTP da ANS até o scorecard final

## Limitações assumidas
- Dados da ANS são agregados por operadora, não permitem análise no nível de beneficiário individual
- Sinistralidade divulgada pode divergir de outras publicações do setor, por diferenças de metodologia de consolidação — documentar essa ressalva junto ao scorecard

## Status
Extensão direta do MEZZO LAB já em desenvolvimento interno, adaptado para simulação com dado público da ANS.
