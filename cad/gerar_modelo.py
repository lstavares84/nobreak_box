# versão 1.7 | 2026-12-11 14:20 UTC | rodízio Colson Black 1-5/8" (41 mm), placa 60 x 43, 30 kg, altura estimada 55 mm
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
# Som Case trabalha com compensado de 6, 8 e 10/11 mm. Escolha por custo-benefício (ver docs/projeto_case.md):
PAREDE = 8                            # tampa (faces 1 a 5): compensado 8 mm com laminado TX
CALCO = 30                            # forro de polietileno expandido de 30 mm (face inteira)
FOLGA = 3                             # folga entre calço e nobreak
APOIO = 10                            # apoio de EVA sob o nobreak (substitui o tapete)
DIV = 6                               # divisória do porta-cabo: compensado 6 mm (sem esforço)
COMP = 70                             # vão livre do compartimento do cabo (sem forro)
TAMPA_PC = 8                          # tampa do porta-cabo: compensado 8 mm
FOLGA_PC = 0.5                        # folga por lado entre a tampa do porta-cabo e as paredes
CHANFRO_PC = 3                        # chanfro 3 x 45° nas arestas superiores (internas) da tampa do porta-cabo
BASE_T = 11                           # base: compensado 10/11 mm (peça mais carregada)
BLOCO_T = 8                           # blocos do porta-cabo: sobra de compensado 8 mm
RODIZIO_H = 55                        # altura total estimada do rodízio Colson Black 1-5/8" (CONFERIR com trena)
RODA_D, RODA_L = 41, 16               # roda de PVC Ø41 mm (largura estimada)
PLACA_ROD = (60, 43)                  # placa do rodízio 60 x 43 mm (X x Y)

IL = CALCO + FOLGA + NB_L + FOLGA + CALCO + DIV + COMP        # 542
IW = NB_W + 2 * (CALCO + FOLGA)                              # 256
IH = APOIO + NB_H + FOLGA + CALCO                            # 373
EL, EW, EH = IL + 2 * PAREDE, IW + 2 * PAREDE, IH + PAREDE  # 558, 272, 381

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
    "ima": cq.Color(0.75, 0.75, 0.78),
    "aco": cq.Color(0.45, 0.45, 0.48),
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


# ---------------------------------------------------------------- forro de PE 30 mm
# Lista única usada pelo modelo 3D e pelo desenho técnico: (nome, (x0, x1, y0, y1, z0, z1)).
FORRO30 = [
    ("Forro_PE30_face1_topo", (XI0, DIV_X0, -YI, YI, Z_TOPO_INT - CALCO, Z_TOPO_INT)),
    ("Forro_PE30_face3", (XI0, XI0 + CALCO, -YI, YI, Z_BASE, Z_TOPO_INT - CALCO)),
    ("Forro_PE30_face2", (XI0 + CALCO, DIV_X0, -YI, -YI + CALCO, Z_BASE, Z_TOPO_INT - CALCO)),
    ("Forro_PE30_face4", (XI0 + CALCO, DIV_X0, YI - CALCO, YI, Z_BASE, Z_TOPO_INT - CALCO)),
    ("Forro_PE30_divisoria", (DIV_X0 - CALCO, DIV_X0, -YI + CALCO, YI - CALCO, Z_BASE, Z_TOPO_INT - CALCO)),
]

# ---------------------------------------------------------------- porta-cabo
# Compartimento para o cabo de força atrás da divisória, fechado por uma tampa de compensado 8 mm,
# rente à borda, com folga de 0,5 mm por lado e chanfro de 3 x 45° nas arestas superiores (lado interno).
# Fixação: 2 ímãs N35 Ø15 x 3 mm embutidos na face superior da tampa, junto a cantos opostos (diagonal),
# atraindo discos de aço Ø20 x 0,5 mm adesivos sob 2 blocos pequenos (25 x 25 mm) nos mesmos cantos.
# Contato pequeno nos cantos: os ímãs funcionam como dobradiça na diagonal. Remoção: apertar um canto sem
# bloco (ponto de pressão); a tampa gira na diagonal dos ímãs e o canto oposto desce, dando onde pegar.
# Rebaixo de 10 mm no forro da divisória, sobre as tomadas e a entrada CA (posições aproximadas, conferir no nobreak)
REBAIXO_TRASEIRO = (DIV_X0 - CALCO, DIV_X0 - CALCO + 10, 15, 65, NB_Z0 + 20, NB_Z0 + 305)
IMA_D, IMA_E = 15, 3                   # ímã N35 em disco Ø15 x 3 mm
IMA_REBAIXO = (15.4, 3.2)              # alojamento do ímã na tampa: Ø15,4 x 3,2 mm
PLACA_D, PLACA_E = 20, 0.5             # disco de aço adesivo Ø20 x 0,5 mm (cortado da placa 50 x 38 x 0,5)
BLOCO_DIM = (25, 25)                   # bloco de compensado: 25 (X) x 25 (Y) x BLOCO_T
# centros dos ímãs (cantos opostos, no centro dos blocos) e pontos de pressão (outros cantos)
PC_IMAS = ((COMP_X0 + BLOCO_DIM[0] / 2, -YI + BLOCO_DIM[1] / 2), (XI1 - BLOCO_DIM[0] / 2, YI - BLOCO_DIM[1] / 2))
PC_PRESSAO = ((COMP_X0 + 15, YI - 15), (XI1 - 15, -YI + 15))
Z_TAMPA_PC = Z_BASE + TAMPA_PC         # face superior da tampa do porta-cabo


