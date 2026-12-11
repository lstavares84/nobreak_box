<!-- versão 1.5 | 2026-12-11 14:15 UTC | espessuras 8/10-11/6 mm; ímãs Ø15 x 3 -->

# Modelo 3D do case

Modelo **paramétrico e simplificado** (criação original), gerado em Python com [CadQuery](https://cadquery.readthedocs.io/). As peças têm as medidas de [docs/projeto_case.md](../docs/projeto_case.md). Ferragens, rodízios, nobreak e cabo são representações simplificadas, não modelos dos fabricantes.

## Arquivos

| Arquivo | Conteúdo |
|---------|----------|
| `nobreak_case_assembly.step` | Assembly completo com o case fechado (68 sólidos com nome e cor) |
| `nobreak_case_tampa_levantada.step` | Mesmo assembly com a tampa 300 mm acima, para ver o interior |
| `parts/*.step` | Cada peça em um arquivo separado (63 arquivos) |
| `desenho_tecnico.pdf` | Desenho técnico A3, 6 folhas (a 6ª é o porta-cabo, com folga e chanfro em destaque): vistas, cortes com o nobreak, nobreak cotado, forro e porta-cabo, base e lista de materiais |
| `desenho_pecas.pdf` | Caderno de desenhos A3, 18 folhas: índice, conjunto geral, subconjuntos (tampa, porta-cabo, base) com vista explodida e lista, 12 peças cotadas e itens comprados |
| `gerar_modelo.py` | Script que gera os arquivos STEP |
| `desenho_tecnico.py` | Script que gera o desenho do conjunto |
| `desenho_pecas.py` | Script que gera o caderno de peças (vistas com remoção de linhas ocultas) |
| `img/` | Imagens de conferência |

## Estrutura do assembly

```text
Case_Nobreak_NSYS_K_3kVA
├── TAMPA_faces_1_a_5
│   ├── Tampa_face1_topo ... Tampa_face5_traseira  (compensado 8 mm + laminado TX)
│   ├── Forro_PE30_face1_topo, face2, face3, face4, divisoria (PE 30 mm, face inteira)
│   ├── Porta_cabo_divisoria                        (compensado 6 mm)
│   ├── Porta_cabo_tampa_madeira                    (compensado 8 mm, folga 0,5 mm, chanfro 3 x 45°)
│   ├── Porta_cabo_ima_* (2, Ø15 x 3), Porta_cabo_placa_aco_* (2, Ø20 x 0,5), Porta_cabo_bloco_* (2)
│   ├── Perfil_aluminio_macho_tampa
│   ├── Cantoneira_* (8), Canto_bola_sup_* (4)
│   ├── Fecho_borboleta_face2 ... face5 (4)
│   └── Alca_metal_mola_face3, face5
├── BASE_face_6
│   ├── Base_chapa (10/11 mm), Perfil_aluminio_femea_base, Apoio_EVA_10mm
│   ├── Canto_bola_inf_* (4)
│   └── Rodizio_2pol_com_freio_f2/f4 e Rodizio_2pol_sem_freio_t2/t4
└── REFERENCIA_nobreak_e_cabo
    ├── Nobreak_NSYS_K_3kVA_corpo, display, ventoinhas, tomadas, entrada CA
    └── Cabo_forca_enrolado + 2 plugues
```

Eixos: X = comprimento (face 3, frente, em X negativo), Y = largura, Z = altura, chão em Z = 0. Unidade: mm.

## Como abrir no Autodesk Viewer

1. ⚠️ Baixe `nobreak_case_assembly.step` (e, se quiser, `nobreak_case_tampa_levantada.step`) do GitHub: abra o arquivo no repositório e clique em **Download raw file**.
2. ⚠️ Acesse [viewer.autodesk.com](https://viewer.autodesk.com/), entre com sua conta Autodesk e clique em **Upload new file**.
3. ⚠️ Escolha o arquivo `.step`. A conversão leva de alguns segundos a poucos minutos.
4. Use **Model Browser** para ver a árvore de peças, **Explode** para afastar as peças e **Section analysis** para cortar o modelo.

## Como gerar de novo

```bash
pip install cadquery
```

```bash
python cad/gerar_modelo.py
```

```bash
python cad/desenho_tecnico.py
```

```bash
python cad/desenho_pecas.py
```

Os parâmetros (medidas do nobreak, espessuras, folgas, vão do cabo) estão no topo de `gerar_modelo.py`.

## Verificação

Verificação de interferência entre todos os pares de sólidos do assembly fechado: **0 interferências**. Caixa envolvente total, incluindo alças e fechos: 626 x 296 x 474 mm.
