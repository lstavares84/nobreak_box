# versão 1.2 | 2026-12-10 18:25 UTC | calços de PE 30 mm x 120 mm; apoio de EVA 10 mm; painel traseiro do nobreak espelhado conforme o manual
"""
Gera o modelo 3D do case do nobreak NHS NSYS K 3kVA em STEP.

Saídas (pasta cad/):
  - nobreak_case_assembly.step         assembly completo, case fechado
  - nobreak_case_tampa_levantada.step  mesmo assembly com a tampa 300 mm acima (para visualizar o interior)
  - parts/*.step                       cada peça separada

Eixos: X = comprimento L (face 3/frente em X negativo, face 5/traseira em X positivo),
       Y = largura W, Z = altura H (chão em Z = 0). Unidades em mm.

Uso:  python gerar_modelo.py
"""
import datetime
import os

import cadquery as cq

AQUI = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(AQUI, "parts")


def log(msg):
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}")


# ---------------------------------------------------------------- parâmetros
NB_L, NB_W, NB_H = 400, 190, 330      # nobreak (ficha técnica NHS)
PAREDE = 10                           # compensado com laminado TX
PE = 10                               # forro de polietileno expandido
CALCO = 30                            # calços de polietileno expandido de 30 mm
FOLGA = 3                             # folga entre calço e nobreak
APOIO = 10                            # apoio de EVA sob o nobreak (substitui o tapete)
DIV = 6                               # divisória do compartimento do cabo
COMP = 60                             # vão livre do compartimento do cabo
BASE_T = 15                           # espessura da base
RODIZIO_H = 70                        # altura total do rodízio de 2"

IL = CALCO + FOLGA + NB_L + FOLGA + CALCO + DIV + COMP + PE   # 542
IW = NB_W + 2 * (CALCO + FOLGA)                              # 256
IH = APOIO + NB_H + FOLGA + CALCO                            # 373
EL, EW, EH = IL + 2 * PAREDE, IW + 2 * PAREDE, IH + PAREDE  # 562, 276, 383

Z_BASE = RODIZIO_H + BASE_T           # topo da base = 85
XI0, XI1 = -IL / 2, IL / 2            # limites internos em X
YI = IW / 2                           # 128
XE, YE = EL / 2, EW / 2               # 281, 138
Z_TOPO_INT = Z_BASE + IH              # 458

NB_X0 = XI0 + CALCO + FOLGA           # -238
NB_X1 = NB_X0 + NB_L                  # 162
NB_Z0 = Z_BASE + APOIO                # 95
NB_Z1 = NB_Z0 + NB_H                  # 425
DIV_X0 = NB_X1 + FOLGA + CALCO        # 195
COMP_X0 = DIV_X0 + DIV                # 201

# ---------------------------------------------------------------- cores (R, G, B)
COR = {
    "laminado": cq.Color(0.08, 0.08, 0.08),
    "compensado": cq.Color(0.72, 0.58, 0.40),
    "aluminio": cq.Color(0.78, 0.79, 0.82),
    "cromado": cq.Color(0.90, 0.90, 0.93),
    "pe": cq.Color(0.85, 0.85, 0.80),
    "pe_calco": cq.Color(0.55, 0.75, 0.90),
    "eva": cq.Color(0.12, 0.12, 0.12),
    "borracha": cq.Color(0.20, 0.20, 0.20),
    "nobreak": cq.Color(0.30, 0.30, 0.32),
    "display": cq.Color(0.20, 0.55, 0.85),
    "ventoinha": cq.Color(0.45, 0.45, 0.45),
    "cabo": cq.Color(0.05, 0.05, 0.05),
    "plugue": cq.Color(0.95, 0.95, 0.95),
    "roda": cq.Color(0.10, 0.10, 0.10),
    "freio": cq.Color(0.85, 0.15, 0.10),
}


def caixa(x0, x1, y0, y1, z0, z1):
    """Caixa definida pelos limites mínimos e máximos."""
    return (
        cq.Workplane("XY")
        .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
        .translate((x0, y0, z0))
    )


