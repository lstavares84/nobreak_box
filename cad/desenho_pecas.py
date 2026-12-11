# versão 1.4 | 2026-12-11 14:25 UTC | rodízio Colson Black 41 mm (placa 60 x 43)
"""
Gera cad/desenho_pecas.pdf a partir da geometria de gerar_modelo.py.

Conteúdo (A3 paisagem, 1º diedro, mm):
  DP-00  Índice e árvore do produto
  SC-00  Conjunto geral (explodido)
  SC-01  Subconjunto tampa
  SC-02  Subconjunto porta-cabo
  SC-03  Subconjunto base
  P-01 a P-12  Peças fabricadas (3 vistas com linhas ocultas + isométrica)
  C-01   Itens comprados e cortes

As vistas usam a remoção de linhas ocultas do OpenCascade (HLR): visíveis em traço contínuo,
ocultas em tracejado.

Uso:  python desenho_pecas.py
"""
import datetime
import math
import os

import cadquery as cq
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt  # noqa: E402
from OCP.HLRAlgo import HLRAlgo_Projector  # noqa: E402
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape  # noqa: E402

import gerar_modelo as g  # noqa: E402
from desenho_tecnico import ESTILO, Vista, corte  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(AQUI, "desenho_pecas.pdf")
DATA = "2026-12-11"
REV = "1.1"


def log(msg):
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}")


# ---------------------------------------------------------------- projeções (HLR)
VISTAS = {
    "F": ((0, -1, 0), (1, 0, 0)),      # frontal: observador em -Y (face 2)
    "S": ((0, 0, 1), (1, 0, 0)),       # superior
    "L": ((-1, 0, 0), (0, -1, 0)),     # lateral esquerda: observador em -X (face 3)
    "ISO": ((-1, -1, 1), (1, -1, 0)),  # isométrica (frente, face 2 e topo)
    "ISO_T": ((1, -1, 1), (1, 1, 0)),  # isométrica pela traseira (face 5, face 2 e topo)
}


def _norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def eixos(vista):
    z, x = (_norm(v) for v in VISTAS[vista])
    y = (z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0])
    return x, y


def projetar_ponto(p, vista):
    x, y = eixos(vista)
    return (sum(a * b for a, b in zip(p, x)), sum(a * b for a, b in zip(p, y)))


def _polilinhas(comp):
    out = []
    if comp is None or comp.IsNull():
        return out
    for e in cq.Shape.cast(comp).Edges():
        n = 2 if e.geomType() == "LINE" else 28
        out.append([(p.x, p.y) for p in (e.positionAt(i / (n - 1)) for i in range(n))])
    return out


def hlr(shapes, vista):
    comp = cq.Compound.makeCompound([s for s in shapes])
    algo = HLRBRep_Algo()
    algo.Add(comp.wrapped)
    z, x = VISTAS[vista]
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*z), gp_Dir(*x))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    vis = _polilinhas(h.VCompound()) + _polilinhas(h.OutLineVCompound())
    oc = _polilinhas(h.HCompound()) + _polilinhas(h.OutLineHCompound())
    return vis, oc


def limites(linhas):
    us = [p[0] for l in linhas for p in l]
    vs = [p[1] for l in linhas for p in l]
    return min(us), max(us), min(vs), max(vs)


def desenhar(v, vis, oc, ocultas=True, lw=0.7):
    if ocultas:
        for l in oc:
            v.ax.plot([v.P(*p)[0] for p in l], [v.P(*p)[1] for p in l], color="#666666", lw=0.35, ls=(0, (3, 2)),
                      zorder=1)
    for l in vis:
        v.ax.plot([v.P(*p)[0] for p in l], [v.P(*p)[1] for p in l], color="black", lw=lw, solid_capstyle="round",
                  zorder=2)


