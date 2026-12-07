#!/usr/bin/env python3
"""
Gera a versão em inglês do site a partir do conteúdo em português e dos campos "English" do painel.

O que ele faz (tudo é regenerado, NÃO edite os arquivos gerados):
  _data/en/...          textos mesclados (inglês quando preenchido, senão português)
  _projetos_en/, _producoes_en/, _noticias_en/   uma cópia em inglês de cada projeto, produção e notícia
  en/...                cópias das páginas fixas (início, projetos, ...) com endereço /en/...
  _data/dicionario.yml  lista de etiquetas (temas, situação, tipos...) com a coluna em inglês; só ACRESCENTA palavras novas

Quem edita: os arquivos em _data/ingles/ (textos) e o bloco "en:" de cada projeto/produção/notícia/membro (pelo painel).
Rodar:  python3 ferramentas/gerar-ingles.py   (o GitHub Actions roda sozinho a cada mudança; precisa de pyyaml)
"""
import copy, os, re, shutil, sys
import yaml

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(RAIZ)
AVISO = "# GERADO AUTOMATICAMENTE por ferramentas/gerar-ingles.py. Não edite aqui: mude o texto original ou o campo em inglês.\n"
mudou = []


def dump(d):
    return yaml.dump(d, allow_unicode=True, sort_keys=False, width=100000, default_flow_style=False)


def escrever(caminho, texto):
    if os.path.exists(caminho) and open(caminho, encoding="utf-8").read() == texto:
        return
    os.makedirs(os.path.dirname(caminho) or ".", exist_ok=True)
    open(caminho, "w", encoding="utf-8").write(texto)
    mudou.append(caminho)


def ler_yaml(caminho, padrao=None):
    if not os.path.exists(caminho):
        return padrao
    d = yaml.safe_load(open(caminho, encoding="utf-8").read())
    return padrao if d is None else d