def cilindro(r, h, eixo, centro):
    """Cilindro de raio r e altura h ao longo do eixo 'X', 'Y' ou 'Z', centrado em 'centro'."""
    plano = {"X": "YZ", "Y": "XZ", "Z": "XY"}[eixo]
    c = cq.Workplane(plano).circle(r).extrude(h / 2, both=True)
    return c.translate(centro)


# ---------------------------------------------------------------- calços de PE 30 mm
# Lista única usada pelo modelo 3D e pelo desenho técnico: (nome, (x0, x1, y0, y1, z0, z1)).
CZ0, CZ1 = NB_Z0 + 7, NB_Z1 - 7       # altura dos calços verticais
CALCO_L = 120                         # largura dos calços laterais e das tiras do topo
CALCOS = []
for _sy, _face in ((-1, "face2"), (1, "face4")):          # laterais: 2 por face
    _y0, _y1 = sorted((_sy * YI, _sy * (YI - CALCO)))
    for _xa, _pos in ((NB_X0 + 5, "frente"), (NB_X1 - 5 - CALCO_L, "tras")):
        CALCOS.append((f"Calco_PE30_lateral_{_face}_{_pos}", (_xa, _xa + CALCO_L, _y0, _y1, CZ0, CZ1)))
for _xa, _pos in ((NB_X0 + 10, "frente"), (NB_X1 - 10 - CALCO_L, "tras")):   # topo: 2 tiras
    CALCOS.append((f"Calco_PE30_topo_{_pos}", (_xa, _xa + CALCO_L, -YI, YI, Z_TOPO_INT - CALCO, Z_TOPO_INT)))
for _sy, _lado in ((-1, "esq"), (1, "dir")):               # frente: bordas do painel frontal
    _y0, _y1 = sorted((_sy * 45, _sy * 95))
    CALCOS.append((f"Calco_PE30_frente_{_lado}", (XI0, XI0 + CALCO, _y0, _y1, CZ0, CZ1)))
for _sy, _lado in ((-1, "esq"), (1, "dir")):               # divisória: bordas do painel traseiro
    _y0, _y1 = sorted((_sy * 70, _sy * 95))
    CALCOS.append((f"Calco_PE30_divisoria_{_lado}", (DIV_X0 - CALCO, DIV_X0, _y0, _y1, CZ0, CZ1)))


def calcos():
    return [(nome, caixa(*lim)) for nome, lim in CALCOS]


