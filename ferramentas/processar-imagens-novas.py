#!/usr/bin/env python3
"""
Processa tudo o que está em imagens-novas/ (usado pelo GitHub Actions, mas também roda no computador):

1. Para cada foto em imagens-novas/<pasta>/<arquivo>, gera os tamanhos WebP e cadastra em _data/imagens.yml
   (o nome da imagem no site vira <pasta>/<nome-do-arquivo-sem-acentos>).
2. Troca, nos arquivos de projetos, produções, notícias e _data, o caminho
   /imagens-novas/<pasta>/<arquivo> pelo nome pronto (<pasta>/<nome>).

Pode rodar várias vezes: o que já foi preparado é pulado.
Uso (na raiz do site):  python3 ferramentas/processar-imagens-novas.py
"""
import os, re, subprocess, sys, unicodedata
import yaml

PASTA = "imagens-novas"
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
LARGURAS = {"membros": "240,400", "projetos": "480,960,1600", "noticias": "480,960,1600",
            "banners": "800,1600", "apoio": "240,480"}
ONDE_TROCAR = ["_projetos", "_producoes", "_noticias", "_data"]

def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "imagem"

def cadastradas():
    c = os.path.join("_data", "imagens.yml")
    return yaml.safe_load(open(c, encoding="utf-8")) or {} if os.path.exists(c) else {}

def main():
    trocas, feitas = {}, []
    for raiz, _, arquivos in os.walk(PASTA):
        for f in sorted(arquivos):
            base, ext = os.path.splitext(f)
            if ext.lower() not in EXTS:
                continue
            caminho = os.path.join(raiz, f).replace(os.sep, "/")
            partes = caminho.split("/")
            grupo = partes[1] if len(partes) > 2 else "outras"
            nome = f"{grupo}/{slug(base)}"
            if nome not in cadastradas():
                r = subprocess.run([sys.executable, "ferramentas/otimizar-imagens.py", caminho, nome,
                                    LARGURAS.get(grupo, "480,960,1600")], capture_output=True, text=True)
                if r.returncode != 0:
                    print(f"ERRO em {caminho}: {r.stderr.strip()}"); continue
                feitas.append(nome)
            trocas[caminho] = nome
    total = 0
    for pasta in ONDE_TROCAR:
        for raiz, _, arquivos in os.walk(pasta):
            for f in arquivos:
                if not f.endswith((".md", ".yml", ".html")):
                    continue
                p = os.path.join(raiz, f)
                s = open(p, encoding="utf-8").read(); novo = s
                for origem, nome in trocas.items():
                    novo = novo.replace("/" + origem, nome).replace(origem, nome)
                if novo != s:
                    open(p, "w", encoding="utf-8").write(novo); total += 1
    print(f"Imagens preparadas: {', '.join(feitas) if feitas else 'nenhuma nova'}. Arquivos atualizados: {total}.")

if __name__ == "__main__":
    main()
