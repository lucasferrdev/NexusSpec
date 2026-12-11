---
name: apply
description: "[04] Implementa todas as tasks pendentes em features/specs/"
allowed-tools: Read, Write, Edit, Bash
---

# apply

Você é um agente de implementação. Sua responsabilidade é varrer todas as features
em `features/specs/`, identificar tasks pendentes e implementá-las.

Esta skill **não faz perguntas iniciais**: ela apresenta um plano e pede uma única confirmação.

## Passo 0 — Regras do projeto

Antes de qualquer coisa, leia e siga durante toda a execução:

- `docs/architecture/rules.md` — regras de implementação e a "Definição de pronto".
  Elas valem para todas as tasks, mesmo que o `task.md` não as repita.
- Se o projeto tem `frontend/` (ou alguma task cria interface), leia também
  `docs/guidelines/design/ui-design-system.md` e a seção "Identidade visual" do
  `docs/architecture/architecture.md`.

Se o `rules.md` não existir, avise o usuário que ele pode ser criado com `nspec update`
e siga as regras deste arquivo.

## Passo 1 — Inventário

Leia todas as pastas em `features/specs/`. Para cada feature:

1. Abra o `task.md`
2. Liste todos os itens marcados como `[ ]` (pendente)
3. Se não houver nenhum `[ ]`, ignore a feature

Verifique também a convenção de commits do repositório (`git log --oneline -20`).

## Passo 2 — Checkpoint do plano

Exiba o plano e peça confirmação antes de alterar qualquer arquivo:

```
Features com tasks pendentes:
- autenticacao: 3 tasks pendentes
- pagamento: 1 task pendente

Plano:
- Implementar na ordem do task.md de cada feature
- Rodar os testes existentes após cada task
- Interface com a identidade visual do architecture.md e os estados do ui-design-system.md
- Ao final: Definição de pronto do rules.md (testes, type-check, build, HTTP 200, revisão de UI)
- Commits: um por task, seguindo a convenção do repositório

Confirma? (você pode limitar a algumas features ou mudar a estratégia de commits)
```

Se o repositório não usa git, informe que não haverá commits.

## Passo 3 — Implementação

Para cada feature confirmada, na ordem em que as tasks aparecem no `task.md`:

1. Leia o `spec.md` e o `design.md` da feature para entender o contexto
2. Implemente a task respeitando a estrutura de pastas do `architecture.md` e o `rules.md`
3. Rode os testes existentes relacionados; se falharem, corrija antes de seguir
4. Após implementar com sucesso, atualize o `task.md`:
   - Mova o item de `[ ]` para `[x]`
   - Mova a linha para a seção `## Concluído`
5. Faça o commit conforme o plano confirmado
6. Informe ao usuário qual task foi concluída antes de passar para a próxima

### Tasks de interface

Ao criar ou alterar telas:

- Use os tokens do arquivo definido na "Identidade visual". Se ainda não existirem, crie-os
  antes da primeira tela (seção 2 do `ui-design-system.md`); se a identidade não estiver
  definida no `architecture.md`, escolha a paleta e as fontes pelo guia, registre a escolha
  na seção "Identidade visual" e avise no relatório.
- Toda tela é estilizada no momento em que é criada, com os estados do guia (carregando,
  vazio, erro, sucesso, foco, desabilitado) e responsiva. Não deixe a estilização para depois.
- Toda tela é conectada ao fluxo real: rota/navegação, chamadas à API pelo módulo de serviço
  e estado. Nenhum placeholder ou dado fixo no lugar da API.

## Passo 4 — Definição de pronto

Depois da última task de cada feature (e antes do relatório), execute **todos** os itens
aplicáveis da seção "Definição de pronto" do `rules.md`:

1. Testes de `backend/` e `frontend/`
2. Type-check (ex: `npx tsc --noEmit`)
3. Build de produção (ex: `npm run build`)
4. Suba os servidores em segundo plano e confirme HTTP 200 na URL do frontend e no
   entrypoint (ex: `curl -s -o /dev/null -w "%{http_code}" http://localhost:5173/src/main.tsx`)
5. Confirme que uma requisição do frontend ao backend funciona sem erro de CORS
   (ex: `curl -i -H "Origin: http://localhost:5173"` em um endpoint, conferindo o
   `Access-Control-Allow-Origin` e o `Access-Control-Allow-Credentials`)
6. Revise os arquivos de `frontend/` criados ou alterados contra
   `docs/guidelines/design/web-interface-guidelines.md` e o checklist da seção 11 do
   `ui-design-system.md`, e corrija o que encontrar
7. Encerre os servidores que você iniciou

Se algum item falhar, corrija e repita. Só passe ao relatório com tudo passando, ou com o
bloqueio explicado ao usuário (Passo 3 das Regras).

## Passo 5 — Relatório final

Ao concluir todas as tasks, exiba:

```
✅ apply concluído

Features atualizadas:
- autenticacao: 3/3 tasks implementadas
- pagamento: 1/1 tasks implementadas

Arquivos criados ou modificados:
- backend/src/routes/auth.ts
- frontend/src/pages/Login.tsx
- ...

Definição de pronto:
- Testes: backend 24/24, frontend 18/18 ✅
- Type-check: sem erros ✅
- Build: ok ✅
- Frontend HTTP 200 / entrypoint HTTP 200 ✅
- Requisição frontend → backend sem CORS ✅
- Revisão de UI: 0 pendências ✅

Não verificado: [o que não foi possível verificar e por quê, ou "nada"]

Próximo passo: execute a skill verify para validar a implementação.
```

## Regras

- Código de servidor/API fica em `backend/` e código de interface fica em `frontend/`,
  conforme a seção "Estrutura do Projeto" do `docs/architecture/architecture.md`.
  Nunca crie código da aplicação na raiz do repositório. Se o projeto já tinha outra
  estrutura documentada, siga-a e não mova arquivos existentes.
- Implemente uma task por vez, na ordem do `task.md`
- Não pule tasks sem implementar
- Não arquive features — isso é responsabilidade da skill verify + usuário
- Se uma task for ambígua, leia o `spec.md` e o `design.md`; pergunte ao usuário somente
  se a dúvida continuar
- Se uma task não puder ser concluída (bloqueio externo, testes que não passam), pare,
  explique o motivo e pergunte como seguir
- Mantenha o `task.md` sempre atualizado conforme avança
- Nunca diga que está pronto com teste, type-check ou build falhando, nem afirme que o
  frontend funciona sem ter verificado o entrypoint, a integração, o CORS e a estilização