# ---------------------------------------------------------------- folha
class Folha:
    def __init__(self, pdf, codigo, titulo, numero, total, escala):
        self.pdf = pdf
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, 420)
        self.ax.set_ylim(0, 297)
        self.ax.set_aspect("equal")
        self.ax.axis("off")
        a = self.ax
        a.add_patch(Rectangle((10, 10), 400, 277, fill=False, lw=1.2))
        x0, y0, w, h = 250, 10, 160, 38
        a.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=1.0))
        for yy in (y0 + 26, y0 + 18, y0 + 9):
            a.plot([x0, x0 + w], [yy, yy], color="black", lw=0.5)
        for xx in (x0 + 80, x0 + 120):
            a.plot([xx, xx], [y0, y0 + 18], color="black", lw=0.5)
        a.plot([x0 + 125, x0 + 125], [y0 + 26, y0 + 38], color="black", lw=0.5)
        a.text(x0 + 3, y0 + 31, "CASE PARA NOBREAK NHS NSYS K 3kVA", fontsize=8.5, weight="bold", va="center")
        a.text(x0 + 128, y0 + 31, codigo, fontsize=10, weight="bold", va="center")
        a.text(x0 + 3, y0 + 22, titulo, fontsize=8, va="center")
        a.text(x0 + 3, y0 + 13.5, f"Escala {escala} | mm | 1º diedro", fontsize=6.5, va="center")
        a.text(x0 + 83, y0 + 13.5, f"Data {DATA}", fontsize=6.5, va="center")
        a.text(x0 + 123, y0 + 13.5, f"Folha {numero}/{total}", fontsize=6.5, va="center")
        a.text(x0 + 3, y0 + 4.5, "Desenho: criação original (Claude). Medidas a conferir.", fontsize=6, va="center")
        a.text(x0 + 83, y0 + 4.5, f"Revisão {REV}", fontsize=6.5, va="center")
        a.text(x0 + 123, y0 + 4.5, "desenho_pecas.pdf", fontsize=6, va="center")

    def texto(self, x, y, t, **kw):
        estilo = dict(fontsize=6.5, va="top")
        estilo.update(kw)
        self.ax.text(x, y, t, **estilo)

    def notas(self, linhas, x=14, y=50):
        for i, linha in enumerate(linhas):
            self.ax.text(x, y - i * 4, linha, fontsize=6.3, va="top", weight="bold" if i == 0 else "normal")

    def tabela(self, x, y, colunas, cabecalho, linhas, tam=6.2, passo=4.4, largura=None):
        for j, h in enumerate(cabecalho):
            self.ax.text(x + colunas[j], y, h, fontsize=tam + 0.3, weight="bold", va="bottom")
        larg = largura or (colunas[-1] + 50)
        self.ax.plot([x, x + larg], [y - 1.2, y - 1.2], color="black", lw=0.5)
        for i, l in enumerate(linhas):
            yy = y - 1.2 - (i + 1) * passo
            for j, v in enumerate(l):
                self.ax.text(x + colunas[j], yy + 1.2, str(v), fontsize=tam, va="bottom")
            self.ax.plot([x, x + larg], [yy, yy], color="#bbbbbb", lw=0.3)

    def salvar(self):
        self.pdf.savefig(self.fig)
        plt.close(self.fig)


class V(Vista):
    """Vista com origem livre, ligada aos eixos da folha."""

    def __init__(self, folha, ox, oy, s):
        self.f, self.ax, self.ox, self.oy, self.s = folha, folha.ax, ox, oy, s


# ---------------------------------------------------------------- geometria do modelo
def _val(w):
    return w.val() if hasattr(w, "val") else w


TAMPA = {n: _val(s) for n, s, _ in g.tampa()}
BASE = {n: _val(s) for n, s, _ in g.base()}
NOBREAK = [_val(s) for _, s, _ in g.nobreak()]
CABO = [_val(s) for _, s, _ in g.cabo()]


def rodizios():
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            loc = cq.Vector(sx * (g.XE - 40), sy * (g.YE - 40), 0)
            out.append([_val(s).translate(loc) for _, s, _ in g.rodizio(sx < 0)])
    return out


def dm(shape):
    bb = shape.BoundingBox()
    return f"{bb.xlen:g} x {bb.ylen:g} x {bb.zlen:g}"


def selecionar(dic, prefixos):
    return [s for n, s in dic.items() if n.startswith(prefixos)]


# ---------------------------------------------------------------- balões
def baloes(folha, v, itens, cx_papel, x_esq, x_dir, y_min, y_max):
    """itens: lista de (numero, ponto_papel). Distribui balões em duas colunas laterais."""
    esq = sorted([i for i in itens if i[1][0] < cx_papel], key=lambda i: -i[1][1])
    dir_ = sorted([i for i in itens if i[1][0] >= cx_papel], key=lambda i: -i[1][1])
    for coluna, xb in ((esq, x_esq), (dir_, x_dir)):
        n = len(coluna)
        if not n:
            continue
        passo = min(11, (y_max - y_min) / max(n, 1))
        y0 = (y_max + y_min) / 2 + passo * (n - 1) / 2
        for k, (num, (px, py)) in enumerate(coluna):
            yb = y0 - k * passo
            folha.ax.plot([xb, px], [yb, py], color="#333333", lw=0.4)
            folha.ax.plot([px], [py], marker="o", ms=1.6, color="#333333")
            folha.ax.add_patch(Circle((xb, yb), 3.6, fc="white", ec="black", lw=0.6, zorder=5))
            folha.ax.text(xb, yb, str(num), fontsize=6.5, ha="center", va="center", zorder=6, weight="bold")


def iso_em_caixa(folha, shapes, caixa_papel, ocultas=False, lw=0.55, iso="ISO"):
    """Desenha a isométrica de 'shapes' ajustada à caixa (x0, y0, x1, y1). Retorna a vista."""
    vis, oc = hlr(shapes, iso)
    u0, u1, v0, v1 = limites(vis)
    x0, y0, x1, y1 = caixa_papel
    s = min((x1 - x0) / (u1 - u0), (y1 - y0) / (v1 - v0))
    ox = (x0 + x1) / 2 - (u0 + u1) / 2 * s
    oy = (y0 + y1) / 2 - (v0 + v1) / 2 * s
    v = V(folha, ox, oy, s)
    v.iso = iso
    desenhar(v, vis, oc, ocultas=ocultas, lw=lw)
    return v


def ancora(v, shapes):
    """Ponto de chamada: centro da primeira peça do grupo."""
    c = shapes[0].Center()
    return v.P(*projetar_ponto((c.x, c.y, c.z), v.iso))