def ler_doc(caminho):
    s = open(caminho, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", s, re.S)
    if not m:
        return {}, s
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def vazio(v):
    return v is None or (isinstance(v, str) and v.strip() == "") or (isinstance(v, (list, dict)) and len(v) == 0)


def pick(en, pt):
    return pt if vazio(en) else en


def mesclar(pt, en):
    """Junta em profundidade: inglês preenchido vence; vazio mantém o português."""
    if isinstance(pt, dict):
        en = en if isinstance(en, dict) else {}
        return {k: mesclar(v, en.get(k)) for k, v in pt.items()}
    return pick(en, pt)


# ---------------------------------------------------------------- dicionário de etiquetas
PRE = {
    "situacoes": {"Em andamento": "In progress", "Concluído": "Completed", "Em breve": "Coming soon", "Em pausa": "On hold"},
    "temas": {"livro multiformato": "multiformat book", "audiodescrição": "audio description", "leitura fácil": "easy read", "Libras": "Libras (Brazilian Sign Language)", "pesquisa": "research", "livro": "book", "acervo": "archive", "site": "website", "acessibilidade": "accessibility", "web": "web", "tradução": "translation", "legendagem": "subtitling", "formação": "training", "Teste": "Test"},
    "tipos": {"Artigo": "Article", "Capítulo": "Chapter", "TCC": "Undergraduate thesis", "Dissertação": "Master's thesis", "Videolivro": "Video book"},
    "categorias": {"Aviso": "Notice", "Evento": "Event", "Publicação": "Publication"},
    "funcoes": {"Coordenadora do Grupo": "Group Coordinator", "Membro": "Member", "Consultor": "Consultant", "Consultora": "Consultant", "Consultor AD": "AD Consultant", "Consultora em AD": "AD Consultant"},
    "menu": {"Início": "Home", "TrAce": "TrAce", "Sobre nós": "About us", "Membros": "Members", "Acessibilidade": "Accessibility", "Projetos": "Projects", "Produções": "Publications", "Notícias": "News", "Contato": "Contact"},
}


def coletar():
    c = {k: [] for k in PRE}
    def add(k, v):
        if isinstance(v, str) and v.strip() and v not in c[k]:
            c[k].append(v)
    for f in sorted(os.listdir("_projetos")):
        if f.endswith(".md"):
            fm, _ = ler_doc(f"_projetos/{f}")
            add("situacoes", fm.get("situacao"))
            if isinstance(fm.get("ano"), str) and not fm["ano"].isdigit():
                add("situacoes", fm["ano"])
            for t in fm.get("temas") or []:
                add("temas", t)
    for f in sorted(os.listdir("_producoes")):
        if f.endswith(".md"):
            add("tipos", ler_doc(f"_producoes/{f}")[0].get("tipo"))
    for f in sorted(os.listdir("_noticias")):
        if f.endswith(".md"):
            add("categorias", ler_doc(f"_noticias/{f}")[0].get("categoria"))
    for m in ler_yaml("_data/membros.yml", []):
        add("funcoes", m.get("funcao"))
    for i in ler_yaml("_data/navegacao.yml", []):
        add("menu", i.get("titulo"))
        for f in i.get("filhos") or []:
            add("menu", f.get("titulo"))
    return c


def sincronizar_dicionario():
    atual = ler_yaml("_data/dicionario.yml", {}) or {}
    novo = {}
    achadas = coletar()
    for k in PRE:
        itens = [dict(x) for x in (atual.get(k) or []) if isinstance(x, dict) and x.get("pt") and not str(x["pt"]).isdigit()]
        ja = {x["pt"] for x in itens}
        for pt in achadas[k]:
            if pt not in ja:
                itens.append({"pt": pt, "en": PRE[k].get(pt, "")})
        novo[k] = itens
    escrever("_data/dicionario.yml", "# Etiquetas em português e a tradução em inglês. Editável pelo painel. Em branco = aparece em português.\n# Palavras novas são acrescentadas aqui automaticamente.\n" + dump(novo))
    return {k: {x["pt"]: (x.get("en") or x["pt"]) for x in v} for k, v in novo.items()}


DIC = sincronizar_dicionario()


def tr(cat, valor):
    return DIC[cat].get(valor, valor) if isinstance(valor, str) else valor


# ---------------------------------------------------------------- coleções
def front(fm, corpo):
    return "---\n" + AVISO + dump(fm) + "---\n" + corpo.lstrip("\n")


def mapa_titulos(pasta):
    """título em português -> título em inglês"""
    m = {}
    for f in os.listdir(pasta):
        if f.endswith(".md"):
            fm, _ = ler_doc(f"{pasta}/{f}")
            en = fm.get("en") or {}
            m[fm.get("title")] = pick(en.get("title"), fm.get("title"))
    return m


def traduzidos(pasta):
    """títulos (em português) dos itens que já têm título em inglês"""
    t = set()
    for f in os.listdir(pasta):
        if f.endswith(".md"):
            fm, _ = ler_doc(f"{pasta}/{f}")
            if str((fm.get("en") or {}).get("title") or "").strip():
                t.add(fm.get("title"))
    return t


MAP_PROJ = mapa_titulos("_projetos")
MAP_PROD = mapa_titulos("_producoes")
TRAD_PROJ = traduzidos("_projetos")
TRAD_PROD = traduzidos("_producoes")


def mesclar_item(pt, en, campos):
    r = dict(pt)
    for c in campos:
        if c in (en or {}) and not vazio(en[c]):
            r[c] = en[c]
    return r


def gerar_colecao(pasta, saida, tipo):
    if os.path.isdir(saida):
        for f in os.listdir(saida):
            if f.endswith(".md") and not os.path.exists(f"{pasta}/{f}"):
                os.remove(os.path.join(saida, f)); mudou.append(f"{saida}/{f} (apagado)")
    for f in sorted(os.listdir(pasta)):
        if not f.endswith(".md"):
            continue
        fm, corpo = ler_doc(f"{pasta}/{f}")
        fm = copy.deepcopy(fm)
        en = fm.pop("en", None) or {}
        # projeto e produção sem título em inglês = ainda não traduzido: não vai para o site em inglês
        if tipo in ("projeto", "producao") and not str(en.get("title") or "").strip():
            alvo = f"{saida}/{f}"
            if os.path.exists(alvo):
                os.remove(alvo); mudou.append(f"{alvo} (sem tradução, apagado)")
            continue
        fm["title"] = pick(en.get("title"), fm.get("title"))
        fm["lang"] = "en"
        if fm.get("permalink"):
            fm["permalink"] = "/en" + fm["permalink"]
        if tipo == "projeto":
            for bloco in ("cartao", "topo", "ficha", "midia"):
                if isinstance(fm.get(bloco), dict):
                    fm[bloco] = mesclar(fm[bloco], en.get(bloco))
            if isinstance(fm.get("galeria"), list):
                eng = en.get("galeria") or []
                fm["galeria"] = [mesclar_item(g, eng[i] if i < len(eng) else {}, ["imagem", "alt", "legenda"]) for i, g in enumerate(fm["galeria"])]
            if isinstance(fm.get("equipe"), list):
                ene = en.get("equipe") or []
                fm["equipe"] = [mesclar_item(g, ene[i] if i < len(ene) else {}, ["funcao", "alt"]) for i, g in enumerate(fm["equipe"])]
            fm["situacao"] = tr("situacoes", fm.get("situacao"))
            if isinstance(fm.get("ano"), str):
                fm["ano"] = tr("situacoes", fm["ano"])
            if fm.get("temas"):
                fm["temas"] = [tr("temas", t) for t in fm["temas"]]
            for chave in ("par", "guarda_chuva"):
                if fm.get(chave):
                    fm[chave] = MAP_PROJ.get(fm[chave], fm[chave])
        elif tipo == "producao":
            fm["resumo"] = pick(en.get("resumo"), fm.get("resumo"))
            fm["citacao"] = pick(en.get("citacao"), fm.get("citacao"))
            fm["palavras_chave"] = pick(en.get("palavras_chave"), fm.get("palavras_chave"))
            fm["pdf"] = pick(en.get("pdf"), fm.get("pdf"))
            fm["tipo_chave"] = fm.get("tipo")
            fm["tipo"] = tr("tipos", fm.get("tipo"))
            if fm.get("projeto"):
                fm["projeto"] = MAP_PROJ.get(fm["projeto"], fm["projeto"])
        else:  # notícia
            fm["resumo"] = pick(en.get("resumo"), fm.get("resumo"))
            fm["imagem"] = pick(en.get("imagem"), fm.get("imagem"))
            fm["imagem_alt"] = pick(en.get("imagem_alt"), fm.get("imagem_alt"))
            fm["categoria"] = tr("categorias", fm.get("categoria"))
        for k in [k for k, v in fm.items() if v is None]:
            del fm[k]
        escrever(f"{saida}/{f}", front(fm, pick(en.get("texto"), corpo)))


gerar_colecao("_projetos", "_projetos_en", "projeto")
gerar_colecao("_producoes", "_producoes_en", "producao")
gerar_colecao("_noticias", "_noticias_en", "noticia")


# ---------------------------------------------------------------- dados mesclados
def gravar_dado(nome, dados):
    escrever(f"_data/en/{nome}.yml", AVISO + dump(dados))


for f in sorted(os.listdir("_data/textos")):
    if not f.endswith(".yml"):
        continue
    nome = f[:-4]
    pt = ler_yaml(f"_data/textos/{f}", {})
    en = ler_yaml(f"_data/ingles/textos/{f}", {})
    m = mesclar(pt, en)
    if nome == "inicio":
        m["projetos_inicio"] = [MAP_PROJ.get(t, t) for t in (m.get("projetos_inicio") or []) if t in TRAD_PROJ]
        m["producoes_inicio"] = [MAP_PROD.get(t, t) for t in (m.get("producoes_inicio") or []) if t in TRAD_PROD]
    gravar_dado(f"textos/{nome}", m)

gravar_dado("geral", mesclar(ler_yaml("_data/geral.yml", {}), ler_yaml("_data/ingles/geral.yml", {})))


def lista_com_en(nome, campos, extra=None):
    itens = ler_yaml(f"_data/{nome}.yml", [])
    saida = []
    for it in itens:
        it = copy.deepcopy(it)
        en = it.pop("en", None) or {}
        it = mesclar_item(it, en, campos)
        if extra:
            extra(it)
        saida.append(it)
    gravar_dado(nome, saida)


# a função: dicionário primeiro; campo "en.funcao" do membro (se houver) vence
membros_pt = ler_yaml("_data/membros.yml", [])
membros_en = []
for it in membros_pt:
    it = copy.deepcopy(it)
    en = it.pop("en", None) or {}
    it["funcao"] = pick(en.get("funcao"), tr("funcoes", it.get("funcao")))
    it["areas"] = pick(en.get("areas"), it.get("areas"))
    if not vazio(en.get("bio")) or it.get("bio"):
        it["bio"] = pick(en.get("bio"), it.get("bio"))
    membros_en.append(it)
gravar_dado("membros", membros_en)
lista_com_en("carrossel", ["imagem", "alt"])
lista_com_en("galeria_grupo", ["imagem", "alt", "legenda"])


def nav_en():
    saida = []
    for i in ler_yaml("_data/navegacao.yml", []):
        i = copy.deepcopy(i)
        i["titulo"] = tr("menu", i["titulo"])
        i["url"] = "/en" + i["url"]
        i["secao"] = ["/en" + s for s in (i.get("secao") or [])] or None
        for f in i.get("filhos") or []:
            f["titulo"] = tr("menu", f["titulo"]); f["url"] = "/en" + f["url"]
        saida.append({k: v for k, v in i.items() if v is not None})
    return saida


gravar_dado("navegacao", nav_en())

# ---------------------------------------------------------------- páginas fixas
UI_EN = mesclar(ler_yaml("_data/textos/interface.yml", {}), ler_yaml("_data/ingles/textos/interface.yml", {}))
PAGINAS = [  # arquivo, permalink em inglês, chave do título
    ("index.html", "/en/", "inicio"), ("projetos.html", "/en/projetos/", "projetos"), ("producoes.html", "/en/producoes/", "producoes"),
    ("noticias.html", "/en/noticias/", "noticias"), ("membros.html", "/en/membros/", "membros"), ("contato.html", "/en/contato/", "contato"),
    ("busca.html", "/en/busca/", "busca"), ("quem-somos.md", "/en/quem-somos/", "quem_somos"), ("acessibilidade.md", "/en/acessibilidade/", "acessibilidade"), ("404.html", "/en/erro/", "erro"),
]
for arq, perm, chave in PAGINAS:
    fm, corpo = ler_doc(arq)
    fm["lang"] = "en"
    fm["permalink"] = perm
    fm["title"] = UI_EN["paginas"].get(chave) or fm.get("title")
    if arq == "acessibilidade.md":
        ing = "_data/ingles/acessibilidade.md"
        if os.path.exists(ing):
            fme, corpoe = ler_doc(ing)
            if not vazio(fme.get("title")):
                fm["title"] = fme["title"]
            if corpoe.strip():
                corpo = corpoe
    escrever("en/" + arq, front(fm, corpo))
fm, corpo = ler_doc("search.json")
fm["permalink"] = "/en/search.json"; fm["lang"] = "en"
escrever("en/search.json", front(fm, corpo))

print("Gerado. Arquivos novos ou alterados:", len(mudou))
for m in mudou[:60]:
    print("  ", m)
