"""Penguin.money · ajudantes comuns do conteúdo das missões (usados por gerar_missoes.py e pelos módulos dos atos)."""


def P(pt, en):
    return {"pt": pt, "en": en}


def op(pt, en, ok=False, fb_pt="", fb_en=""):
    o = {"texto": P(pt, en), "ok": ok}
    if fb_pt:
        o["fb"] = P(fb_pt, fb_en)
    return o


def termo(t_pt, t_en, d_pt, d_en, dia_pt="", dia_en="", porto_pt="", porto_en=""):
    tm = {"termo": P(t_pt, t_en), "def": P(d_pt, d_en)}
    if dia_pt:
        tm["dia"] = P(dia_pt, dia_en)
    if porto_pt:
        tm["porto"] = P(porto_pt, porto_en)
    return tm


def item(pt, en, certa, valor=None, fb_pt="", fb_en=""):
    it = {"texto": P(pt, en), "certa": certa}
    if valor is not None:
        it["valor"] = valor
    if fb_pt:
        it["fb"] = P(fb_pt, fb_en)
    return it


def seo(slug, t_pt, t_en, d_pt, d_en):
    return {"slug": slug, "titulo": P(t_pt, t_en), "descricao": P(d_pt, d_en)}