def folha_subconjunto(pdf, num, total, codigo, titulo, montado, grupos, lista, notas, titulo_esq="MONTADO",
                      titulo_dir="VISTA EXPLODIDA", itens_montado=(), iso="ISO"):
    """montado: shapes da vista montada; grupos: lista de (item, shapes, deslocamento) para a explodida;
    itens_montado: lista de (item, shapes) com balão na vista montada."""
    f = Folha(pdf, codigo, titulo, num, total, "sem escala (isométricas)")
    f.ax.text(105, 280, titulo_esq, fontsize=8, weight="bold", ha="center")
    f.ax.text(300, 280, titulo_dir, fontsize=8, weight="bold", ha="center")
    vm = iso_em_caixa(f, montado, (40, 150, 175, 272), iso=iso)
    baloes(f, vm, [(i, ancora(vm, sh)) for i, sh in itens_montado], 107, 22, 192, 150, 272)
    expl = []
    for item, shapes, d in grupos:
        expl.append((item, [s.translate(cq.Vector(*d)) for s in shapes]))
    ve = iso_em_caixa(f, [s for _, sh in expl for s in sh], (222, 120, 382, 272), iso=iso)
    baloes(f, ve, [(i, ancora(ve, sh)) for i, sh in expl], 302, 210, 398, 120, 272)
    f.ax.text(14, 140, "LISTA DE MATERIAIS", fontsize=8, weight="bold")
    f.tabela(14, 133, (0, 10, 32, 112, 170), ("Item", "Qtd", "Código / descrição", "Material", "Medidas (mm)"),
             lista, largura=225)
    f.notas(notas, x=14, y=133 - 4.4 * (len(lista) + 2))
    f.salvar()


# ---------------------------------------------------------------- folha de peça
ESCALAS = [(1, "1:1"), (0.5, "1:2"), (0.4, "1:2,5"), (0.25, "1:4"), (0.2, "1:5"), (0.1, "1:10")]


def folha_peca(pdf, num, total, codigo, nome, material, qtd, subconj, shape, notas, extra=None):
    bb = shape.BoundingBox()
    loc = shape.translate(cq.Vector(-bb.xmin, -bb.ymin, -bb.zmin))
    Lx, Ly, Lz = bb.xlen, bb.ylen, bb.zlen
    gap = 30
    s, esc = ESCALAS[-1]
    for sc, nome_esc in ESCALAS:
        if 32 + (Lx + Ly) * sc + gap + 28 <= 300 and (Lz + Ly) * sc + gap + 30 <= 205:
            s, esc = sc, nome_esc
            break
    f = Folha(pdf, codigo, nome, num, total, esc)
    x0, topo = 32, 268
    vF = V(f, x0, topo - Lz * s, s)
    vS = V(f, x0, topo - Lz * s - gap - Ly * s, s)
    vL = V(f, x0 + Lx * s + gap + Ly * s, topo - Lz * s, s)
    for chave, v in (("F", vF), ("S", vS), ("L", vL)):
        vis, oc = hlr([loc], chave)
        desenhar(v, vis, oc)
    vF.cota_h(0, Lx, 0, -7)
    vF.cota_v(0, Lz, Lx, 7)
    vS.cota_v(0, Ly, Lx, 7)
    vL.cota_h(-Ly, 0, 0, -7)
    for v, rot, (u, w) in ((vF, "VISTA FRONTAL", (Lx / 2, Lz)), (vS, "VISTA SUPERIOR", (Lx / 2, Ly)),
                           (vL, "VISTA LATERAL ESQUERDA", (-Ly / 2, Lz))):
        x, y = v.P(u, w)
        f.ax.text(x, y + 4, rot, fontsize=6.5, ha="center", weight="bold")
    if extra:
        extra({"F": vF, "S": vS, "L": vL}, (bb.xmin, bb.ymin, bb.zmin), (Lx, Ly, Lz))
    # isométrica
    f.ax.text(358, 280, "ISOMÉTRICA (sem escala)", fontsize=6.5, ha="center", weight="bold")
    iso_em_caixa(f, [loc], (315, 170, 402, 272), ocultas=False, lw=0.6)
    # dados da peça
    f.ax.text(312, 160, "DADOS DA PEÇA", fontsize=7.5, weight="bold")
    dados = [("Código", codigo), ("Denominação", nome), ("Material", material), ("Quantidade", qtd),
             ("Subconjunto", subconj), ("Dimensões brutas", f"{Lx:g} x {Ly:g} x {Lz:g} (X x Y x Z)"),
             ("Escala das vistas", esc)]
    for i, (k, val) in enumerate(dados):
        f.ax.text(312, 152 - i * 5.2, k, fontsize=6.3, weight="bold")
        f.ax.text(340, 152 - i * 5.2, val, fontsize=6.3)
    f.notas(["NOTAS"] + notas + ["Linhas tracejadas: arestas ocultas. Tolerância geral ±1 mm (madeira) e ±2 mm (espumas)."], x=14, y=50)
    f.salvar()


# ---------------------------------------------------------------- cotas extras por peça
def extra_extremidade(V_, off, L):
    vF = V_["F"]
    za = g.Z_TOPO_INT - 70 - off[2]
    vF.ax.plot(*zip(vF.P(L[0] / 2 - 8, za), vF.P(L[0] / 2 + 8, za)), color="#c0392b", lw=0.5)
    vF.cota_v(0, za, L[0], 17, texto=f"{za:g} (eixo da alça)")


