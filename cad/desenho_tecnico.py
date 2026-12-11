# versão 1.6 | 2026-12-11 14:25 UTC | rodízio Colson Black 41 mm (placa 60 x 43)
"""
Gera cad/desenho_tecnico.pdf a partir da mesma geometria de gerar_modelo.py.

Folhas (A3 paisagem, 1º diedro, unidades em mm):
  1. Conjunto fechado: vistas lateral, frontal e superior + perspectiva
  2. Cortes A-A (longitudinal) e B-B (transversal) com o nobreak dentro
  3. Nobreak NHS NSYS K 3kVA: dimensões reais (ficha técnica NHS)
  4. Tampa: posição dos calços de PE 30 mm
  5. Base, rodízios e lista de materiais

Uso:  python desenho_tecnico.py
"""
import datetime
import math
import os

import cadquery as cq
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402
from OCP.BRep import BRep_Tool  # noqa: E402
from OCP.BRepTools import BRepTools_WireExplorer  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

import gerar_modelo as g  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(AQUI, "desenho_tecnico.pdf")
IMG = os.path.join(AQUI, "img")
DATA = "2026-12-11"
REV = "1.1"
FOLHAS = 6


def log(msg):
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}")


# ---------------------------------------------------------------- sólidos do assembly
def solidos(assy):
    out = []
    for nome, o in assy.traverse():
        if o.obj is None:
            continue
        loc, p, pilha = cq.Location(), o, []
        while p is not None:
            pilha.append(p.loc)
            p = p.parent
        for item in reversed(pilha):
            loc = loc * item
        cor = o.color.toTuple() if o.color else (0.5, 0.5, 0.5, 1)
        out.append((nome, o.obj.val().moved(loc), cor))
    return out


def material(nome):
    n = nome.lower()
    if n.startswith("tampa_face") or n.startswith("base_chapa"):
        return "madeira"
    if n.startswith(("divisoria", "porta_cabo_divisoria", "porta_cabo_bloco", "porta_cabo_tampa")):
        return "madeira"
    if n.startswith("forro_pe30"):
        return "pe30"
    if n.startswith("apoio_eva"):
        return "eva"
    if n.startswith("batente"):
        return "madeira"
    if n.startswith("nobreak"):
        return "nobreak"
    if n.startswith("cabo_forca"):
        return "cabo"
    if n.startswith("perfil") or n.startswith("cantoneira"):
        return "aluminio"
    return "metal"


ESTILO = {
    "madeira": dict(fc="#e6d3b0", hatch="////", ec="black"),
    "pe": dict(fc="#f2f2ea", hatch="....", ec="black"),
    "pe30": dict(fc="#bcd7ee", hatch="xxx", ec="black"),
    "eva": dict(fc="#6b6b6b", hatch="", ec="black"),
    "nobreak": dict(fc="#c9c9cf", hatch="", ec="black"),
    "cabo": dict(fc="#333333", hatch="", ec="black"),
    "aluminio": dict(fc="#b8bcc2", hatch="", ec="black"),
    "metal": dict(fc="#dddddd", hatch="", ec="black"),
}


# ---------------------------------------------------------------- folha e vistas
class Folha:
    def __init__(self, pdf, titulo, numero, escala):
        self.pdf, self.titulo, self.numero, self.escala = pdf, titulo, numero, escala
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, 420)
        self.ax.set_ylim(0, 297)
        self.ax.set_aspect("equal")
        self.ax.axis("off")
        self.moldura()

    def moldura(self):
        a = self.ax
        a.add_patch(Rectangle((10, 10), 400, 277, fill=False, lw=1.2))
        x0, y0, w, h = 250, 10, 160, 38
        a.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=1.0))
        for yy in (y0 + 26, y0 + 18, y0 + 9):
            a.plot([x0, x0 + w], [yy, yy], color="black", lw=0.5)
        a.plot([x0 + 80, x0 + 80], [y0, y0 + 18], color="black", lw=0.5)
        a.plot([x0 + 120, x0 + 120], [y0, y0 + 18], color="black", lw=0.5)
        a.text(x0 + 3, y0 + 31, "CASE PARA NOBREAK NHS NSYS K 3kVA", fontsize=9, weight="bold", va="center")
        a.text(x0 + 3, y0 + 22, self.titulo, fontsize=8, va="center")
        a.text(x0 + 3, y0 + 13.5, f"Escala {self.escala} | Unidade: mm | 1º diedro", fontsize=6.5, va="center")
        a.text(x0 + 83, y0 + 13.5, f"Data {DATA}", fontsize=6.5, va="center")
        a.text(x0 + 123, y0 + 13.5, f"Folha {self.numero}/{FOLHAS}", fontsize=6.5, va="center")
        a.text(x0 + 3, y0 + 4.5, "Desenho: criação original (Claude). Medidas a conferir.", fontsize=6, va="center")
        a.text(x0 + 83, y0 + 4.5, f"Revisão {REV}", fontsize=6.5, va="center")
        a.text(x0 + 123, y0 + 4.5, "nobreak_box", fontsize=6.5, va="center")

    def notas(self, linhas, x=14, y=60, tam=6.5):
        for i, linha in enumerate(linhas):
            self.ax.text(x, y - i * 4, linha, fontsize=tam, va="top")

    def salvar(self):
        self.pdf.savefig(self.fig)
        plt.close(self.fig)


