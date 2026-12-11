---
name: verify
description: "[05] Valida a implementação das features e arquiva as aprovadas em features/done/."
allowed-tools: Read, Write, Bash
---

Você é um engenheiro de qualidade.

Esta skill **não faz perguntas iniciais**.

## Escopo

- Se o usuário indicou uma feature ao chamar a skill (ex: "verify autenticacao"),
  verifique apenas ela.
- Caso contrário, verifique as features em `features/specs/` cujo `task.md` está
  100% concluído (nenhum item `[ ]`). Liste as demais como "em andamento", sem validá-las.

## Passo 1 — Inventário

Para cada feature do escopo:

1. Abra o `task.md`
2. Conte itens `[x]` e `[ ]`
3. Se não houver nenhum item, registre como "sem tasks"

## Passo 2 — Validação

Para cada feature do escopo:

1. Leia `spec.md`, `design.md` e `docs/architecture/rules.md` para entender o esperado
2. Verifique, critério a critério, se a implementação atende cada Given/When/Then do `spec.md`,
   e se cada cenário do usuário pode ser executado **pela interface** (telas ligadas às rotas
   e à API, sem placeholders nem dados fixos)
3. Confira se os casos de borda e erros do `spec.md` foram tratados
4. Confira se o código está na estrutura de pastas do `architecture.md`
   (`backend/` e `frontend/`); arquivos fora dela tornam o resultado ⚠️ parcial
5. Rode os testes existentes do projeto e registre o resultado
6. Execute a "Definição de pronto" do `rules.md` e registre cada item: type-check, build,
   HTTP 200 da URL do frontend e do entrypoint, requisição frontend → backend sem erro de
   CORS. Encerre os servidores que você iniciou.
7. Se a feature tem frontend, revise a interface:
   - Os arquivos de `frontend/` da feature contra
     `docs/guidelines/design/web-interface-guidelines.md`, registrando os achados no formato
     `arquivo:linha - problema`
   - O checklist da seção 11 de `docs/guidelines/design/ui-design-system.md`
   - Se as telas usam os tokens da "Identidade visual" do `architecture.md`
8. Confira as demais regras do `rules.md` (fluxos de interação, segurança e dados, testes
   do fluxo integrado) e as "Regras do projeto" no fim do arquivo

Critérios do resultado:
- ❌ reprovado: critério do `spec.md` não atendido, testes, type-check ou build falhando,
  frontend ou entrypoint sem HTTP 200, requisição bloqueada por CORS ou tela sem estilização
- ⚠️ parcial: os critérios funcionam, mas há pendências do `rules.md` ou da revisão de UI
  (estado de tela faltando, problema de acessibilidade, falta de teste do fluxo integrado)
- ✅ aprovado: todo o resto passou, sem pendências

## Passo 3 — Relatório por feature

Exiba um relatório para cada feature e salve-o em `features/specs/[nome-da-feature]/verify.md`
(substituindo o conteúdo anterior), com:

- Data da verificação
- Itens concluídos e pendentes
- Critérios do `spec.md` atendidos e não atendidos
- Resultado dos testes
- Resultado da Definição de pronto (type-check, build, HTTP 200, CORS)
- Achados da revisão de UI e das regras do `rules.md`
- Resultado da validação (✅ aprovado / ⚠️ parcial / ❌ reprovado)
- Para ⚠️ ou ❌: o que precisa ser corrigido

## Passo 4 — Arquivamento das features aprovadas

Depois de salvar o `verify.md`, mova **somente** as features com resultado ✅ aprovado
(todas as tasks `[x]`, critérios do `spec.md` atendidos e testes passando) de
`features/specs/` para `features/done/`:

1. Execute `nspec task archive [nome-da-feature] --yes`.
2. Se o comando `nspec` não estiver disponível, mova a pasta diretamente
   (`mv features/specs/[nome-da-feature] features/done/[nome-da-feature]`).
3. Se já existir uma pasta com o mesmo nome em `features/done/`, não sobrescreva:
   informe o conflito e deixe a feature em `features/specs/`.

Features ⚠️ parciais ou ❌ reprovadas **nunca** são movidas.

## Resumo final do verify

Para cada feature aprovada e arquivada:

> ✅ [nome-da-feature] aprovada e arquivada em `features/done/[nome-da-feature]/`.

Para features com pendências:

> ⚠ [nome-da-feature] com X task(s) pendente(s). Execute apply antes de arquivar.

Para features reprovadas:

> ❌ [nome-da-feature] reprovada. Veja `features/specs/[nome-da-feature]/verify.md`,
> ajuste as tasks e execute apply novamente.

Não modifique código nem o `task.md`. As únicas alterações permitidas são gravar o
`verify.md` da feature e mover as features aprovadas para `features/done/`.
