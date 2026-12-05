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

## O que o painel NÃO faz
- **Não prepara imagens.** O site usa imagens otimizadas em vários tamanhos. Prepare a imagem com `ferramentas/otimizar-imagens.py` e, no painel, escreva só o **nome** dela (ex.: `projetos/lindworm-capa`).
- **Não mostra prévia do site.** Para ver o resultado, espere a publicação e recarregue a página.
- **Pode apagar os comentários** (as linhas com `#`) dos arquivos em `_data/` quando você salva por ali. Os textos e as imagens continuam; só os lembretes em comentário somem.
- **O título do projeto é uma chave:** se mudar, mude também o campo "Projeto relacionado" das produções e o campo da versão LLA.