class Vista:
    """Mapeia coordenadas do modelo (u, v) em mm para a folha, com escala s e origem (ox, oy)."""

    def __init__(self, folha, ox, oy, s, titulo=None, titulo_xy=None):
        self.f, self.ax, self.ox, self.oy, self.s = folha, folha.ax, ox, oy, s
        if titulo:
            tx, ty = titulo_xy
            self.ax.text(tx, ty, titulo, fontsize=8, weight="bold", ha="center")

    def P(self, u, v):
        return self.ox + u * self.s, self.oy + v * self.s

    def ret(self, u0, u1, v0, v1, **kw):
        x0, y0 = self.P(min(u0, u1), min(v0, v1))
        estilo = dict(fill=False, lw=0.7, ec="black")
        estilo.update(kw)
        self.ax.add_patch(Rectangle((x0, y0), abs(u1 - u0) * self.s, abs(v1 - v0) * self.s, **estilo))

    def circ(self, u, v, r, **kw):
        estilo = dict(fill=False, lw=0.7, ec="black")
        estilo.update(kw)
        self.ax.add_patch(Circle(self.P(u, v), r * self.s, **estilo))

    def texto(self, u, v, t, **kw):
        estilo = dict(fontsize=6, ha="center", va="center")
        estilo.update(kw)
        self.ax.text(*self.P(u, v), t, **estilo)

    # ------------------------------------------------ cotas
    def cota_h(self, u0, u1, v_ref, dy, texto=None, alto=0.0, tam=6):
        """Cota horizontal entre u0 e u1; v_ref é o ponto de referência no modelo; dy é o afastamento na folha."""
        x0, yr = self.P(u0, v_ref)
        x1, _ = self.P(u1, v_ref)
        yd = yr + dy
        sinal = 1 if dy >= 0 else -1
        for x in (x0, x1):
            self.ax.plot([x, x], [yr + sinal * 0.8, yd + sinal * 1.2], color="black", lw=0.35)
        self.ax.annotate("", (x0, yd), (x1, yd), arrowprops=dict(arrowstyle="<|-|>", lw=0.45, mutation_scale=5,
                                                                 shrinkA=0, shrinkB=0, color="black"))
        t = texto if texto is not None else f"{abs(u1 - u0):g}"
        self.ax.text((x0 + x1) / 2, yd + 0.8 + alto, t, fontsize=tam, ha="center", va="bottom")

    def cota_v(self, v0, v1, u_ref, dx, texto=None, lado=0.0, tam=6):
        """Cota vertical entre v0 e v1; u_ref é a referência no modelo; dx é o afastamento na folha."""
        xr, y0 = self.P(u_ref, v0)
        _, y1 = self.P(u_ref, v1)
        xd = xr + dx
        sinal = 1 if dx >= 0 else -1
        for y in (y0, y1):
            self.ax.plot([xr + sinal * 0.8, xd + sinal * 1.2], [y, y], color="black", lw=0.35)
        self.ax.annotate("", (xd, y0), (xd, y1), arrowprops=dict(arrowstyle="<|-|>", lw=0.45, mutation_scale=5,
                                                                 shrinkA=0, shrinkB=0, color="black"))
        t = texto if texto is not None else f"{abs(v1 - v0):g}"
        self.ax.text(xd - 0.8 + lado, (y0 + y1) / 2, t, fontsize=tam, ha="right", va="center", rotation=90)

    def cadeia_h(self, us, v_ref, dy, tam=5.5):
        for i in range(len(us) - 1):
            curto = abs(us[i + 1] - us[i]) * self.s < 7
            self.cota_h(us[i], us[i + 1], v_ref, dy, alto=(2.8 if (curto and i % 2) else 0), tam=tam)

    def cadeia_v(self, vs, u_ref, dx, tam=5.5):
        for i in range(len(vs) - 1):
            curto = abs(vs[i + 1] - vs[i]) * self.s < 7
            self.cota_v(vs[i], vs[i + 1], u_ref, dx, lado=(-2.8 if (curto and i % 2) else 0), tam=tam)


# ---------------------------------------------------------------- projeções e cortes
def projetar(bb, eixo_u, eixo_v, sinal_u=1):
    lim = {"X": (bb.xmin, bb.xmax), "Y": (bb.ymin, bb.ymax), "Z": (bb.zmin, bb.zmax)}
    u0, u1 = lim[eixo_u]
    v0, v1 = lim[eixo_v]
    if sinal_u < 0:
        u0, u1 = -u1, -u0
    return u0, u1, v0, v1


def corte(vista, sol, normal, pos, eixo_u, eixo_v, sinal_u=1):
    """Desenha as faces de corte de todos os sólidos no plano (normal = 'X' ou 'Y', na posição pos)."""
    d = {"X": (1, 0, 0), "Y": (0, 1, 0)}[normal]
    base = {"X": (pos, 0, 0), "Y": (0, pos, 0)}[normal]
    plano = cq.Face.makePlane(3000, 3000, basePnt=cq.Vector(*base), dir=cq.Vector(*d))
    for nome, s, _ in sol:
        bb = s.BoundingBox()
        lo, hi = {"X": (bb.xmin, bb.xmax), "Y": (bb.ymin, bb.ymax)}[normal]
        if not (lo < pos < hi) or nome.lower().startswith("canto_bola"):
            continue
        sec = s.intersect(plano)
        mat = material(nome)
        for face in sec.Faces():
            fb = face.BoundingBox()
            u0, u1, v0, v1 = projetar(fb, eixo_u, eixo_v, sinal_u)
            st = ESTILO[mat]
            if mat == "cabo":
                vista.circ((u0 + u1) / 2, (v0 + v1) / 2, (u1 - u0) / 2, fill=True, fc=st["fc"], ec="black", lw=0.5)
                continue
            pts = []
            exp = BRepTools_WireExplorer(face.outerWire().wrapped)
            while exp.More():
                pnt = BRep_Tool.Pnt_s(exp.CurrentVertex())
                c = {"X": pnt.X(), "Y": pnt.Y(), "Z": pnt.Z()}
                pts.append(vista.P(sinal_u * c[eixo_u], c[eixo_v]))
                exp.Next()
            if len(pts) >= 3:
                vista.ax.add_patch(Polygon(pts, closed=True, fc=st["fc"], hatch=st["hatch"], ec=st["ec"], lw=0.5))
            else:
                vista.ret(u0, u1, v0, v1, fill=True, fc=st["fc"], hatch=st["hatch"], ec=st["ec"], lw=0.5)


def contornos(vista, sol, eixo_u, eixo_v, sinal_u=1, filtro=lambda n, bb: True, **kw):
    for nome, s, _ in sol:
        bb = s.BoundingBox()
        if not filtro(nome, bb):
            continue
        u0, u1, v0, v1 = projetar(bb, eixo_u, eixo_v, sinal_u)
        if "_roda" in nome and eixo_v == "Z" and eixo_u == "X":
            vista.circ((u0 + u1) / 2, (v0 + v1) / 2, (v1 - v0) / 2, **kw)
        elif nome.lower().startswith("canto_bola"):
            continue
        else:
            vista.ret(u0, u1, v0, v1, **kw)


EXTERNO = ("tampa_face", "base_chapa", "perfil", "cantoneira", "fecho", "alca", "rodizio")


def externo(n, bb):
    return n.lower().startswith(EXTERNO)