def extra_forro_divisoria(V_, off, L):
    vL = V_["L"]
    r = g.REBAIXO_TRASEIRO
    y0l, y1l = r[2] - off[1], r[3] - off[1]
    z0l, z1l = r[4] - off[2], r[5] - off[2]
    vL.cadeia_h([-L[1], -y1l, -y0l, 0], 0, -15)
    vL.cadeia_v([0, z0l, z1l, L[2]], 0, 15)
    x, y = vL.P(-(y0l + y1l) / 2, (z0l + z1l) / 2)
    vL.ax.text(x, y, "rebaixo\n10 mm prof.", fontsize=5.5, ha="center", va="center", rotation=90)


def extra_tampa_pc(V_, off, L):
    """Rebaixos dos ímãs, pontos de pressão e detalhe ampliado da folga e do chanfro (em destaque)."""
    VERM = "#c0392b"
    vS = V_["S"]
    rx = ry = g.IMA_REBAIXO[0]
    (ax_, ay_), (bx_, by_) = [(cx - off[0], cy - off[1]) for cx, cy in g.PC_IMAS]
    vS.cadeia_h([0, ax_ - rx / 2, ax_ + rx / 2, L[0]], 0, -15)
    vS.cadeia_h([0, bx_ - rx / 2, bx_ + rx / 2, L[0]], L[1], 14)
    vS.cadeia_v([0, ay_ - ry / 2, ay_ + ry / 2, by_ - ry / 2, by_ + ry / 2, L[1]], 0, -8)
    for px, py in g.PC_PRESSAO:
        x, y = vS.P(px - off[0], py - off[1])
        vS.ax.plot([x - 3, x + 3], [y - 3, y + 3], color=VERM, lw=1.0)
        vS.ax.plot([x - 3, x + 3], [y + 3, y - 3], color=VERM, lw=1.0)
    x, y = vS.P(g.PC_PRESSAO[0][0] - off[0], g.PC_PRESSAO[0][1] - off[1])
    vS.ax.annotate("X = ponto de pressão", (x, y), (x + 30, y + 6), fontsize=6, color=VERM,
                   arrowprops=dict(arrowstyle="-", lw=0.4, color=VERM))
    x, y = vS.P(ax_, ay_)
    vS.ax.annotate("2 rebaixos Ø15,4 x 3,2\npara ímã Ø15 x 3", (x, y), (x + 30, y - 18), fontsize=6,
                   arrowprops=dict(arrowstyle="-", lw=0.4))
    # detalhe ampliado 8:1 (seção no meio da tampa), com parede e base de referência
    f = vS.f
    axd = f.fig.add_axes([150 / 420, 70 / 297, 112 / 420, 120 / 297])
    axd.set_xlim(-12, 2)
    axd.set_ylim(-3, g.TAMPA_PC + 4)
    axd.set_aspect("equal")
    axd.axis("off")
    vd = V(f, 0, 0, 1)
    vd.ax = axd
    loc = TAMPA["Porta_cabo_tampa_madeira"].translate(cq.Vector(-off[0], -off[1], -off[2]))
    xsec = (ax_ + rx / 2 + L[0] - g.CHANFRO_PC) / 2   # plano fora dos rebaixos dos ímãs
    corte(vd, [("Porta_cabo_tampa", loc, None)], "X", xsec, "Y", "Z", sinal_u=-1)
    fol = g.FOLGA_PC
    vd.ret(fol, fol + 11, -3, g.TAMPA_PC + 4, ls="--", lw=0.8, ec="#555555")
    vd.ret(-12, fol + 11, -3, 0, ls=":", lw=0.6, ec="#555555")
    vd.cota_h(0, fol, 4, -1.0, texto="0,5", tam=7)
    vd.cota_h(-g.CHANFRO_PC, 0, g.TAMPA_PC - g.CHANFRO_PC, -0.8, texto="3", tam=7)
    vd.cota_v(g.TAMPA_PC - g.CHANFRO_PC, g.TAMPA_PC, -g.CHANFRO_PC, -2.5, texto="3", tam=7)
    caixa_txt = dict(boxstyle="round,pad=0.3", fc="white", ec=VERM, lw=0.8)
    vd.ax.annotate("FOLGA 0,5 mm\npor lado", vd.P(fol / 2, g.TAMPA_PC / 2), vd.P(1.2, g.TAMPA_PC + 2.5), fontsize=7, color=VERM,
                   weight="bold", ha="center", bbox=caixa_txt,
                   arrowprops=dict(arrowstyle="-|>", lw=0.8, color=VERM, mutation_scale=8))
    vd.ax.annotate("CHANFRO 3 x 45°", vd.P(-1.5, g.TAMPA_PC - 1.5), vd.P(-7, g.TAMPA_PC + 2.8), fontsize=7, color=VERM, weight="bold",
                   ha="center", bbox=caixa_txt, arrowprops=dict(arrowstyle="-|>", lw=0.8, color=VERM, mutation_scale=8))
    vd.texto(-7, g.TAMPA_PC / 2 - 1, "tampa do\nporta-cabo", fontsize=6, bbox=dict(fc="white", ec="none", pad=1))
    vd.texto(1.2, 1.5, "parede\n(ref.)", fontsize=5.5, color="#555555")
    vd.texto(-7, -1.6, "base (referência)", fontsize=5.5, color="#555555")
    f.ax.add_patch(Rectangle((147, 67), 118, 126, fill=False, ec=VERM, lw=1.4))
    f.ax.text(206, 196, "DETALHE (8:1), SEÇÃO FORA DOS ÍMÃS: FOLGA E CHANFRO EM DESTAQUE", fontsize=7.5, weight="bold", ha="center", color=VERM)


