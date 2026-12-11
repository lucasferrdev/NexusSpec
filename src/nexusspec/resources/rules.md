# Regras de implementação

> Criado pelo NexusSpec. As skills **apply** e **verify** leem este arquivo antes de
> implementar ou validar qualquer feature. Ele é do projeto: edite à vontade e acrescente
> regras na seção "Regras do projeto". O `nspec update` não sobrescreve este arquivo.
>
> Guias de apoio para interface: `docs/guidelines/design/ui-design-system.md` (como construir)
> e `docs/guidelines/design/web-interface-guidelines.md` (checklist de revisão).

As regras valem para qualquer feature. Quando uma regra não se aplica à stack ou ao tipo de
projeto (ex: projeto só com API não tem interface), ignore-a e diga isso no relatório final.

## 1. Fluxo completo, não componentes soltos

- Implemente o fluxo da feature de ponta a ponta: páginas, componentes, chamadas HTTP,
  estado da aplicação e rotas/navegação conectados.
- Todo cenário Given/When/Then do `spec.md` que envolve o usuário deve poder ser executado
  **pela interface**, sem chamar a API manualmente.
- Nunca deixe placeholders na interface ("Em construção", "Gerenciamento de X autenticado",
  lorem ipsum, `TODO` visível, dados fixos no lugar da API).
- Componente criado e não usado por nenhuma tela conta como task incompleta.

## 2. Entrypoint e build do frontend

Todo frontend precisa abrir no navegador e gerar build de produção. Para Vite + React:

- `frontend/index.html` com o elemento `<div id="root"></div>` e o script
  `<script type="module" src="/src/main.tsx"></script>`
- `frontend/src/main.tsx` que importa o componente `App` e o monta em `#root`
- `frontend/src/App.tsx` com as rotas/telas reais da aplicação
- `vite.config.ts` válido e scripts `dev`, `build` e `test` no `package.json`
- Os arquivos CSS importados a partir do `main.tsx` ou do `App.tsx`

Em outras stacks, garanta o equivalente: o arquivo de entrada existe, monta a aplicação e
o build de produção funciona.

## 3. Integração frontend ↔ backend

Quando frontend e backend rodam separados:

- Configure CORS no backend permitindo a origem do frontend (em desenvolvimento,
  normalmente `http://localhost:5173`), lida de variável de ambiente, nunca `*` com credenciais.
- Com sessão por cookie: `credentials: true` no CORS do backend e `credentials: "include"`
  em todas as requisições do frontend (ou `withCredentials: true` no axios).
- A URL base da API vem de variável de ambiente (ex: `VITE_API_URL`) com um `.env.example`
  documentado; alternativamente, use o proxy do Vite e documente a escolha.
- Centralize as chamadas HTTP em um módulo de serviço (ex: `frontend/src/services/api.ts`)
  que trata status de erro e devolve mensagens utilizáveis pela interface.
- Teste ao menos uma requisição real do frontend ao backend; nenhuma requisição pode
  ficar bloqueada por CORS.

## 4. Interface visual

Siga `docs/guidelines/design/ui-design-system.md`. O mínimo obrigatório:

- Estilização real em arquivos CSS (ou na ferramenta definida no `architecture.md`, como
  Tailwind ou CSS Modules). Nunca entregue telas com o estilo padrão do navegador.
- Uma identidade visual única para todas as telas: os tokens (cores, tipografia,
  espaçamento, raios, sombras) definidos na seção "Identidade visual" do
  `architecture.md` e implementados uma vez em um arquivo de tokens.
- Estilize todos os estados: formulários, botões (hover, foco, desabilitado, carregando),
  mensagens de erro e sucesso, listas, estados vazios, carregamento e confirmações.
- Responsiva em celular (390px), tablet (768px) e desktop (1440px), sem rolagem horizontal
  em 320px.
- Acessível: contraste de texto de 4.5:1 ou mais, foco visível, `<label>` associado a cada
  campo, navegação completa por teclado e textos claros.

## 5. Fluxos de interação

- Formulários validam no frontend **e** no backend; o erro aparece junto ao campo, dizendo
  o que corrigir.
- Toda ação mostra o resultado na interface: mensagem de sucesso ou de erro, nunca silêncio.
- Ações destrutivas (excluir, remover, cancelar) pedem confirmação; cancelar a confirmação
  mantém tudo como estava.
- Não altere o estado visual antes da confirmação da API (sem atualização otimista), a menos
  que o `design.md` decida o contrário e trate o desfazer em caso de erro.
- Durante requisições, mostre o carregamento e impeça envio duplicado.
- Se o projeto tem autenticação:
  - a tela inicial permite entrar e leva ao cadastro;
  - após cadastro ou login válido, o usuário cai direto na área logada;
  - credenciais inválidas mostram uma mensagem genérica e clara
    ("E-mail ou senha incorretos"), sem dizer qual dos dois está errado;
  - cadastro com e-mail já usado mostra um erro claro;
  - a senha tem validação mínima definida no `spec.md`, aplicada nos dois lados;
  - rotas da área logada redirecionam para o login quando não há sessão.

## 6. Segurança e dados

- Dados de um usuário ficam isolados: toda consulta filtra pelo usuário autenticado no backend.
- Sessão em cookie `HttpOnly` (com `SameSite` e `Secure` em produção); nunca token de sessão
  em `localStorage`.
- Nunca exponha senhas ou hashes em respostas, logs ou mensagens de erro.
- Senhas com hash forte (bcrypt, argon2 ou equivalente da stack).
- Segredos apenas em variáveis de ambiente; nada de credencial no código.

## 7. Testes

- Teste os componentes e funções isoladamente.
- Teste também o **fluxo integrado** principal de cada feature (ex: cadastro → área logada,
  criar → listar → editar → excluir), cobrindo sucesso, validações e erros.
- Teste confirmações e cancelamentos de ações destrutivas.
- Teste os endpoints do backend, incluindo o isolamento de dados entre usuários.
- Teste falhando não é ignorado nem removido para "passar".

## 8. Definição de pronto

Uma task ou feature só está pronta quando todos os itens aplicáveis passam. Use os comandos
da stack (exemplos para Node/TypeScript):

- [ ] Testes: `npm test` (em `backend/` e em `frontend/`)
- [ ] Tipos: `npx tsc --noEmit`
- [ ] Build: `npm run build`
- [ ] Servidores sobem sem erro (`npm run dev` ou equivalente)
- [ ] A URL do frontend responde HTTP 200 (ex: `curl -s -o /dev/null -w "%{http_code}" http://localhost:5173/`)
- [ ] O entrypoint responde HTTP 200 (ex: `http://localhost:5173/src/main.tsx` no Vite)
- [ ] Uma requisição do frontend ao backend funciona, sem erro de CORS
- [ ] Revisão de UI com `docs/guidelines/design/web-interface-guidelines.md` sem pendências

Encerre os servidores iniciados para a verificação ao terminar.

## 9. Relatório final

Ao finalizar, informe:

- Arquivos criados ou modificados
- Testes executados e o resultado
- Resultado do type-check e do build
- Resultado das verificações HTTP e da revisão de UI
- O que não pôde ser verificado e por quê

Corrija os erros antes de dizer que está pronto. Nunca afirme que o frontend funciona se o
entrypoint, o CORS, a integração ou a estilização estão incompletos ou não foram verificados.

## Regras do projeto

<!-- Acrescente aqui regras específicas deste projeto. As skills apply e verify as seguem. -->