# ---------------------------------------------------------------- perspectiva (imagem)
def perspectiva(arquivo, dz=0.0, ocultar=(), elev=22, azim=-55, zmax=520):
    sol = solidos(g.montar(dz))
    fig = plt.figure(figsize=(6, 5), dpi=200)
    ax = fig.add_subplot(111, projection="3d")
    for nome, s, cor in sol:
        if any(h in nome for h in ocultar):
            continue
        v, t = s.tessellate(1.0)
        tri = [[(v[i].x, v[i].y, v[i].z) for i in f] for f in t]
        ax.add_collection3d(Poly3DCollection(tri, facecolor=cor[:3], edgecolor=(0, 0, 0, 0.12), linewidths=0.2))
    ax.set_xlim(-320, 320)
    ax.set_ylim(-320, 320)
    ax.set_zlim(0, zmax)
    ax.set_box_aspect((640, 640, zmax))
    ax.view_init(elev, azim)
    ax.axis("off")
    fig.savefig(arquivo, bbox_inches="tight", transparent=False, facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- folhas
def folha1(pdf, sol):
    f = Folha(pdf, "Conjunto fechado: vistas principais", 1, "1:5")
    s = 0.2
    ZT = g.Z_TOPO_INT + g.PAREDE

    # vista lateral (face 2), u = X, v = Z
    lat = Vista(f, 125, 175, s, "VISTA LATERAL (FACE 2)", (125, 280))
    contornos(lat, sol, "X", "Z", filtro=externo, lw=0.6)
    lat.texto(-g.XE + 20, ZT + 25, "FACE 3 (frente)", fontsize=5)
    lat.texto(g.XE - 20, ZT + 25, "FACE 5 (traseira)", fontsize=5)
    lat.cota_h(-g.XE, g.XE, 0, -6)
    lat.cota_h(-g.XE - 34, g.XE + 34, 0, -12, texto=f"{2 * g.XE + 68:g} (com alças)")
    lat.cota_h(-(g.XE - 40), g.XE - 40, 0, -18, texto=f"{2 * (g.XE - 40):g} (eixos dos rodízios)")
    lat.cadeia_v([0, g.RODIZIO_H, g.Z_BASE, ZT], g.XE + 34, 6)
    lat.cota_v(0, ZT, g.XE + 34, 16)
    lat.cota_v(g.Z_BASE, ZT, -g.XE - 34, -6, texto=f"{ZT - g.Z_BASE:g} (tampa)")

    # vista superior, u = X, v = Y
    sup = Vista(f, 125, 108, s, "VISTA SUPERIOR", (125, 145))
    contornos(sup, sol, "X", "Y", filtro=lambda n, bb: externo(n, bb) and not n.lower().startswith("rodizio"), lw=0.6)
    contornos(sup, sol, "X", "Y", filtro=lambda n, bb: n.lower().startswith("rodizio") and "_corpo" in n,
              lw=0.4, ls="--", ec="#777777")
    sup.cota_h(-g.XE, g.XE, -g.YE, -5)
    sup.cota_v(-g.YE, g.YE, g.XE + 34, 6)
    sup.texto(-g.XE - 60, -g.YE + 15, "FACE 2", fontsize=5)
    sup.texto(-g.XE - 60, g.YE - 15, "FACE 4", fontsize=5)

    # vista frontal (face 3), olhando de -X: u = -Y (direita = face 2), v = Z
    fr = Vista(f, 268, 175, s, "VISTA FRONTAL (FACE 3)", (268, 280))
    contornos(fr, sol, "Y", "Z", sinal_u=-1, filtro=externo, lw=0.6)
    fr.cota_h(-g.YE, g.YE, 0, -6)
    fr.cota_h(-(g.YE - 40), g.YE - 40, 0, -12, texto=f"{2 * (g.YE - 40):g} (eixos)")
    fr.cota_v(0, ZT, g.YE + 12, 6)

    # perspectiva
    img = plt.imread(os.path.join(IMG, "preview_fechado.png"))
    f.ax.imshow(img, extent=(318, 408, 160, 160 + 90 * img.shape[0] / img.shape[1]))
    f.ax.text(363, 152, "PERSPECTIVA (ilustrativa)", fontsize=7, ha="center")

    f.notas([
        "NOTAS",
        "1. Cotas em mm. Tolerância geral de fabricação a combinar com o fornecedor.",
        "2. Tampa (faces 1 a 5): compensado 8 mm revestido em laminado TX preto.",
        "3. Base: compensado 10/11 mm; 4 rodízios Colson Black 41 mm, placa 60 x 43 (2 com freio na face 3).",
        "4. Fechos borboleta embutidos GR: 1 por face lateral. Alças de metal com mola nas faces 3 e 5.",
        "5. Cantos bola e detalhes de ferragem representados de forma simplificada.",
        "6. Perspectiva gerada do modelo 3D (cad/nobreak_case_assembly.step).",
    ], y=70)
    f.salvar()


def folha2(pdf, sol):
    f = Folha(pdf, "Cortes A-A e B-B com o nobreak", 2, "1:4")
    s = 0.25
    ZT = g.Z_TOPO_INT + g.PAREDE

    # corte A-A: plano Y = 0, olhando de -Y (u = X, v = Z)
    aa = Vista(f, 110, 125, s, "CORTE A-A (longitudinal, plano central)", (110, 278))
    contornos(aa, sol, "X", "Z", lw=0.35, ls="--", ec="#666666",
              filtro=lambda n, bb: bb.ymin > 0 and n.lower().startswith(("rodizio", "cabo_conector", "cabo_plugue", "porta_cabo_bloco", "porta_cabo_placa", "porta_cabo_ima")))
    corte(aa, sol, "Y", 0.0, "X", "Z")
    aa.cadeia_h([-g.XE, g.XI0, g.XI0 + g.CALCO, g.NB_X0, g.NB_X1, g.NB_X1 + g.FOLGA, g.DIV_X0, g.COMP_X0,
                 g.XI1, g.XE], ZT, 8)
    aa.cota_h(-g.XE, g.XE, ZT, 18)
    aa.cadeia_v([0, g.RODIZIO_H, g.Z_BASE, g.NB_Z0, g.NB_Z1, g.NB_Z1 + g.FOLGA, g.Z_TOPO_INT, ZT], g.XE, 8)
    aa.cota_v(0, ZT, g.XE, 20)
    aa.texto((g.NB_X0 + g.NB_X1) / 2, (g.NB_Z0 + g.NB_Z1) / 2, "NOBREAK\n400 x 330\n(22,9 kg)", fontsize=7)
    aa.texto((g.COMP_X0 + g.XI1) / 2, g.Z_TOPO_INT - 40, "compart.\ncabo\n70", fontsize=5)
    aa.cota_v(g.Z_BASE, g.Z_TAMPA_PC, g.XE, 30, texto=f"{g.TAMPA_PC:g}", tam=5)
    aa.texto((g.NB_X0 + g.NB_X1) / 2, g.Z_BASE + 5, "apoio EVA 10", fontsize=4.5, color="white")

    # corte B-B: plano X = centro do nobreak, olhando de -X (u = -Y, v = Z)
    xb = (g.NB_X0 + g.NB_X1) / 2
    bbv = Vista(f, 330, 125, s, f"CORTE B-B (transversal, X = {xb:g})", (330, 278))
    corte(bbv, sol, "X", xb, "Y", "Z", sinal_u=-1)
    bbv.cadeia_h([-g.YE, -g.YI, -g.YI + g.CALCO, -g.NB_W / 2, g.NB_W / 2, g.YI - g.CALCO, g.YI, g.YE], ZT, 8)
    bbv.cota_h(-g.YE, g.YE, ZT, 18)
    bbv.cadeia_v([g.Z_BASE, g.Z_TOPO_INT - g.CALCO, g.Z_TOPO_INT, ZT], g.YE, 8)

    # detalhe D: plano X = centro do ímã 1, região do porta-cabo, escala 1:2 (eixos próprios para recortar)
    xd = g.PC_IMAS[0][0]
    axd = f.fig.add_axes([108 / 420, 68 / 297, 160 / 420, 46 / 297])
    axd.set_xlim(-160, 160)
    axd.set_ylim(55, 147)
    axd.set_aspect("equal")
    axd.axis("off")
    det = Vista(f, 0, 0, 1)
    det.ax = axd
    corte(det, sol, "X", xd, "Y", "Z", sinal_u=-1)
    det.cota_h(-g.YI, g.YI, g.Z_BASE, -20, texto=f"{2 * g.YI:g} (vão)")
    det.cota_v(g.Z_BASE, g.Z_TAMPA_PC, -g.YE, -10, texto=f"{g.TAMPA_PC:g}")
    det.texto(-40, g.Z_BASE + 5.5, f"tampa do porta-cabo (compensado {g.TAMPA_PC:g} mm)", fontsize=5.2,
              bbox=dict(fc="white", ec="none", pad=0.5))
    det.ax.annotate("ímã 40x30x3 + placa de aço\nsob o bloco de madeira", det.P(-g.PC_IMAS[0][1], g.Z_TAMPA_PC),
                    det.P(60, g.Z_TAMPA_PC + 45), fontsize=4.8, ha="center", arrowprops=dict(arrowstyle="-", lw=0.4))
    f.ax.text(188, 116, f"DETALHE D: porta-cabo no plano do ímã 1 (X = {xd:g}), escala 1:2. Folga e chanfro: folha 6",
              fontsize=7, weight="bold", ha="center")
    # legenda de materiais
    x, y = 270, 90
    f.ax.text(x, y + 6, "LEGENDA", fontsize=7, weight="bold")
    for i, (mat, rot) in enumerate((("madeira", "Compensado: tampa 8 mm, base 10/11 mm, divisória 6 mm"),
                                    ("pe30", "Forro de polietileno expandido 30 mm"),
                                    ("eva", "EVA: apoio 10 mm sob o nobreak"),
                                    ("aluminio", "Perfil de alumínio"),
                                    ("nobreak", "Nobreak (referência, não cortado)"),
                                    ("cabo", "Cabo de força enrolado (seção)"))):
        st = ESTILO[mat]
        f.ax.add_patch(Rectangle((x, y - i * 5.5), 8, 4, fc=st["fc"], hatch=st["hatch"], ec="black", lw=0.5))
        f.ax.text(x + 10, y - i * 5.5 + 2, rot, fontsize=6, va="center")

    f.notas([
        "NOTAS",
        "1. Em tracejado: rodízios, bloco, ímã e plugues que ficam além do plano de corte.",
        "2. Folga de 3 mm entre o forro de PE 30 mm e o nobreak (por lado e no topo).",
        "3. Porta-cabo fechado por baixo por tampa de compensado 8 mm, rente à borda (folga 0,5 mm).",
        "4. Tampa do porta-cabo fixada por 2 ímãs na diagonal; remoção pelos pontos de pressão (folha 6).",
        "5. Altura interna da tampa: 10 (EVA) + 330 + 3 + 30 (forro) = 373 mm.",
        "6. Os pequenos retângulos fora das faces 3 e 5 no corte A-A são a seção das alças.",
    ], y=56)
    f.salvar()


def folha3(pdf, sol):
    f = Folha(pdf, "Nobreak NHS NSYS K 3kVA: dimensões de referência", 3, "1:4")
    s = 0.25
    nb = [(n, sh, c) for n, sh, c in sol if n.startswith("Nobreak")]
    corpo = [(n, sh, c) for n, sh, c in nb if n.endswith("corpo")]

    def desenhar(v, eu, ev, sinal=1, detalhes=()):
        contornos(v, corpo, eu, ev, sinal_u=sinal, lw=0.9)
        if detalhes:
            for n, sh, c in nb:
                if n.endswith("corpo") or not any(d in n for d in detalhes):
                    continue
                bb = sh.BoundingBox()
                u0, u1, v0, v1 = projetar(bb, eu, ev, sinal)
                if "ventoinha" in n and eu != "X":
                    v.circ((u0 + u1) / 2, (v0 + v1) / 2, (u1 - u0) / 2, lw=0.5, ls="--")
                elif eu != "X":
                    v.ret(u0, u1, v0, v1, lw=0.5, ls="--")

    x0, x1, z0, z1 = g.NB_X0, g.NB_X1, g.NB_Z0, g.NB_Z1
    lat = Vista(f, 110 - (x0 + x1) / 2 * s, 150 - z0 * s, s, "VISTA LATERAL", (110, 245))
    desenhar(lat, "X", "Z")
    lat.cota_h(x0, x1, z0, -6, texto="400")
    lat.cota_v(z0, z1, x1, 6, texto="330")
    lat.texto(x0 - 12, (z0 + z1) / 2, "FRENTE", rotation=90)
    lat.texto(x1 + 50, (z0 + z1) / 2, "TRASEIRA", rotation=90)

    sup = Vista(f, 110 - (x0 + x1) / 2 * s, 90, s, "VISTA SUPERIOR", (110, 120))
    contornos(sup, corpo, "X", "Y", lw=0.9)
    sup.cota_h(x0, x1, -g.NB_W / 2, -5, texto="400")
    sup.cota_v(-g.NB_W / 2, g.NB_W / 2, x1, 6, texto="190")

    fr = Vista(f, 215, 150 - z0 * s, s, "VISTA FRONTAL", (215, 245))
    desenhar(fr, "Y", "Z", sinal=-1, detalhes=("display",))
    fr.cota_h(-g.NB_W / 2, g.NB_W / 2, z0, -6, texto="190")
    fr.cota_v(z0, z1, g.NB_W / 2, 6, texto="330")
    fr.texto(0, z1 - 67, "display", fontsize=5)

    tr = Vista(f, 290, 150 - z0 * s, s, "VISTA TRASEIRA", (290, 245))
    desenhar(tr, "Y", "Z", sinal=1, detalhes=("ventoinha", "tomada", "entrada"))
    tr.cota_h(-g.NB_W / 2, g.NB_W / 2, z0, -6, texto="190")
    tr.cota_v(z0, z1, g.NB_W / 2, 6, texto="330")
    tr.texto(-45, z0 + 300, "ventoinhas", fontsize=5)
    tr.texto(40, z1 - 20, "tomadas", fontsize=5)
    tr.texto(35, z0 + 20, "entrada CA", fontsize=5)

    linhas = [
        ("Código NHS", "92.O1.K03310"),
        ("Largura x profundidade x altura", "190 x 400 x 330 mm"),
        ("Peso líquido", "22,9 kg (ficha) / 22,5 kg (manual)"),
        ("Formato", "Torre, gabinete metálico, IP20"),
        ("Ventilação", "Forçada, saída na traseira"),
        ("Afastamento traseira e laterais", "300 a 500 mm (em operação)"),
        ("Embalagem (A x L x P)", "407 x 298 x 566 mm, 24 kg"),
    ]
    x, y = 330, 128
    f.ax.text(x, y + 6, "DADOS DO FABRICANTE", fontsize=7, weight="bold")
    for i, (k, v) in enumerate(linhas):
        f.ax.text(x, y - i * 4.5, k, fontsize=6)
        f.ax.text(x + 42, y - i * 4.5, v, fontsize=6)
    f.notas([
        "NOTAS",
        "1. Dimensões externas e peso: ficha técnica NHS 92.O1.K03310 (16/11/2026) e manual técnico, apêndice A.1.",
        "2. Display, ventoinhas, tomadas e entrada CA (tracejado): posições APROXIMADAS, estimadas da figura",
        "    2.2.2 do manual. Não usar para fabricação; medir no aparelho.",
        "3. Conferir com trena: medidas externas reais, pés ou saliências na base e plugues na traseira.",
    ], y=58)
    f.salvar()


def folha4(pdf):
    f = Folha(pdf, "Tampa: forro de PE 30 mm e porta-cabo", 4, "1:5")
    s = 0.2
    lim = dict(g.FORRO30)
    st30 = dict(fill=True, fc=ESTILO["pe30"]["fc"], hatch="xxx", lw=0.5)

    # face 2 vista por dentro: u = X, v = Z
    v2 = Vista(f, 125, 160, s, "FACE 2 (interna)", (125, 268))
    v2.ret(g.XI0, g.XI1, g.Z_BASE, g.Z_TOPO_INT, lw=0.8)
    a, b, c, d, e, h = lim["Forro_PE30_face2"]
    v2.ret(a, b, e, h, **st30)
    a, b, c, d, e, h = lim["Forro_PE30_face1_topo"]
    v2.ret(a, b, e, h, **st30)
    a, b, c, d, e, h = lim["Forro_PE30_face3"]
    v2.ret(a, b, e, h, **st30)
    v2.ret(g.DIV_X0, g.COMP_X0, g.Z_BASE, g.Z_TOPO_INT, fill=True, fc=ESTILO["madeira"]["fc"], hatch="////", lw=0.4)
    v2.ret(g.COMP_X0, g.XI1, g.Z_BASE, g.Z_TAMPA_PC, fill=True, fc=ESTILO["madeira"]["fc"], hatch="////", lw=0.5)
    bx = g.BLOCO_DIM[0]
    v2.ret(g.COMP_X0, g.COMP_X0 + bx, g.Z_TAMPA_PC + 0.5, g.Z_TAMPA_PC + 0.5 + g.BLOCO_T, fill=True,
           fc=ESTILO["madeira"]["fc"], hatch="////", lw=0.5)
    v2.cadeia_h([g.XI0, g.XI0 + g.CALCO, g.DIV_X0, g.COMP_X0, g.XI1], g.Z_BASE, -6)
    v2.cadeia_v([g.Z_BASE, g.Z_TOPO_INT - g.CALCO, g.Z_TOPO_INT], g.XI0, -6)
    v2.texto(g.XI0 + 10, g.Z_TOPO_INT + 12, "FRENTE (face 3)", fontsize=5, ha="left")
    v2.texto(g.XI1 - 10, g.Z_TOPO_INT + 12, "TRASEIRA (face 5)", fontsize=5, ha="right")
    v2.texto((g.COMP_X0 + g.XI1) / 2, (g.Z_BASE + g.Z_TOPO_INT) / 2, "cabo", fontsize=5, rotation=90)
    v2.texto(0, (g.Z_BASE + g.Z_TOPO_INT) / 2, "forro PE 30 mm (face inteira)", fontsize=6,
             bbox=dict(fc="white", ec="none", pad=1))

    # divisória, lado do nobreak, com rebaixo para tomadas e entrada CA: u = Y, v = Z
    vd = Vista(f, 300, 160, s, "FORRO DA DIVISÓRIA (lado do nobreak)", (300, 268))
    vd.ret(-g.YI, g.YI, g.Z_BASE, g.Z_TOPO_INT, lw=0.8, fill=True, fc=ESTILO["madeira"]["fc"], hatch="////")
    a, b, c, d, e, h = lim["Forro_PE30_divisoria"]
    vd.ret(c, d, e, h, **st30)
    r = g.REBAIXO_TRASEIRO
    vd.ret(r[2], r[3], r[4], r[5], fill=True, fc="white", ls="--", lw=0.6)
    vd.texto((r[2] + r[3]) / 2, (r[4] + r[5]) / 2, "rebaixo\n10 mm", fontsize=5, rotation=90)
    vd.cadeia_h([-g.YI, c, r[2], r[3], d, g.YI], g.Z_BASE, -6)
    vd.cadeia_v([g.Z_BASE, r[4], r[5], h], g.YI, 6)

    f.ax.text(205, 120, "PORTA-CABO: ver folha 6 (tampa de madeira, ímãs, folga e chanfro).", fontsize=7, weight="bold")

    f.notas([
        "NOTAS",
        "1. O forro de PE 10 mm foi eliminado: faces 1, 2, 3, 4 e a divisória recebem PE 30 mm na face inteira.",
        "2. Face 4 é simétrica à face 2 (sem bloco do porta-cabo). O porta-cabo não tem forro (70 mm livres).",
        "3. Rebaixo do forro da divisória: posição aproximada das tomadas e da entrada CA; conferir no nobreak.",
        "4. Carga estática estimada com forro de face inteira: laterais 0,25 psi; topo 0,4 psi.",
    ], y=52)
    f.salvar()


def folha5(pdf, sol):
    f = Folha(pdf, "Base, rodízios e lista de materiais", 5, "1:5")
    s = 0.2
    vb = Vista(f, 110, 215, s, "BASE (vista superior)", (110, 255))
    vb.ret(-g.XE, g.XE, -g.YE, g.YE, lw=0.9)
    vb.ret(g.NB_X0, g.NB_X1, -g.NB_W / 2, g.NB_W / 2, fill=True, fc=ESTILO["eva"]["fc"], lw=0.5)
    vb.texto((g.NB_X0 + g.NB_X1) / 2, 0, "apoio EVA 10 mm\n400 x 190", fontsize=5.5, color="white")
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (g.XE - 40), sy * (g.YE - 40)
            vb.ret(cx - g.PLACA_ROD[0] / 2, cx + g.PLACA_ROD[0] / 2, cy - g.PLACA_ROD[1] / 2, cy + g.PLACA_ROD[1] / 2, ls="--", lw=0.5)
            vb.circ(cx, cy, 3, lw=0.5)
    vb.cota_h(-g.XE, g.XE, -g.YE, -6)
    vb.cota_h(-(g.XE - 40), g.XE - 40, -g.YE, -12)
    vb.cota_h(-g.XE, g.NB_X0, g.YE, 5)
    vb.cota_h(g.NB_X0, g.NB_X1, g.YE, 5)
    vb.cota_v(-g.YE, g.YE, g.XE, 6)
    vb.cota_v(-(g.YE - 40), g.YE - 40, g.XE, 14)
    vb.texto(-g.XE - 8, 0, "FACE 3", rotation=90, fontsize=5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            vb.texto(sx * (g.XE - 40), sy * (g.YE - 40) - 18, "c/ freio" if sx < 0 else "s/ freio", fontsize=4.5)

    itens = [
        ("1", "1", "Tampa (faces 1 a 5)", "Compensado 8 mm + laminado TX preto", f"{g.EL:g} x {g.EW:g} x {g.EH:g} (ext.)"),
        ("2", "1", "Base (face 6)", "Compensado 10/11 mm + laminado TX preto", f"{g.EL:g} x {g.EW:g} x {g.BASE_T:g}"),
        ("3", "1", "Divisória do porta-cabo", "Compensado 6 mm", f"{2 * g.YI:g} x {g.IH:g}"),
        ("4", "1", "Forro face 1 (topo)", "Polietileno expandido 30 mm", f"{g.DIV_X0 - g.XI0:g} x {2 * g.YI:g}"),
        ("5", "1", "Forro face 3 (frente)", "Polietileno expandido 30 mm", f"{2 * g.YI:g} x {g.IH - g.CALCO:g}"),
        ("6", "2", "Forro faces 2 e 4", "Polietileno expandido 30 mm", f"{g.DIV_X0 - g.XI0 - g.CALCO:g} x {g.IH - g.CALCO:g}"),
        ("7", "1", "Forro da divisória (com rebaixo)", "Polietileno expandido 30 mm", f"{2 * (g.YI - g.CALCO):g} x {g.IH - g.CALCO:g}"),
        ("8", "1", "Tampa do porta-cabo (folga 0,5, chanfro 3x45°)", "Compensado 8 mm + laminado", f"{g.COMP - 1:g} x {2 * g.YI - 1:g} x {g.TAMPA_PC:g}"),
        ("8a", "2", "Bloco do porta-cabo", "Compensado 8 mm (sobra)", f"{g.BLOCO_DIM[0]:g} x {g.BLOCO_DIM[1]:g} x {g.BLOCO_T:g}"),
        ("8b", "2", "Ímã de neodímio N35 em disco (na tampa do porta-cabo)", "NdFeB N35", "Ø15 x 3"),
        ("8c", "2", "Disco de aço adesivo (sob os blocos)", "Aço, adesivo 3M 300LSE", "Ø20 x 0,5"),
        ("9", "1", "Apoio sob o nobreak", "EVA 10 mm", "400 x 190"),
        ("10", "1 jg", "Perfil macho/fêmea de fechamento", "Alumínio", f"perímetro {2 * (g.EL + g.EW):g}"),
        ("11", "8", "Cantoneira em L", "Alumínio 25 mm", "arestas verticais e do topo"),
        ("12", "8", "Canto bola", "Metal cromado", ""),
        ("13", "4", "Fecho borboleta embutido GR", "Metal cromado", "1 por face lateral"),
        ("14", "2", "Alça de metal com mola", "Metal cromado", "faces 3 e 5"),
        ("15", "2", "Rodízio Colson Black 41 mm c/ freio GLPBF 1.5/8 BP E", "PVC, placa 60 x 43, 30 kg", "face 3"),
        ("16", "2", "Rodízio Colson Black 41 mm s/ freio GLPB 1.5/8 BP E", "PVC, placa 60 x 43, 30 kg", "face 5"),
        ("17", "16", "Parafuso passante + porca travante", "Aço zincado", "fixação dos rodízios"),
    ]
    x, y = 30, 160
    col = (0, 10, 22, 95, 170)
    f.ax.text(x, y + 6, "LISTA DE MATERIAIS", fontsize=8, weight="bold")
    for j, h in enumerate(("Item", "Qtd", "Descrição", "Material", "Medidas (mm)")):
        f.ax.text(x + col[j], y, h, fontsize=6.5, weight="bold")
    for i, linha in enumerate(itens):
        yy = y - 5 - i * 4.6
        for j, v in enumerate(linha):
            f.ax.text(x + col[j], yy, v, fontsize=6)
        f.ax.plot([x, x + 215], [yy - 1.4, yy - 1.4], color="#bbbbbb", lw=0.3)

    img = plt.imread(os.path.join(IMG, "preview_tampa_levantada_corte.png"))
    f.ax.imshow(img, extent=(300, 400, 110, 110 + 100 * img.shape[0] / img.shape[1]))
    f.ax.text(350, 104, "TAMPA LEVANTADA, EM CORTE (ilustrativa)", fontsize=6.5, ha="center")
    f.salvar()


def folha6(pdf, sol):
    f = Folha(pdf, "Porta-cabo: tampa de madeira, ímãs, folga e chanfro", 6, "1:1 e 8:1")
    VERM = "#c0392b"
    xm = (g.COMP_X0 + g.XI1) / 2
    y0, y1 = -g.YI + g.FOLGA_PC, g.YI - g.FOLGA_PC
    v0, v1 = g.COMP_X0 + g.FOLGA_PC - xm, g.XI1 - g.FOLGA_PC - xm
    ch = g.CHANFRO_PC

    # (a) tampa do porta-cabo vista de cima, 1:1 (u = Y, v = X - centro)
    va = Vista(f, 160, 210, 1.0, "TAMPA DO PORTA-CABO: VISTA DE CIMA (lado interno), 1:1", (160, 268))
    va.ret(y0, y1, v0, v1, lw=1.0, fill=True, fc="#f3e9d6")
    va.ret(y0 + ch, y1 - ch, v0 + ch, v1 - ch, lw=0.6, ec=VERM)
    rd = g.IMA_REBAIXO[0]
    rx = ry = rd
    bx, by = g.BLOCO_DIM
    for i, (cx, cy) in enumerate(g.PC_IMAS):
        cv = cx - xm
        va.circ(cy, cv, rd / 2, fill=True, fc="#b8bcc2", lw=0.6)
        va.texto(cy + (22 if cy < 0 else -22), cv, f"ímã {i + 1}\nØ15 x 3", fontsize=5)
        sx = 1 if cx < xm else -1
        sy = 1 if cy < 0 else -1
        bu0 = -g.YI if sy > 0 else g.YI - by
        bv0 = g.COMP_X0 - xm if sx > 0 else g.XI1 - bx - xm
        va.ret(bu0, bu0 + by, bv0, bv0 + bx, ls="--", lw=0.5, ec="#555555")
    for px, py in g.PC_PRESSAO:
        u, v = py, px - xm
        x, y = va.P(u, v)
        f.ax.plot([x - 4, x + 4], [y - 4, y + 4], color=VERM, lw=1.2)
        f.ax.plot([x - 4, x + 4], [y + 4, y - 4], color=VERM, lw=1.2)
    xp, yp = va.P(g.PC_PRESSAO[0][1], g.PC_PRESSAO[0][0] - xm)
    f.ax.annotate("X = ponto de pressão\n(sem batente)", (xp, yp), (xp - 40, yp + 22), fontsize=6, color=VERM,
                  ha="center", arrowprops=dict(arrowstyle="-", lw=0.5, color=VERM))
    cyA, cvA = g.PC_IMAS[0][1], g.PC_IMAS[0][0] - xm
    cyB, cvB = g.PC_IMAS[1][1], g.PC_IMAS[1][0] - xm
    va.cadeia_h([y0, cyA - ry / 2, cyA + ry / 2], v0, -7)
    va.cadeia_h([cyB - ry / 2, cyB + ry / 2, y1], v1, 6)
    va.cadeia_v([v0, cvA - rx / 2, cvA + rx / 2], y0, -7)
    va.cadeia_v([cvB - rx / 2, cvB + rx / 2, v1], y1, 7)
    va.cota_h(y0, y1, v0, -16, texto=f"{y1 - y0:g}")
    # eixo de giro: diagonal entre os centros dos ímãs, e braço do ponto de pressão
    pa, pb = va.P(cyA, cvA), va.P(cyB, cvB)
    f.ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="#1f4e79", lw=0.8, ls=(0, (8, 2, 2, 2)))
    xm_, ym_ = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    f.ax.text(xm_ + 18, ym_ + 3, "eixo de giro (diagonal dos ímãs)", fontsize=6, color="#1f4e79", rotation=15)
    px0, py0 = va.P(g.PC_PRESSAO[0][1], g.PC_PRESSAO[0][0] - xm)
    dx, dy = pb[0] - pa[0], pb[1] - pa[1]
    t = ((px0 - pa[0]) * dx + (py0 - pa[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = pa[0] + t * dx, pa[1] + t * dy
    f.ax.annotate("", (fx, fy), (px0, py0), arrowprops=dict(arrowstyle="<|-|>", lw=0.6, color="#1f4e79", mutation_scale=6))
    braco = math.hypot(px0 - fx, py0 - fy)
    f.ax.text((fx + px0) / 2 + 2, (fy + py0) / 2, f"braço ≈ {braco:.0f} mm", fontsize=6, color="#1f4e79")
    va.cota_v(v0, v1, y1, 18, texto=f"{v1 - v0:g}")
    va.texto(-70, v1 + 6, "lado da face 5", fontsize=5.5)
    va.texto(-20, v0 - 9, "lado da divisória", fontsize=5.5)
    xa, ya = va.P(10, v1 - ch)
    f.ax.annotate("chanfro 3 x 45° em todo o contorno (lado de cima)", (xa, ya), (xa, ya + 16), fontsize=6.5,
                  color=VERM, weight="bold", ha="center", arrowprops=dict(arrowstyle="-", lw=0.5, color=VERM))

    # (b) corte S-S pelo ímã 1, 1:1 (u = -Y, v = Z), meia seção do lado da face 2
    xs = g.PC_IMAS[0][0]
    axb = f.fig.add_axes([28 / 420, 92 / 297, 160 / 420, 56 / 297])
    axb.set_xlim(-10, 150)
    axb.set_ylim(56, 112)
    axb.set_aspect("equal")
    axb.axis("off")
    vb = Vista(f, 0, 0, 1)
    vb.ax = axb
    corte(vb, sol, "X", xs, "Y", "Z", sinal_u=-1)
    vb.cota_v(g.Z_BASE, g.Z_TAMPA_PC, 2, -6, texto=f"{g.TAMPA_PC:g}")
    vb.texto(40, g.Z_BASE + 5.5, f"tampa do porta-cabo (compensado {g.TAMPA_PC:g})", fontsize=5, color="black",
             bbox=dict(fc="white", ec="none", pad=0.5))
    vb.ax.annotate("ímã 1", vb.P(-cyA, g.Z_TAMPA_PC - 1.7), vb.P(-cyA - 25, g.Z_TAMPA_PC + 14), fontsize=5,
                   arrowprops=dict(arrowstyle="-", lw=0.4))
    vb.ax.annotate("placa de aço 0,5", vb.P(-cyA + 10, g.Z_TAMPA_PC + 0.25), vb.P(-cyA + 5, g.Z_TAMPA_PC + 22),
                   fontsize=5, arrowprops=dict(arrowstyle="-", lw=0.4))
    vb.texto(-cyA, g.Z_TAMPA_PC + 4.5, f"bloco {g.BLOCO_T:g}", fontsize=5)
    vb.texto(133, g.Z_BASE + 25, "face 2", fontsize=5, rotation=90)
    vb.texto(60, g.Z_BASE - 6, "base (face 6)", fontsize=5)
    vb.ax.add_patch(Circle(vb.P(127.75, g.Z_BASE + 8), 7, fill=False, ec=VERM, lw=1.0))
    vb.texto(127.75, g.Z_BASE + 18.5, "E", fontsize=8, color=VERM, weight="bold")
    f.ax.text(108, 152, f"CORTE S-S PELO ÍMÃ 1 (X = {xs:g}), 1:1", fontsize=7.5, weight="bold", ha="center")

    # (c) detalhe E, 8:1
    axc = f.fig.add_axes([200 / 420, 64 / 297, 112 / 420, 80 / 297])
    axc.set_xlim(122, 136)
    axc.set_ylim(g.Z_BASE, g.Z_BASE + 10)
    axc.set_aspect("equal")
    axc.axis("off")
    vc = Vista(f, 0, 0, 1)
    vc.ax = axc
    corte(vc, sol, "X", xs, "Y", "Z", sinal_u=-1)
    ue = g.YI - g.FOLGA_PC
    vc.cota_h(ue, g.YI, g.Z_BASE + 4, -1.2, texto="0,5", tam=7)
    vc.cota_h(ue - ch, ue, g.Z_BASE + 6, -0.7, texto="3", tam=7)
    vc.cota_v(g.Z_TAMPA_PC - ch, g.Z_TAMPA_PC, ue, -4.6, texto="3", tam=7)
    vc.texto(ue - 2.4, g.Z_BASE + 2.5, "tampa do\nporta-cabo", fontsize=6, bbox=dict(fc="white", ec="none", pad=1))
    vc.texto(g.YI + 4, g.Z_BASE + 4, "parede\nface 2", fontsize=6, bbox=dict(fc="white", ec="none", pad=1))
    caixa_txt = dict(boxstyle="round,pad=0.3", fc="white", ec=VERM, lw=0.8)
    vc.ax.annotate("FOLGA 0,5 mm\npor lado", vc.P(g.YI - 0.25, g.Z_BASE + 7), vc.P(g.YI + 4, g.Z_BASE + 9.5),
                   fontsize=7, color=VERM, weight="bold", ha="center", bbox=caixa_txt,
                   arrowprops=dict(arrowstyle="-|>", lw=0.8, color=VERM, mutation_scale=8))
    vc.ax.annotate("CHANFRO 3 x 45°", vc.P(ue - 1.5, g.Z_TAMPA_PC - 1.5), vc.P(ue - 6.5, g.Z_TAMPA_PC - 5),
                   fontsize=7, color=VERM, weight="bold", ha="center", bbox=caixa_txt,
                   arrowprops=dict(arrowstyle="-|>", lw=0.8, color=VERM, mutation_scale=8))
    f.ax.add_patch(Rectangle((197, 61), 118, 87, fill=False, ec=VERM, lw=1.4))
    f.ax.text(256, 151, "DETALHE E (8:1): FOLGA E CHANFRO EM DESTAQUE", fontsize=7.5, weight="bold", ha="center",
              color=VERM)

    # (d) funcionamento
    x0 = 322
    f.ax.text(x0, 168, "FUNCIONAMENTO", fontsize=7.5, weight="bold")
    linhas = [
        "1. Tampa de compensado 8 mm com laminado",
        "    na face externa, rente à borda da tampa.",
        "2. Folga de 0,5 mm por lado: vão 256 x 70,",
        "    tampa 255 x 69 mm.",
        "3. Chanfro 3 x 45° nas arestas de cima (lado",
        "    interno): deixa a tampa girar sem travar.",
        "4. Dois ímãs N35 Ø15 x 3 mm colados com epóxi",
        "    em rebaixos Ø15,4 x 3,2 mm, junto a cantos",
        "    opostos, longe da linha de centro.",
        "5. Discos de aço Ø20 x 0,5 mm (cortados da placa",
        "    50 x 38) sob 2 blocos de 25 x 25 mm. Só o",
        "    disco toca a tampa: contato pequeno = pivô.",
        "6. Para retirar: aperte um ponto X (cerca de",
        "    0,5 a 0,9 kg). A tampa gira no eixo dos ímãs",
        "    e o canto oposto desce; puxe por ele.",
        "7. Testar a força com amostra dos ímãs.",
        "Tracejado na vista de cima: blocos fixos",
        "    acima da tampa (placa de aço por baixo).",
    ]
    for i, l in enumerate(linhas):
        f.ax.text(x0, 160 - i * 4.6, l, fontsize=6.1, va="top")
    f.notas([
        "NOTAS",
        "1. Madeira: tampa 8 mm, base 10/11 mm, divisória 6 mm (custo-benefício, ver projeto).",
        "2. Cotas da tampa do porta-cabo já descontam a folga de 0,5 mm por lado.",
        "3. Ímã e placa: dados dos anúncios; força real a confirmar em teste.",
    ], y=50)
    f.salvar()


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    perspectiva(os.path.join(IMG, "preview_fechado.png"))
    perspectiva(os.path.join(IMG, "preview_tampa_levantada_corte.png"), dz=300, zmax=820, azim=-60, elev=20,
                ocultar=("face2", "Forro_PE30_face2", "Cantoneira", "Canto_bola_sup", "Fecho_borboleta_face2",
                         "Tampa_face1", "Forro_PE30_face1", "Perfil_aluminio_macho", "Porta_cabo_bloco_1"))
    log("imagens de perspectiva geradas")
    sol = solidos(g.montar())
    with PdfPages(PDF) as pdf:
        folha1(pdf, sol)
        folha2(pdf, sol)
        folha3(pdf, sol)
        folha4(pdf)
        folha5(pdf, sol)
        folha6(pdf, sol)
        info = pdf.infodict()
        info["Title"] = "Desenho técnico: case para nobreak NHS NSYS K 3kVA"
        info["Author"] = "Criação original (Claude) para o projeto nobreak_box"
    log(f"PDF gerado: {PDF}")