def extra_base(V_, off, L):
    vS = V_["S"]
    for x in (40, L[0] - 40):
        for y in (40, L[1] - 40):
            px, py = vS.P(x, y)
            vS.ax.plot([px - 2.5, px + 2.5], [py, py], color="#c0392b", lw=0.5)
            vS.ax.plot([px, px], [py - 2.5, py + 2.5], color="#c0392b", lw=0.5)
            prx, pry = g.PLACA_ROD
            vS.ax.add_patch(Rectangle((px - prx / 2 * vS.s, py - pry / 2 * vS.s), prx * vS.s, pry * vS.s, fill=False,
                                      ls="--", lw=0.4, ec="#c0392b"))
    vS.cadeia_h([0, 40, L[0] - 40, L[0]], 0, -7)
    vS.cadeia_v([0, 40, L[1] - 40, L[1]], L[0], 17)
    ax0 = g.NB_X0 - off[0]
    vS.ax.add_patch(Rectangle(vS.P(ax0, L[1] / 2 - g.NB_W / 2), g.NB_L * vS.s, g.NB_W * vS.s, fill=False, ls=":",
                              lw=0.5, ec="#2c3e50"))
    vS.cota_h(0, ax0, L[1], 6, texto=f"{ax0:g}")


# ---------------------------------------------------------------- montagem do caderno
def main():
    lista_pecas = [
        ("P-01", "Painel do topo (face 1)", "Compensado 8 mm + laminado TX preto", "1", "SC-01",
         TAMPA["Tampa_face1_topo"], ["Laminado na face externa. Cantos e cantoneiras conforme SC-01."], None),
        ("P-02", "Painel lateral (faces 2 e 4)", "Compensado 8 mm + laminado TX preto", "2", "SC-01",
         TAMPA["Tampa_face2_lateral"], ["Painéis das faces 2 e 4 iguais. Laminado na face externa."], None),
        ("P-03", "Painel de extremidade (faces 3 e 5)", "Compensado 8 mm + laminado TX preto", "2", "SC-01",
         TAMPA["Tampa_face3_frente"], ["Montado entre os painéis laterais.",
                                       "Furação da alça e do fecho conforme as peças compradas (C-01)."],
         extra_extremidade),
        ("P-04", "Forro do topo", "Polietileno expandido 30 mm", "1", "SC-01",
         TAMPA["Forro_PE30_face1_topo"], ["Colado no painel P-01 com adesivo de contato."], None),
        ("P-05", "Forro da frente", "Polietileno expandido 30 mm", "1", "SC-01",
         TAMPA["Forro_PE30_face3"], ["Colado no painel P-03 (face 3)."], None),
        ("P-06", "Forro lateral", "Polietileno expandido 30 mm", "2", "SC-01",
         TAMPA["Forro_PE30_face2"], ["Colado nos painéis P-02 (faces 2 e 4), da face 3 até a divisória."], None),
        ("P-07", "Forro da divisória", "Polietileno expandido 30 mm", "1", "SC-01",
         TAMPA["Forro_PE30_divisoria"], ["Rebaixo de 10 mm sobre as tomadas e a entrada CA do nobreak:",
                                         "posição aproximada, conferir no aparelho antes de cortar."],
         extra_forro_divisoria),
        ("P-08", "Divisória do porta-cabo", "Compensado 6 mm", "1", "SC-02",
         TAMPA["Porta_cabo_divisoria"], ["Fixada entre os painéis P-02, paralela ao painel P-03 da face 5."], None),
        ("P-09", "Bloco do porta-cabo", "Compensado 8 mm (sobra)", "2", "SC-02",
         TAMPA["Porta_cabo_bloco_1"], ["Colado no canto do porta-cabo, sobre a tampa, nos cantos dos ímãs.",
                                       "Disco de aço Ø20 x 0,5 mm adesivo, centrado na face inferior (C-01).",
                                       "Também é o batente que deixa a tampa rente à borda."], None),
        ("P-10", "Tampa do porta-cabo", "Compensado 8 mm + laminado TX preto", "1", "SC-02",
         TAMPA["Porta_cabo_tampa_madeira"],
         ["Folga de 0,5 mm por lado já descontada (vão 256 x 70; tampa 255 x 69).",
          "Chanfro 3 x 45° nas arestas superiores (lado interno). Laminado na face inferior (externa).",
          "Ímãs N35 Ø15 x 3 colados com epóxi nos rebaixos, junto a cantos opostos.",
          "X: pontos de pressão para retirar a tampa (cantos sem bloco)."], extra_tampa_pc),
        ("P-11", "Chapa da base (face 6)", "Compensado 10/11 mm + laminado TX preto", "1", "SC-03",
         BASE["Base_chapa"], ["Cruzes: centro dos rodízios. Furação conforme a placa do rodízio comprado.",
                                   "Pontilhado: posição do apoio P-12."], extra_base),
        ("P-12", "Apoio do nobreak", "EVA 10 mm", "1", "SC-03",
         BASE["Apoio_EVA_10mm"], ["Colado na chapa P-11 conforme cota da folha P-11."], None),
    ]
    total = 1 + 4 + len(lista_pecas) + 1
    with PdfPages(PDF) as pdf:
        n = 1
        # ---------------- DP-00 índice
        f = Folha(pdf, "DP-00", "Índice e árvore do produto", n, total, "—")
        f.ax.text(14, 278, "ÍNDICE DE DESENHOS", fontsize=9, weight="bold")
        idx = [("DP-00", "Índice e árvore do produto", "1")]
        idx += [("SC-00", "Conjunto geral", "2"), ("SC-01", "Subconjunto tampa", "3"),
                ("SC-02", "Subconjunto porta-cabo", "4"), ("SC-03", "Subconjunto base", "5")]
        idx += [(c, nm, str(6 + i)) for i, (c, nm, *_r) in enumerate(lista_pecas)]
        idx += [("C-01", "Itens comprados e cortes", str(total))]
        f.tabela(14, 270, (0, 22, 110), ("Código", "Desenho", "Folha"), idx, largura=125)
        f.ax.text(160, 278, "ÁRVORE DO PRODUTO", fontsize=9, weight="bold")
        arvore = [
            "SC-00  Conjunto geral: case para nobreak NHS NSYS K 3kVA",
            "   ├─ SC-01  Tampa (faces 1 a 5)",
            "   │     ├─ P-01  Painel do topo",
            "   │     ├─ P-02  Painel lateral (2x)",
            "   │     ├─ P-03  Painel de extremidade (2x)",
            "   │     ├─ P-04 a P-07  Forros de PE 30 mm",
            "   │     ├─ SC-02  Porta-cabo",
            "   │     │     ├─ P-08  Divisória",
            "   │     │     ├─ P-09  Bloco (2x)",
            "   │     │     ├─ P-10  Tampa do porta-cabo (compensado 8 mm)",
            "   │     │     └─ C-01  Ímãs Ø15 x 3 e discos de aço",
            "   │     └─ C-01  Perfil macho, cantoneiras, cantos, fechos, alças",
            "   ├─ SC-03  Base (face 6)",
            "   │     ├─ P-11  Chapa da base",
            "   │     ├─ P-12  Apoio do nobreak (EVA 10 mm)",
            "   │     └─ C-01  Perfil fêmea, cantos, rodízios, parafusos",
            "   └─ Referências (não fornecidas): nobreak e cabo de força",
        ]
        for i, l in enumerate(arvore):
            f.ax.text(160, 270 - i * 5, l, fontsize=7, va="top", family="DejaVu Sans Mono")
        f.notas(["NOTAS",
                 "1. Este caderno complementa o desenho técnico do conjunto (desenho_tecnico.pdf).",
                 "2. Geometria gerada de cad/gerar_modelo.py; arquivos STEP de cada peça em cad/parts/.",
                 "3. Medidas do nobreak: ficha técnica NHS 92.O1.K03310 (190 x 400 x 330 mm). Conferir no aparelho."],
                y=60)
        f.salvar()
        n += 1

        # ---------------- SC-00 conjunto geral
        tampa_all = list(TAMPA.values())
        base_all = list(BASE.values()) + [s for r in rodizios() for s in r]
        folha_subconjunto(
            pdf, n, total, "SC-00", "Conjunto geral", tampa_all + base_all + NOBREAK,
            [(1, tampa_all + CABO, (0, 0, 360)), (2, base_all, (0, 0, 0)), (3, NOBREAK, (0, 0, 0))],
            [(1, 1, "SC-01 Tampa (inclui SC-02 porta-cabo)", "ver SC-01", f"{g.EL:g} x {g.EW:g} x {g.EH:g}"),
             (2, 1, "SC-03 Base", "ver SC-03", f"{g.EL:g} x {g.EW:g} x {g.Z_BASE:g} (com rodízios)"),
             (3, "ref.", "Nobreak NHS NSYS K 3kVA (não fornecido)", "—", "190 x 400 x 330")],
            ["NOTAS", f"1. Altura total fechado: {g.Z_BASE + g.EH:g} mm. Peso estimado com o nobreak: cerca de 35 kg.",
             "2. A tampa encaixa na base pelo perfil macho/fêmea e trava com 4 fechos borboleta.",
             "3. Nunca ligar o nobreak com a tampa colocada."],
            itens_montado=[(1, tampa_all), (2, base_all)])
        n += 1

        # ---------------- SC-01 tampa
        T = TAMPA
        pc = selecionar(T, ("Porta_cabo",))
        explod = [
            (1, [T["Tampa_face1_topo"]], (0, 0, 260)),
            (2, [T["Tampa_face2_lateral"]], (0, -230, 0)),
            (2, [T["Tampa_face4_lateral"]], (0, 230, 0)),
            (3, [T["Tampa_face3_frente"]], (-230, 0, 0)),
            (3, [T["Tampa_face5_traseira"]], (260, 0, 0)),
            (4, [T["Forro_PE30_face1_topo"]], (0, 0, 140)),
            (5, [T["Forro_PE30_face3"]], (-120, 0, 0)),
            (6, [T["Forro_PE30_face2"]], (0, -120, 0)),
            (6, [T["Forro_PE30_face4"]], (0, 120, 0)),
            (7, [T["Forro_PE30_divisoria"]], (40, 0, 0)),
            (8, pc, (150, 0, -60)),
        ]
        ferr = [(9, selecionar(T, ("Perfil_aluminio_macho",))), (10, selecionar(T, ("Cantoneira",))),
                (11, selecionar(T, ("Canto_bola_sup",))), (12, selecionar(T, ("Fecho",))), (13, selecionar(T, ("Alca",)))]
        folha_subconjunto(
            pdf, n, total, "SC-01", "Subconjunto tampa", list(T.values()), explod,
            [(1, 1, "P-01 Painel do topo", "Compensado 8 + laminado", dm(T["Tampa_face1_topo"])),
             (2, 2, "P-02 Painel lateral", "Compensado 8 + laminado", dm(T["Tampa_face2_lateral"])),
             (3, 2, "P-03 Painel de extremidade", "Compensado 8 + laminado", dm(T["Tampa_face3_frente"])),
             (4, 1, "P-04 Forro do topo", "PE expandido 30", dm(T["Forro_PE30_face1_topo"])),
             (5, 1, "P-05 Forro da frente", "PE expandido 30", dm(T["Forro_PE30_face3"])),
             (6, 2, "P-06 Forro lateral", "PE expandido 30", dm(T["Forro_PE30_face2"])),
             (7, 1, "P-07 Forro da divisória", "PE expandido 30", dm(T["Forro_PE30_divisoria"])),
             (8, 1, "SC-02 Porta-cabo", "ver SC-02", "ver SC-02"),
             (9, 1, "C-01 Perfil macho de fechamento", "Alumínio", f"perímetro {2 * (g.EL + g.EW):g}"),
             (10, 8, "C-01 Cantoneira em L 25 mm", "Alumínio", "ver C-01"),
             (11, 4, "C-01 Canto bola superior", "Metal cromado", "—"),
             (12, 4, "C-01 Fecho borboleta embutido GR", "Metal cromado", "1 por face lateral"),
             (13, 2, "C-01 Alça de metal com mola", "Metal cromado", "faces 3 e 5")],
            ["NOTAS", "1. Vista explodida sem ferragens; ferragens indicadas na vista montada.",
             "2. Forros colados com adesivo de contato; folga de 3 mm até o nobreak."],
            itens_montado=ferr)
        n += 1

        # ---------------- SC-02 porta-cabo
        div = [T["Porta_cabo_divisoria"]]
        blocos = selecionar(T, ("Porta_cabo_bloco",))
        placas = selecionar(T, ("Porta_cabo_placa",))
        tpc = [T["Porta_cabo_tampa_madeira"]]
        imas = selecionar(T, ("Porta_cabo_ima",))
        montado_pc = div + blocos + placas + tpc + imas
        folha_subconjunto(
            pdf, n, total, "SC-02", "Subconjunto porta-cabo", montado_pc,
            [(1, div, (0, 0, 0)), (2, blocos, (0, 0, 70)), (5, placas, (0, 0, 40)), (3, tpc, (0, 0, -90)),
             (4, imas, (0, 0, -60))],
            [(1, 1, "P-08 Divisória", "Compensado 6", dm(div[0])),
             (2, 2, "P-09 Bloco do porta-cabo", "Compensado 8", dm(blocos[0])),
             (3, 1, "P-10 Tampa do porta-cabo (folga 0,5; chanfro 3x45°)", "Compensado 8 + laminado", dm(tpc[0])),
             (4, 2, "C-01 Ímã de neodímio N35 em disco (na tampa)", "NdFeB N35", "Ø15 x 3"),
             (5, 2, "C-01 Disco de aço adesivo (sob os blocos)", "Aço + 3M 300LSE", "Ø20 x 0,5")],
            ["NOTAS", "1. O porta-cabo guarda o cabo de força destacável atrás do nobreak.",
             "2. Tampa de compensado 8 mm rente à borda: folga 0,5 mm por lado e chanfro 3 x 45° (ver P-10).",
             "3. Ímãs em cantos opostos; blocos com placa de aço nos mesmos cantos (também são batentes).",
             "4. Para retirar: apertar um canto sem bloco (X); a tampa gira e o canto oposto desce.",
             "5. Validar a força dos ímãs com uma amostra antes da fabricação."],
            itens_montado=[(1, div), (2, blocos), (3, tpc), (4, imas)], iso="ISO_T",
            titulo_esq="MONTADO (vista pela traseira)", titulo_dir="VISTA EXPLODIDA (vista pela traseira)")
        n += 1

        # ---------------- SC-03 base
        B = BASE
        rods = rodizios()
        folha_subconjunto(
            pdf, n, total, "SC-03", "Subconjunto base", list(B.values()) + [s for r in rods for s in r],
            [(1, [B["Base_chapa"]], (0, 0, 0)), (2, selecionar(B, ("Perfil_aluminio_femea",)), (0, 0, 70)),
             (3, [B["Apoio_EVA_10mm"]], (0, 0, 130)), (4, selecionar(B, ("Canto_bola_inf",)), (0, 0, 40)),
             (5, rods[0] + rods[1], (0, 0, -90)), (6, rods[2] + rods[3], (0, 0, -90))],
            [(1, 1, "P-11 Chapa da base", "Compensado 10/11 + laminado", dm(B["Base_chapa"])),
             (2, 1, "C-01 Perfil fêmea de fechamento", "Alumínio", f"perímetro {2 * (g.EL + g.EW):g}"),
             (3, 1, "P-12 Apoio do nobreak", "EVA 10", "400 x 190 x 10"),
             (4, 4, "C-01 Canto bola inferior", "Metal cromado", "—"),
             (5, 2, "C-01 Rodízio Colson Black 41 mm c/ freio (face 3)", "PVC, 30 kg", f"placa 60 x 43, alt. ~{g.RODIZIO_H:g}"),
             (6, 2, "C-01 Rodízio Colson Black 41 mm s/ freio (face 5)", "PVC, 30 kg", f"placa 60 x 43, alt. ~{g.RODIZIO_H:g}"),
             (7, 16, "C-01 Parafuso passante + porca travante", "Aço zincado", "conforme placa")],
            ["NOTAS", "1. Rodízios com freio do lado da face 3.",
             "2. Fixação dos rodízios com parafuso passante, nunca parafuso de madeira."],
            itens_montado=[(1, [B["Base_chapa"]]), (3, [B["Apoio_EVA_10mm"]])])
        n += 1

        # ---------------- peças
        for cod, nome, mat, qtd, sc, shape, notas, extra in lista_pecas:
            folha_peca(pdf, n, total, cod, nome, mat, qtd, sc, shape, notas, extra)
            log(f"{cod} {nome}")
            n += 1

        # ---------------- C-01 comprados e cortes
        f = Folha(pdf, "C-01", "Itens comprados e cortes", n, total, "—")
        cant_v = T["Cantoneira_vertical_f2"].BoundingBox().zlen
        cant_x = T["Cantoneira_topo_face2"].BoundingBox().xlen
        cant_y = T["Cantoneira_topo_face3"].BoundingBox().ylen
        per = 2 * (g.EL + g.EW)
        itens = [
            ("C-01.01", "Perfil macho de fechamento (tampa)", "Alumínio", "1", f"{per:g} mm (perímetro {g.EL:g} x {g.EW:g})"),
            ("C-01.02", "Perfil fêmea de fechamento (base)", "Alumínio", "1", f"{per:g} mm (perímetro {g.EL:g} x {g.EW:g})"),
            ("C-01.03", "Cantoneira em L 25 mm, aresta vertical", "Alumínio", "4", f"{cant_v:g} mm cada"),
            ("C-01.04", "Cantoneira em L 25 mm, topo (comprimento)", "Alumínio", "2", f"{cant_x:g} mm cada"),
            ("C-01.05", "Cantoneira em L 25 mm, topo (largura)", "Alumínio", "2", f"{cant_y:g} mm cada"),
            ("C-01.06", "Canto bola", "Metal cromado", "8", "4 na tampa, 4 na base"),
            ("C-01.07", "Fecho borboleta embutido GR", "Metal cromado", "4", "1 por face lateral"),
            ("C-01.08", "Alça de metal com mola", "Metal cromado", "2", "faces 3 e 5, eixo a 303 mm"),
            ("C-01.09", "Rodízio Colson Black 1-5/8\" c/ freio GLPBF.1.5/8.BP.E (6047)", "PVC, placa 60 x 43, 30 kg", "2", f"altura ~{g.RODIZIO_H:g} mm (conferir)"),
            ("C-01.10", "Rodízio Colson Black 1-5/8\" s/ freio GLPB.1.5/8.BP.E (6045)", "PVC, placa 60 x 43, 30 kg", "2", "mesma linha do C-01.09"),
            ("C-01.11", "Parafuso passante + porca travante", "Aço zincado", "16", "diâmetro conforme placa"),
            ("C-01.12", "Ímã de neodímio em disco (tampa do porta-cabo)", "N35, NdFeB", "2", "Ø15 x 3 mm"),
            ("C-01.13", "Disco de aço adesivo (sob os blocos P-09)", "Aço, adesivo 3M 300LSE", "2", "Ø20 x 0,5 mm (cortar da placa 50 x 38)"),
            ("C-01.14", "Adesivo de contato para espumas", "—", "1", "PE e EVA no compensado"),
            ("C-01.15", "Adesivo epóxi", "—", "1", "ímãs nos rebaixos da P-10"),
        ]
        f.tabela(14, 270, (0, 22, 112, 175, 192), ("Código", "Descrição", "Material / especificação", "Qtd",
                                                   "Corte / observação"), itens, tam=6.5, passo=5.2, largura=300)
        f.notas(["NOTAS",
                 "1. Comprimentos de corte calculados do modelo 3D; conferir com o perfil real do fornecedor.",
                 "2. Rodízios e ferragens: modelos a definir com a Som Case.",
                 "3. Ímãs: validar a força com amostra antes da fabricação (anúncio não informa a força)."], y=60)
        f.salvar()
        info = pdf.infodict()
        info["Title"] = "Caderno de desenhos: case para nobreak NHS NSYS K 3kVA"
        info["Author"] = "Criação original (Claude) para o projeto nobreak_box"
    log(f"PDF gerado: {PDF} ({total} folhas)")


if __name__ == "__main__":
    main()