# ---------------------------------------------------------------- tampa
def tampa():
    pecas = []
    pecas.append(("Tampa_face1_topo", caixa(-XE, XE, -YE, YE, Z_TOPO_INT, Z_TOPO_INT + PAREDE), "laminado"))
    pecas.append(("Tampa_face2_lateral", caixa(-XE, XE, -YE, -YI, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face4_lateral", caixa(-XE, XE, YI, YE, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face3_frente", caixa(-XE, XI0, -YI, YI, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face5_traseira", caixa(XI1, XE, -YI, YI, Z_BASE, Z_TOPO_INT), "laminado"))

    divisoria = caixa(DIV_X0, COMP_X0, -YI, YI, Z_BASE + 3, Z_TOPO_INT)
    lista_calcos = calcos()

    # forro de PE nas faces 1 a 5, recortado onde há calço e divisória
    forros = [
        ("Forro_PE_face1_topo", caixa(XI0, XI1, -YI, YI, Z_TOPO_INT - PE, Z_TOPO_INT)),
        ("Forro_PE_face2", caixa(XI0, XI1, -YI, -YI + PE, Z_BASE, Z_TOPO_INT - PE)),
        ("Forro_PE_face4", caixa(XI0, XI1, YI - PE, YI, Z_BASE, Z_TOPO_INT - PE)),
        ("Forro_PE_face3", caixa(XI0, XI0 + PE, -YI + PE, YI - PE, Z_BASE, Z_TOPO_INT - PE)),
        ("Forro_PE_face5", caixa(XI1 - PE, XI1, -YI + PE, YI - PE, Z_BASE, Z_TOPO_INT - PE)),
    ]
    for nome, forro in forros:
        for _, c in lista_calcos:
            forro = forro.cut(c)
        forro = forro.cut(divisoria)
        pecas.append((nome, forro, "pe"))

    pecas.append(("Divisoria_compartimento_cabo", divisoria, "compensado"))
    for nome, c in lista_calcos:
        pecas.append((nome, c, "pe_calco"))

    # perfil de alumínio macho (borda inferior da tampa)
    anel = caixa(-XE - 1.5, XE + 1.5, -YE - 1.5, YE + 1.5, Z_BASE + 7, Z_BASE + 25).cut(
        caixa(-XE, XE, -YE, YE, Z_BASE, Z_BASE + 30))
    pecas.append(("Perfil_aluminio_macho_tampa", anel, "aluminio"))

    # cantoneiras em L de 25 mm: 4 arestas verticais e 4 arestas do topo
    e, a = 1.5, 25
    for sx in (-1, 1):
        for sy in (-1, 1):
            xa, ya = sx * XE, sy * YE
            z0, z1 = Z_BASE + 25, Z_TOPO_INT + PAREDE - 25
            perna1 = caixa(*sorted((xa, xa + sx * e)), *sorted((ya - sy * (a - e), ya + sy * e)), z0, z1)
            perna2 = caixa(*sorted((xa - sx * (a - e), xa + sx * e)), *sorted((ya, ya + sy * e)), z0, z1)
            pecas.append((f"Cantoneira_vertical_{'f' if sx < 0 else 't'}{'2' if sy < 0 else '4'}",
                          perna1.union(perna2), "aluminio"))
    zt = Z_TOPO_INT + PAREDE
    for sy in (-1, 1):   # arestas do topo ao longo de X
        ya = sy * YE
        x0, x1 = -XE + 25, XE - 25
        p1 = caixa(x0, x1, *sorted((ya - sy * (a - e), ya + sy * e)), zt, zt + e)
        p2 = caixa(x0, x1, *sorted((ya, ya + sy * e)), zt - (a - e), zt + e)
        pecas.append((f"Cantoneira_topo_face{'2' if sy < 0 else '4'}", p1.union(p2), "aluminio"))
    for sx in (-1, 1):   # arestas do topo ao longo de Y
        xa = sx * XE
        y0, y1 = -YE + 25, YE - 25
        p1 = caixa(*sorted((xa - sx * (a - e), xa + sx * e)), y0, y1, zt, zt + e)
        p2 = caixa(*sorted((xa, xa + sx * e)), y0, y1, zt - (a - e), zt + e)
        pecas.append((f"Cantoneira_topo_face{'3' if sx < 0 else '5'}", p1.union(p2), "aluminio"))

    # cantos de metal bola (4 superiores)
    for sx in (-1, 1):
        for sy in (-1, 1):
            bola = cq.Workplane("XY").sphere(20).translate((sx * (XE - 8), sy * (YE - 8), zt - 8))
            bola = bola.cut(caixa(-XE - 1.5, XE + 1.5, -YE - 1.5, YE + 1.5, 0, zt + 1.5))
            pecas.append((f"Canto_bola_sup_{'f' if sx < 0 else 't'}{'2' if sy < 0 else '4'}", bola, "cromado"))

    # 4 fechos borboleta embutidos GR, um por face lateral, na junção tampa/base
    zf = Z_BASE + 5
    for nome, x0, x1, y0, y1, eixo, cx, cy in (
        ("Fecho_borboleta_face3", -XE - 4.5, -XE - 1.5, -35, 35, "X", -XE - 5.5, 0),
        ("Fecho_borboleta_face5", XE + 1.5, XE + 4.5, -35, 35, "X", XE + 5.5, 0),
        ("Fecho_borboleta_face2", -35, 35, -YE - 4.5, -YE - 1.5, "Y", 0, -YE - 5.5),
        ("Fecho_borboleta_face4", -35, 35, YE + 1.5, YE + 4.5, "Y", 0, YE + 5.5),
    ):
        placa = caixa(x0, x1, y0, y1, zf - 15, zf + 35)
        borboleta = cilindro(12, 4, eixo, (cx, cy, zf + 15))
        pecas.append((nome, placa.union(borboleta), "cromado"))

    # 2 alças de metal externas com mola, faces 3 e 5
    za = Z_TOPO_INT - 70
    for sx, face in ((-1, "3"), (1, "5")):
        xa = sx * XE
        placa = caixa(*sorted((xa, xa + sx * 3)), -70, 70, za - 25, za + 25)
        barra = caixa(*sorted((xa + sx * 22, xa + sx * 34)), -55, 55, za - 6, za + 6)
        hastes = [caixa(*sorted((xa + sx * 3, xa + sx * 34)), y0, y0 + 10, za - 6, za + 6) for y0 in (-55, 45)]
        alca = placa.union(barra).union(hastes[0]).union(hastes[1])
        pecas.append((f"Alca_metal_mola_face{face}", alca, "cromado"))
    return pecas


# ---------------------------------------------------------------- base
def rodizio(com_freio):
    placa = caixa(-30, 30, -30, 30, RODIZIO_H - 4, RODIZIO_H)
    giro = cilindro(20, 10, "Z", (0, 0, RODIZIO_H - 9))
    garfo = caixa(-14, 14, -16, 16, 28, RODIZIO_H - 14).cut(caixa(-30, 30, -13, 13, 0, RODIZIO_H - 16))
    roda = cilindro(25, 22, "Y", (0, 0, 25))
    corpo = placa.union(giro).union(garfo)
    partes = [("corpo", corpo, "cromado"), ("roda", roda, "roda")]
    if com_freio:
        partes.append(("freio", caixa(14, 40, -10, 10, 51, 55), "freio"))
    return partes


def base():
    pecas = [("Base_chapa_15mm", caixa(-XE, XE, -YE, YE, RODIZIO_H, Z_BASE), "laminado")]
    anel = caixa(-XE - 1.5, XE + 1.5, -YE - 1.5, YE + 1.5, RODIZIO_H - 2, Z_BASE + 7).cut(
        caixa(-XE, XE, -YE, YE, 0, Z_BASE + 30))
    pecas.append(("Perfil_aluminio_femea_base", anel, "aluminio"))
    pecas.append(("Apoio_EVA_10mm", caixa(NB_X0, NB_X1, -NB_W / 2, NB_W / 2, Z_BASE, Z_BASE + APOIO), "eva"))
    for sx in (-1, 1):
        for sy in (-1, 1):
            bola = cq.Workplane("XY").sphere(20).translate((sx * (XE - 8), sy * (YE - 8), RODIZIO_H + 8))
            bola = bola.cut(caixa(-XE - 1.5, XE + 1.5, -YE - 1.5, YE + 1.5, -2000, 2000))
            pecas.append((f"Canto_bola_inf_{'f' if sx < 0 else 't'}{'2' if sy < 0 else '4'}", bola, "cromado"))
    return pecas


# ---------------------------------------------------------------- referências (nobreak e cabo)
def nobreak():
    corpo = caixa(NB_X0, NB_X1, -NB_W / 2, NB_W / 2, NB_Z0, NB_Z1)
    pecas = [("Nobreak_NSYS_K_3kVA_corpo", corpo, "nobreak")]
    pecas.append(("Nobreak_display", caixa(NB_X0 - 1, NB_X0, -35, 35, NB_Z1 - 90, NB_Z1 - 45), "display"))
    for i, z in enumerate((NB_Z0 + 150, NB_Z0 + 235)):
        pecas.append((f"Nobreak_ventoinha_{i + 1}", cilindro(38, 3, "X", (NB_X1 + 1.5, -45, z)), "ventoinha"))
    for i in range(6):
        z = NB_Z0 + 115 + i * 30
        pecas.append((f"Nobreak_tomada_saida_{i + 1}", caixa(NB_X1, NB_X1 + 4, 25, 55, z, z + 22), "plugue"))
    pecas.append(("Nobreak_entrada_CA", caixa(NB_X1, NB_X1 + 6, 20, 50, NB_Z0 + 30, NB_Z0 + 55), "plugue"))
    return pecas


def cabo():
    xc = COMP_X0 + COMP / 2
    rolo = cq.Workplane("YZ").add(cq.Solid.makeTorus(100, 12, pnt=cq.Vector(0, 0, 0), dir=cq.Vector(1, 0, 0)))
    rolo = rolo.translate((xc, 0, Z_BASE + 185))
    plug_m = caixa(xc - 22, xc + 22, -80, -40, Z_BASE + 5, Z_BASE + 65)
    plug_f = caixa(xc - 20, xc + 20, 40, 80, Z_BASE + 5, Z_BASE + 75)
    return [("Cabo_forca_enrolado", rolo, "cabo"),
            ("Cabo_plugue_macho_NBR14136_20A", plug_m, "plugue"),
            ("Cabo_conector_femea_lado_nobreak", plug_f, "plugue")]


# ---------------------------------------------------------------- montagem
def montar(dz_tampa=0.0):
    raiz = cq.Assembly(name="Case_Nobreak_NSYS_K_3kVA")

    a_tampa = cq.Assembly(name="TAMPA_faces_1_a_5")
    for nome, s, cor in tampa():
        a_tampa.add(s, name=nome, color=COR[cor])
    raiz.add(a_tampa, name="TAMPA_faces_1_a_5", loc=cq.Location(cq.Vector(0, 0, dz_tampa)))

    a_base = cq.Assembly(name="BASE_face_6")
    for nome, s, cor in base():
        a_base.add(s, name=nome, color=COR[cor])
    for sx in (-1, 1):
        for sy in (-1, 1):
            freio = sx < 0   # rodízios com freio na face 3 (frente)
            nome_r = f"Rodizio_2pol_{'com_freio' if freio else 'sem_freio'}_{'f' if sx < 0 else 't'}{'2' if sy < 0 else '4'}"
            a_r = cq.Assembly(name=nome_r)
            for sub, s, cor in rodizio(freio):
                a_r.add(s, name=f"{nome_r}_{sub}", color=COR[cor])
            a_base.add(a_r, name=nome_r, loc=cq.Location(cq.Vector(sx * (XE - 40), sy * (YE - 40), 0)))
    raiz.add(a_base, name="BASE_face_6")

    a_ref = cq.Assembly(name="REFERENCIA_nobreak_e_cabo")
    for nome, s, cor in nobreak() + cabo():
        a_ref.add(s, name=nome, color=COR[cor])
    raiz.add(a_ref, name="REFERENCIA_nobreak_e_cabo")
    return raiz


def exportar_pecas():
    os.makedirs(PARTS, exist_ok=True)
    todas = tampa() + base() + nobreak() + cabo()
    for sub, s, cor in rodizio(True):
        todas.append((f"Rodizio_2pol_com_freio_{sub}", s, cor))
    for sub, s, cor in rodizio(False):
        if sub != "freio":
            todas.append((f"Rodizio_2pol_sem_freio_{sub}", s, cor))
    for nome, s, cor in todas:
        a = cq.Assembly(name=f"{nome}_peca")
        a.add(s, name=nome, color=COR[cor])
        a.export(os.path.join(PARTS, f"{nome}.step"))
    return len(todas)


if __name__ == "__main__":
    log(f"Medidas: interno {IL} x {IW} x {IH} mm | externo tampa {EL} x {EW} x {EH} mm | "
        f"altura total {RODIZIO_H + BASE_T + EH} mm")
    montar().export(os.path.join(AQUI, "nobreak_case_assembly.step"))
    log("nobreak_case_assembly.step gerado")
    montar(dz_tampa=300).export(os.path.join(AQUI, "nobreak_case_tampa_levantada.step"))
    log("nobreak_case_tampa_levantada.step gerado")
    n = exportar_pecas()
    log(f"{n} peças exportadas em parts/")