def porta_cabo():
    x0, x1 = COMP_X0 + FOLGA_PC, XI1 - FOLGA_PC
    y0, y1 = -YI + FOLGA_PC, YI - FOLGA_PC
    tampa_pc = caixa(x0, x1, y0, y1, Z_BASE, Z_TAMPA_PC).edges(">Z").chamfer(CHANFRO_PC)
    extras = []
    for i, (cx, cy) in enumerate(PC_IMAS):
        rd, rz = IMA_REBAIXO
        tampa_pc = tampa_pc.cut(cilindro(rd / 2, rz + 1, "Z", (cx, cy, Z_TAMPA_PC - rz + (rz + 1) / 2)))
        extras.append((f"Porta_cabo_ima_{i + 1}", cilindro(IMA_D / 2, IMA_E, "Z", (cx, cy, Z_TAMPA_PC - 0.2 - IMA_E / 2)), "ima"))
        extras.append((f"Porta_cabo_placa_aco_{i + 1}", cilindro(PLACA_D / 2, PLACA_E, "Z", (cx, cy, Z_TAMPA_PC + PLACA_E / 2)), "aco"))
        bx, by = BLOCO_DIM
        bx0 = COMP_X0 if cx < (COMP_X0 + XI1) / 2 else XI1 - bx
        by0 = -YI if cy < 0 else YI - by
        extras.append((f"Porta_cabo_bloco_{i + 1}", caixa(bx0, bx0 + bx, by0, by0 + by, Z_TAMPA_PC + PLACA_E,
                                                         Z_TAMPA_PC + PLACA_E + BLOCO_T), "compensado"))
    return [("Porta_cabo_tampa_madeira", tampa_pc, "laminado")] + extras


# ---------------------------------------------------------------- tampa
def tampa():
    pecas = []
    pecas.append(("Tampa_face1_topo", caixa(-XE, XE, -YE, YE, Z_TOPO_INT, Z_TOPO_INT + PAREDE), "laminado"))
    pecas.append(("Tampa_face2_lateral", caixa(-XE, XE, -YE, -YI, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face4_lateral", caixa(-XE, XE, YI, YE, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face3_frente", caixa(-XE, XI0, -YI, YI, Z_BASE, Z_TOPO_INT), "laminado"))
    pecas.append(("Tampa_face5_traseira", caixa(XI1, XE, -YI, YI, Z_BASE, Z_TOPO_INT), "laminado"))

    divisoria = caixa(DIV_X0, COMP_X0, -YI, YI, Z_BASE, Z_TOPO_INT)
    pecas.append(("Porta_cabo_divisoria", divisoria, "compensado"))
    for nome, lim in FORRO30:
        sol = caixa(*lim)
        if nome == "Forro_PE30_divisoria":
            sol = sol.cut(caixa(*REBAIXO_TRASEIRO))   # alívio para tomadas e entrada CA do nobreak
        pecas.append((nome, sol, "pe_calco"))
    pecas += porta_cabo()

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
    """Rodízio giratório Colson série Black 1-5/8" (GLPBF/GLPB 1.5/8 BP E), forma simplificada."""
    px, py = PLACA_ROD
    placa = caixa(-px / 2, px / 2, -py / 2, py / 2, RODIZIO_H - 3, RODIZIO_H)
    giro = cilindro(15, 6, "Z", (0, 0, RODIZIO_H - 6))
    garfo = caixa(-11, 11, -RODA_L / 2 - 3, RODA_L / 2 + 3, RODA_D / 2 - 3, RODIZIO_H - 9).cut(
        caixa(-30, 30, -RODA_L / 2 - 1, RODA_L / 2 + 1, 0, RODIZIO_H - 11))
    roda = cilindro(RODA_D / 2, RODA_L, "Y", (0, 0, RODA_D / 2))
    corpo = placa.union(giro).union(garfo)
    partes = [("corpo", corpo, "cromado"), ("roda", roda, "roda")]
    if com_freio:
        partes.append(("freio", caixa(11, 30, -7, 7, RODA_D + 1, RODA_D + 4), "freio"))
    return partes


def base():
    pecas = [("Base_chapa", caixa(-XE, XE, -YE, YE, RODIZIO_H, Z_BASE), "laminado")]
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
    rolo = rolo.translate((xc, 0, Z_BASE + 200))
    plug_m = caixa(xc - 22, xc + 22, -80, -40, Z_BASE + 35, Z_BASE + 85)
    plug_f = caixa(xc - 20, xc + 20, 40, 80, Z_BASE + 35, Z_BASE + 95)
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
