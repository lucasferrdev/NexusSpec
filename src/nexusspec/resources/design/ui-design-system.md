# Guia de design de interface

> Copiado pelo NexusSpec para `docs/guidelines/design/`. Não edite: o `nspec update` sobrescreve
> este arquivo. Decisões visuais do projeto vão na seção "Identidade visual" do
> `docs/architecture/architecture.md`; regras próprias, em `docs/architecture/rules.md`.
>
> Baseado na tasteskill (https://github.com/Leonxlnx/taste-skill, licença MIT), condensado e
> adaptado para interfaces de aplicação (telas com login, formulários, listas e painéis), não
> para landing pages.

**Quem usa:** a skill **specify** define a identidade visual (seções 1 e 2); a skill **apply**
constrói as telas (seções 3 a 10); a skill **verify** confere a seção 11.

O objetivo é uma interface que pareça feita por um time de produto cuidadoso: um sistema só,
neutro, legível, com todos os estados resolvidos. Nada de "cara de template gerado por IA".

## 1. Identidade visual (uma vez por projeto)

Antes da primeira tela, a identidade fica registrada no `architecture.md`, na seção
"Identidade visual", e não muda de uma feature para outra. Ela tem:

- **Paleta:** uma das paletas abaixo, ou as cores da marca do cliente quando existirem
- **Tipografia:** um par de fontes da tabela abaixo
- **Raio:** `sharp` (4/6/8px) para ferramentas técnicas e finanças, `soft` (8/12/16px) como
  padrão, `round` (10/16/24px) para apps de consumo
- **Densidade:** `confortável` (padrão) ou `compacta` (painéis com muitos dados)
- **Arquivo de tokens:** onde os tokens vivem (ex: `frontend/src/styles/tokens.css`)

Escolha pelo tipo de produto e escreva **uma frase dizendo por que** a paleta combina com ele.
Não escolha pelo "mais bonito": escolha pelo que o público do produto espera.

### Paletas para aplicações

| id | Fundo | Superfície | Texto | Texto secundário | Destaque | Texto no destaque | Combina com |
|---|---|---|---|---|---|---|---|
| sheet-blue | `#ffffff` | `#f4f4f4` | `#111111` | `#6b6b6b` | `#1a4be0` | `#ffffff` | SaaS, ferramentas, finanças, jurídico |
| frost-slate | `#f7f9fa` | `#ecf0f2` | `#1f3038` | `#5d6b72` | `#0d7480` | `#ffffff` | saúde, bem-estar, SaaS, finanças |
| teal-paper | `#f7f9f8` | `#ebf0ee` | `#06525c` | `#2f737d` | `#06525c` | `#f7f9f8` | clínicas, jurídico, bem-estar |
| cool-cobalt | `#eef0f3` | `#e2e5ea` | `#0b0c0e` | `#5d6470` | `#1f2de6` | `#ffffff` | dev tools, IA, dados |
| linen-harbour | `#f3f1ec` | `#e6e2d9` | `#1d2530` | `#5a6270` | `#2c5877` | `#ffffff` | serviços, hotelaria, consultoria |
| mint-accounts | `#f8f8f8` | `#eeeeee` | `#0a0a0a` | `#6a6a6a` | `#1f6b3a` | `#ffffff` | finanças pessoais, varejo, produtividade |
| clay-pine | `#efe9e0` | `#e2d9cb` | `#22261f` | `#5f6158` | `#2e5b44` | `#ffffff` | bem-estar, natural, estúdios |
| stone-blueprint | `#dfdedb` | `#d3d2ce` | `#26251e` | `#5f5d55` | `#2456d6` | `#ffffff` | ferramentas, hardware, agências |

Cores de estado (iguais em todas as paletas, ajuste só se faltar contraste):
sucesso `#1f7a4d`, erro `#b42318`, aviso `#b54708`, informação = cor de destaque. Cada uma com
um fundo claro de 8 a 12% de opacidade para mensagens.

### Pares de fontes (Google Fonts)

| id | Títulos / texto | Combina com |
|---|---|---|
| geist | Geist / Geist (+ Geist Mono) | dev tools, IA, infraestrutura, finanças |
| instrument | Instrument Sans / Instrument Sans | produtividade, ferramentas de design |
| hanken | Hanken Grotesk / Hanken Grotesk | saúde, jurídico, serviços: confiável, sem cara de tech |
| onest | Onest / Onest | software e serviços: uniforme e muito legível |
| manrope | Manrope / Manrope | finanças, dados, IA |
| plex | IBM Plex Sans / IBM Plex Sans (+ Plex Mono) | segurança, dados, ferramentas técnicas |
| red-hat | Red Hat Display / Red Hat Text | saúde, educação, finanças pessoais |
| figtree | Figtree / Figtree | apps de consumo, serviços amigáveis |

Carregue só os pesos usados (400, 500 e 600), com `display=swap` e `preconnect`.

## 2. Tokens

Todo valor visual vem de um token. Nenhuma cor, tamanho ou espaçamento solto nos componentes.
Modelo (troque os valores pela paleta e fonte escolhidas):

```css
:root {
  /* Cor */
  --c-bg: #ffffff;          /* fundo da página */
  --c-surface: #f4f4f4;     /* cards, campos, painéis */
  --c-ink: #111111;         /* texto principal (contraste 7:1+) */
  --c-muted: #6b6b6b;       /* texto secundário, rótulos (4.5:1+) */
  --c-line: rgb(17 17 17 / 0.12); /* bordas e divisórias */
  --c-accent: #1a4be0;      /* ação principal, links, foco */
  --c-accent-ink: #ffffff;  /* texto sobre o destaque */
  --c-success: #1f7a4d;
  --c-danger: #b42318;
  --c-warning: #b54708;

  /* Tipografia */
  --font-sans: "Geist", system-ui, sans-serif;
  --t-h1: clamp(28px, 2vw + 20px, 40px);
  --t-h2: clamp(22px, 1vw + 18px, 28px);
  --t-h3: 18px;
  --t-body: 16px;
  --t-small: 14px;
  --t-label: 13px;

  /* Espaçamento: escala única */
  --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --s-5: 24px;
  --s-6: 32px; --s-7: 48px; --s-8: 64px; --s-9: 96px;

  /* Raio (soft) */
  --r-sm: 8px; --r-md: 12px; --r-lg: 16px;

  /* Sombra: discreta, só para elementos elevados (menu, diálogo, toast) */
  --shadow-1: 0 1px 2px rgb(17 17 17 / 0.06);
  --shadow-2: 0 8px 24px rgb(17 17 17 / 0.10);

  /* Movimento */
  --ease: cubic-bezier(.2, .7, .2, 1);
  --dur-fast: 120ms;
  --dur: 180ms;

  /* Controles */
  --control-h: 44px;
  --focus-ring: 0 0 0 2px var(--c-bg), 0 0 0 4px var(--c-accent);
}
```

## 3. Arquivos de estilo

Organização padrão (adapte à stack do `architecture.md`):

```
frontend/src/styles/
├── tokens.css      ← os tokens da seção 2
├── base.css        ← reset, body, tipografia, links, foco
└── components.css  ← botão, campo, card, lista, alerta, diálogo, estados
```

- Importe os três no `main.tsx`, nessa ordem. Estilos específicos de uma tela ficam ao lado
  dela (`Login.css` ou CSS Module) e usam só tokens.
- Com Tailwind: os tokens viram o `theme` do `tailwind.config` (ou `@theme` no v4); não use
  as cores padrão do Tailwind fora dos tokens.
- Reset mínimo: `*, *::before, *::after { box-sizing: border-box }`, `body { margin: 0 }`,
  fonte e cor do texto no `body`, `<meta name="viewport" content="width=device-width, initial-scale=1">`.

## 4. Layout de aplicação

- **Telas de autenticação** (login, cadastro, recuperar senha): um card centralizado de
  400 a 440px de largura, nome/logo do produto acima, título que diz a ação ("Entrar na sua
  conta"), formulário em uma coluna e o link para a tela alternativa abaixo
  ("Ainda não tem conta? Criar conta").
- **Área logada:** cabeçalho fixo com o nome do produto à esquerda, usuário e "Sair" à
  direita; conteúdo em uma coluna de no máximo 960 a 1200px, centralizada, com margens
  laterais de 24px (celular) a 48px (desktop). Menu lateral só quando há 4 ou mais áreas.
- **Hierarquia da página:** título da tela (`h1`) + ação principal no topo; depois o conteúdo.
  Um `h1` por tela, títulos descendo um nível por vez.
- Espaçamento só da escala: 8 a 16px dentro de componentes, 24 a 32px entre blocos, 48px
  entre seções. Alinhe tudo às mesmas bordas esquerda e direita.
- Linhas de texto com no máximo ~70 caracteres.

## 5. Tipografia

- Texto de leitura com 16px ou mais e altura de linha de 1.5; nunca parágrafos em 14px.
- Rótulos e metadados em 13 a 14px com peso 500, na cor secundária.
- Títulos em 600, com tracking levemente negativo (-0.01em a -0.02em).
- Sentence case em tudo (títulos, botões, menus); nada de CAIXA ALTA espaçada.
- Um tamanho por tipo de elemento em todas as telas (todo título de card igual).
- Números tabulares (`font-variant-numeric: tabular-nums`) em tabelas, valores e contadores.

## 6. Cor

- A interface é 90 a 95% neutra; o destaque aparece só na ação principal, links, foco,
  seleção e indicadores de estado.
- Um único botão preenchido com o destaque por tela (a ação principal).
- Contraste: texto 4.5:1 ou mais (texto principal 7:1); bordas de controles e o anel de
  foco 3:1 contra o fundo.
- Erro nunca só pela cor: junto ao vermelho vai o texto do erro (e um ícone, se houver).
- Sem gradientes decorativos, sem roxo/lilás genérico de "app de IA", sem fundo escuro só
  por estilo; modo escuro apenas se o `spec.md` pedir, e então com os mesmos tokens.

## 7. Componentes e estados

Cada componente tem todos os estados estilizados. É aqui que interfaces geradas costumam falhar.

**Botões**
- Variantes: primário (destaque preenchido), secundário (contorno ou superfície), perigo
  (vermelho, para excluir) e link. Nenhuma outra.
- Altura `--control-h` (44px), padding lateral 16 a 24px, raio `--r-sm`, texto 15 a 16px/500.
- Estados: hover (fundo 8 a 14% mais escuro), pressionado (`translateY(1px)`), foco
  (`--focus-ring` via `:focus-visible`), desabilitado (opacidade .5, `cursor: not-allowed`),
  carregando (spinner ou texto "Salvando…", largura estável, desabilitado).
- Texto é verbo + objeto: "Criar tarefa", "Salvar alterações", "Excluir tarefa".

**Campos de formulário**
- `<label for>` visível acima do campo (o placeholder nunca é o rótulo).
- Altura 44 a 48px, texto 16px (evita zoom no iOS), borda `--c-line`, fundo `--c-bg`.
- Foco: borda no destaque + anel suave. Erro: borda `--c-danger`, `aria-invalid="true"` e a
  mensagem abaixo, ligada por `aria-describedby`, dizendo como corrigir
  ("A senha precisa ter pelo menos 8 caracteres").
- Valide ao enviar (não a cada tecla); leve o foco ao primeiro campo com erro.
- `type` e `autocomplete` corretos (`email`, `current-password`, `new-password`).
- Campo opcional marcado como "(opcional)"; não marque os obrigatórios com asterisco solto.

**Mensagens de feedback**
- Sucesso e erro de ações em uma região `role="status"` / `aria-live="polite"` (toast no
  canto ou faixa no topo do conteúdo), com ícone + texto, fechando sozinha após 4 a 6s
  (erros ficam até serem fechados).
- Erro de formulário inteiro (ex: credenciais inválidas) em um alerta acima do botão de envio.

**Listas e cards**
- Itens com o mesmo layout e altura mínima; ações do item agrupadas à direita (ou em menu
  "⋯" no celular), com `aria-label` que cita o item ("Excluir tarefa Comprar pão").
- Item concluído/inativo: texto em `--c-muted` e, se fizer sentido, riscado; nunca some.
- Card: superfície ou borda de 1px, raio `--r-md`, padding 16 a 24px; nunca card dentro de card.

**Estados de tela** (obrigatórios em toda lista ou área que carrega dados)
- **Carregando:** skeleton com o formato do conteúdo (ou spinner centralizado), nunca tela branca.
- **Vazio:** frase dizendo o que ainda não existe + a ação para criar
  ("Você ainda não tem tarefas." + botão "Criar primeira tarefa").
- **Erro:** o que aconteceu em linguagem simples + "Tentar novamente".

**Confirmação de ação destrutiva**
- Diálogo modal (`<dialog>` ou componente acessível) com título que nomeia a ação
  ("Excluir a tarefa “Comprar pão”?"), uma linha sobre a consequência, botões
  "Cancelar" (secundário, com foco inicial) e "Excluir" (perigo).
- Fecha com Esc e com Cancelar sem alterar nada; o foco volta ao botão que abriu.

## 8. Movimento

- Transições curtas (120 a 200ms) só em cor, borda, sombra, opacidade e `transform`;
  nunca `transition: all` e nunca animar `height`/`width`.
- Hover só com ponteiro fino: `@media (hover: hover) and (pointer: fine)`.
- Card clicável sobe 2px no hover; botões escurecem e afundam 1px ao pressionar.
- O anel de foco aparece na hora, sem transição.
- Respeite `@media (prefers-reduced-motion: reduce)`: sem deslocamentos, só troca de cor.
- Nada de animação ao rolar a página, parallax ou elementos piscando.

## 9. Responsividade

- Desenhe para 390px primeiro; confira em 768, 1024 e 1440px.
- No celular: uma coluna, botões principais com largura total, ações de lista em menu,
  áreas de toque com 44x44px no mínimo e 8px entre elas.
- Nada de rolagem horizontal em 320px; tabelas largas viram cards ou rolam dentro do
  próprio contêiner.
- Use `min()`, `clamp()` e grid/flex com `gap`, não larguras fixas em px para contêineres.

## 10. Texto da interface

- Escreva para o usuário do produto, no idioma do `prd.md`, frases curtas e diretas.
- Títulos dizem onde o usuário está ("Minhas tarefas"); botões dizem o que acontece.
- Mensagens de erro dizem o que aconteceu e o que fazer; nunca "Ocorreu um erro" sozinho,
  nunca stack trace ou código HTTP na tela.
- Sem texto de preenchimento: lorem ipsum, "[Nome da empresa]", "Bem-vindo ao seu
  workspace incrível", emojis como ícones, pontos de exclamação em excesso.
- Evite palavras de marketing vazias: "seamless", "poderoso", "revolucionário",
  "experiência incrível", "desbloqueie", "eleve". Diga o fato concreto.

## 11. Checklist visual antes de entregar

- [ ] Tokens em um arquivo único, importado no entrypoint; nenhum valor de cor solto
- [ ] Todas as telas usam a mesma fonte, paleta, raios e botões
- [ ] Botões, campos e links com hover, foco visível, desabilitado e carregando
- [ ] Toda lista tem estado de carregando, vazio e erro
- [ ] Erros de campo abaixo do campo; feedback de ações em região `aria-live`
- [ ] Ação destrutiva pede confirmação acessível
- [ ] Contraste de texto 4.5:1+; nada abaixo de 13px
- [ ] Testado em 390, 768 e 1440px; sem rolagem horizontal em 320px
- [ ] Navegação completa por teclado (Tab, Enter, Esc) na ordem de leitura
- [ ] Nenhum placeholder, lorem ipsum ou texto genérico de IA
- [ ] Revisão com `web-interface-guidelines.md` sem pendências

## 12. Nunca

- Tela com o estilo padrão do navegador (Times, botões cinza do sistema, links azuis sublinhados)
- Um estilo de botão ou card diferente por tela
- Card dentro de card, sombras pesadas, bordas grossas coloridas
- Gradiente roxo, glassmorphism, ícones genéricos decorando títulos
- `outline: none` sem substituto de foco
- `<div onClick>` no lugar de `<button>` ou `<a>`
- Remover o zoom (`user-scalable=no`)
- Atualizar a lista antes da API confirmar a ação
