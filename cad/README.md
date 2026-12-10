<!-- versão 1.2 | 2026-12-10 19:40 UTC | forro único PE 30 mm; fundo falso magnético de EVA -->

# Modelo 3D do case

Modelo **paramétrico e simplificado** (criação original), gerado em Python com [CadQuery](https://cadquery.readthedocs.io/). As peças têm as medidas de [docs/projeto_case.md](../docs/projeto_case.md). Ferragens, rodízios, nobreak e cabo são representações simplificadas, não modelos dos fabricantes.

## Arquivos

| Arquivo | Conteúdo |
|---------|----------|
| `nobreak_case_assembly.step` | Assembly completo com o case fechado (73 sólidos com nome e cor) |
| `nobreak_case_tampa_levantada.step` | Mesmo assembly com a tampa 300 mm acima, para ver o interior |
| `parts/*.step` | Cada peça em um arquivo separado (68 arquivos) |
| `desenho_tecnico.pdf` | Desenho técnico A3, 5 folhas: vistas, cortes com o nobreak, nobreak cotado, forro e fundo falso, base e lista de materiais |
| `gerar_modelo.py` | Script que gera os arquivos STEP |
| `desenho_tecnico.py` | Script que gera o PDF a partir da mesma geometria |
| `img/` | Imagens de conferência |

## Estrutura do assembly

```text
Case_Nobreak_NSYS_K_3kVA
├── TAMPA_faces_1_a_5
│   ├── Tampa_face1_topo ... Tampa_face5_traseira  (compensado 10 mm + laminado TX)
│   ├── Forro_PE30_face1_topo, face2, face3, face4, divisoria (PE 30 mm, face inteira)
│   ├── Divisoria_compartimento_cabo                (compensado 6 mm)
│   ├── Fundo_falso_EVA_30mm + Disco_aco_* (5)       (fundo falso sem folga)
│   ├── Ima_neodimio_face2/face4_* (4), Batente_fundo_* (2)
│   ├── Perfil_aluminio_macho_tampa
│   ├── Cantoneira_* (8), Canto_bola_sup_* (4)
│   ├── Fecho_borboleta_face2 ... face5 (4)
│   └── Alca_metal_mola_face3, face5
├── BASE_face_6
│   ├── Base_chapa_15mm, Perfil_aluminio_femea_base, Apoio_EVA_10mm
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

Os parâmetros (medidas do nobreak, espessuras, folgas, vão do cabo) estão no topo de `gerar_modelo.py`.

## Verificação

Verificação de interferência entre todos os pares de sólidos do assembly fechado: **0 interferências**. Caixa envolvente total, incluindo alças e fechos: 630 x 300 x 480 mm.
