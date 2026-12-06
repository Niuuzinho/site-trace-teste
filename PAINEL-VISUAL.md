# Editar o site por um painel visual (Pages CMS)

O arquivo `.pages.yml` (na raiz do repositório) já está pronto. Ele ensina ao **Pages CMS** quais campos existem em cada projeto, produção, notícia e lista de membros. Assim você edita em formulários, sem abrir código.

## Passo a passo (uma vez só)
1. Abra https://app.pagescms.org e clique em **Sign in with GitHub**.
2. Autorize o Pages CMS a acessar sua conta (ele pede permissão para ler e escrever nos repositórios que você escolher).
3. Escolha o repositório **site-trace-teste** e a branch **main**.
4. Pronto: aparecem no menu lateral Projetos, Produções, Notícias, Membros, Egressos, Carrossel, Galeria e Apoio.

## Como usar no dia a dia
- Clique em uma coleção, escolha o item (ou "Add" para criar um novo), preencha e clique em **Save**.
- Cada salvamento vira um commit no GitHub. Em 1 ou 2 minutos o site publicado se atualiza (veja a aba Actions).
- Para dar acesso a outras pessoas do grupo: no Pages CMS, abra o repositório e use **Collaborators** (convite por e-mail). Elas também precisam ter permissão de escrita no repositório do GitHub.

## Como o painel está organizado
- **Página inicial:** textos do topo e das seções, quais projetos e produções aparecem, slides do carrossel, faixa "Quem faz o TrAce".
- **Sobre o grupo:** Quem somos (foto, texto, galeria) e Membros (textos, pessoas, egressos).
- **Projetos, Produções, Notícias:** os textos da página de lista e a lista de itens (criar, editar, apagar).
- **Contato:** textos da página.
- **Em todas as páginas:** e-mail, redes, rodapé, instituições que apoiam, menu e página de erro.

Listas de escolha (temas, situação, categoria, função): é só marcar. Se faltar uma opção, peça para acrescentar.

Não editável por aqui (precisa de ajuda): o logo e o símbolo do TrAce, as cores e o desenho das páginas, e os textos pequenos de botões e avisos (como "Limpar filtros" ou "Baixar PDF").

## Como enviar imagens
1. No campo de imagem (por exemplo, "Imagem do cartão"), clique para escolher e **envie a foto original** (JPG ou PNG). Ela vai para a pasta `imagens-novas/`.
2. Clique em **Save**.
3. Espere de 1 a 2 minutos. Um processo automático do GitHub (aba **Actions**, "Preparar imagens novas") gera os tamanhos para o site e troca o caminho no campo.
4. Recarregue o site. Se a imagem ainda não apareceu, olhe a aba Actions: se estiver com ✓ verde, é só esperar a publicação terminar.

Dicas: fotos de pessoas funcionam melhor na vertical (4 por 5). Use nomes de arquivo simples; acentos e espaços são ajustados sozinhos. Imagens já usadas antes no site (como `projetos/lindworm-capa`) continuam funcionando, mesmo que o painel não mostre a prévia delas.

## O que o painel NÃO faz
- **Não mostra prévia do site.** Para ver o resultado, espere a publicação e recarregue a página.
- **Pode apagar os comentários** (as linhas com `#`) dos arquivos em `_data/` quando você salva por ali. Os textos e as imagens continuam; só os lembretes em comentário somem.
- **O nome do projeto é uma chave:** se mudar, mude também o campo "Projeto" das produções e o campo da versão LLA.

**Dica:** quase todo campo do painel tem, embaixo do nome, uma frase dizendo **onde aquele texto ou imagem aparece no site** (por exemplo "aparece só nos cartões" ou "aparece na ficha da página"). Ao criar um campo novo em `.pages.yml`, mantenha esse costume.
