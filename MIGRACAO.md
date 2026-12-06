# Migração para o repositório definitivo

Este arquivo só existe no repositório de teste (não é publicado no site). **Não copie** `MIGRACAO.md` nem `CLAUDE.md` para o repositório definitivo.

## 1. Referências ao Claude
- **Arquivos:** apague `CLAUDE.md` e tire as linhas `- CLAUDE.md` e `- MIGRACAO.md` da lista `exclude:` do `_config.yml`.
- **Histórico do Git:** neste repositório, 57 commits têm o autor "Claude" e vários têm a linha "Co-Authored-By: Claude". **Não faça merge nem leve a branch.** Copie só os arquivos (sem a pasta `.git`) para o repositório definitivo e faça **um commit seu**. Se usar "Squash and merge" no GitHub, apague as linhas "Co-authored-by" que ele coloca sozinho na mensagem.
- **Nome da branch:** `claude/visual-academico` não aparece no site, só aqui.
- Nenhum arquivo do site (textos, HTML, CSS, JavaScript, painel) cita o Claude. A busca foi feita no repositório inteiro.

## 2. Contatos pessoais
- `_data/geral.yml`: `formulario_url` (é o seu Formspree; crie o do grupo e troque, e confira no Formspree o e-mail que recebe as mensagens) e `contato.email` (e-mail provisório).
- `_data/membros.yml`: cada membro tem e-mail e Lattes próprios (inclusive o seu). Confirme com cada pessoa se pode ser publicado.
- `_data/geral.yml`: `redes.instagram` (confirme se é o do grupo) e `redes.youtube` (vazio).
- `.pages.yml` (linha 2) e `TUTORIAL-GITHUB.md`, `README.md`, `PAINEL-VISUAL.md`: citam `site-trace-teste` e `SEU-USUARIO`; troque pelo nome do repositório definitivo.

## 3. Endereço
- `_config.yml`: `baseurl` (hoje `/site-trace-teste`) e `url` (vazio). Com domínio próprio, `baseurl: ""`.
- Depois do domínio: sitemap e etiquetas de compartilhamento (pedir ao Claude ou a quem mantiver o site).

## 4. Dados de teste para tirar
- Projeto "Elmo" (`_projetos/2026-12-05-elmo.md`), "Projeto Era Uma Vez" (se for só de teste) e as versões de teste do Lindworm e do Livro 2.
- Autora "Elaine Alves Soares" em projetos, produções e membros; produções "placeholder".
- Fotos repetidas nas galerias, PDF e vídeo de teste (`assets/docs/placeholder-projeto.pdf`, código do YouTube de teste).
- Notícias placeholder, carrossel (mesma imagem 3 vezes), logos de apoio vazios, textos Lorem ipsum e a palavra "yeeeeeeeeeeeeeehaw" no resumo do Lindworm.
- Pasta `imagens-novas/` (imagens enviadas pelo painel) e `_data/imagens.yml` (índice das imagens otimizadas).

## 5. Configurações no GitHub do repositório definitivo
1. Settings > Pages: Deploy from a branch > `main` > `/ (root)`.
2. Settings > Actions > General > Workflow permissions: **Read and write** (o processo que prepara as imagens precisa gravar).
3. Pages CMS (app.pagescms.org): entrar com GitHub e abrir o novo repositório.
4. Quem for editar precisa de acesso de escrita ao repositório.

## 6. Conferir depois de publicar
Formulário (envio real), busca, filtros, painel de acessibilidade, janela de e-mail, download de PDF, BibTeX e RIS, e a aba Actions sem erro.
