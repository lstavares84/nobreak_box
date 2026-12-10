<!-- versão 1.0 | 2026-12-10 15:16 UTC | levantamento inicial das especificações -->

# Especificações do nobreak: NHS NSYS Série K Online 3kVA

Levantamento feito em 2026-12-10 para servir de base ao projeto do case.

- **Modelo:** Nobreak NSYS SERIE K Online (3kVA/6x9Ah/220V/220V/RS232/EPO/USB(Slot))
- **Código NHS:** 92.O1.K03310
- **EAN:** 7908889501515
- **Formato:** torre, gabinete metálico preto

## Fontes

| ID | Fonte | Observação |
|----|-------|------------|
| [F1] | [Ficha técnica oficial NHS (PDF, 16/11/2026)](https://nhs.com.br/wp-content/uploads/2026/11/ficha-102267132-2badf02f.pdf) | Fonte principal |
| [F2] | [Manual técnico oficial NHS, Torre 3k-10k (PDF)](https://nhs.com.br/wp-content/uploads/2026/11/manual-102267132-f40f19fe.pdf) | Apêndice A.1, seções 1.2 e 2.2.2 |
| [F3] | [Página do produto na NHS](https://nhs.com.br/produto/nobreak-nsys-serie-k-online-3kva-6x9ah-220v-220v-rs232-epo-usbslot-2/) | Links para F1 e F2 |
| [F4] | [Anúncio KaBuM 92.O1.K03310](https://www.kabum.com.br/produto/1038216/nobreak-nhs-nsys-serie-k-online-3kva-6x9ah-220v-rs232-epo-usb-slot-preto-92-o1-k03310) | Fonte secundária (loja) |

## 1. Dimensões e peso (o que importa para o case)

| Item | Valor | Fonte |
|------|-------|-------|
| Largura | **190 mm** | F1, F2 |
| Profundidade (comprimento) | **400 mm** | F1, F2 |
| Altura | **330 mm** | F1, F2 |
| Peso líquido | **22,9 kg** (F1, F4) / 22,5 kg (F2) | ver divergências |
| Área ocupada | aprox. 0,076 m² (190 x 400 mm) | cálculo próprio |
| Embalagem (A x L x P) | 407 x 298 x 566 mm | F1 |
| Peso com embalagem | 24 kg | F1, F4 |
| Gabinete | Metálico, preto, IP20 | F1 |

> Atenção: a NHS escreve "Comprimento" para a medida frente/fundo. No manual a ordem é L x P x A = 190 x 400 x 330 mm.

## 2. Ventilação e térmica

| Item | Valor | Fonte |
|------|-------|-------|
| Ventilação | **Forçada, saída na traseira** (2 ventoinhas no painel traseiro, controle inteligente de rotação) | F1, F2 (fig. 2.2.2) |
| Entrada de ar | Frontal (painel frontal com aletas, ver fig. 2.2) | F2 (inferido da figura) |
| Afastamento mínimo traseira/laterais | **300 mm a 500 mm** de paredes ou equipamentos | F2, seção 1.2 |
| Temperatura de trabalho | -5 °C a +40 °C (recomendado 20 °C a 25 °C) | F2 |
| Umidade | 0 a 95% sem condensação (recomendado cerca de 50%) | F1, F2 |
| Temperatura de armazenamento | 5 °C a 40 °C | F1 |
| Ruído | ≤ 55 dBA a 1 m | F1, F2 |
| Inclinação máxima | < 5°, piso plano e sem vibração | F2 |
| Posição | **Nunca deitado** (transporte e uso sempre na vertical) | manual NHS linha NSYS |
| Calor dissipado (estimado) | aprox. 172 W (aprox. 590 BTU/h) a 2700 W de carga com 94% de eficiência | **cálculo próprio**, não informado pelo fabricante |

Cálculo próprio do calor: perdas = P_saída x (1/η - 1) = 2700 x (1/0,94 - 1) ≈ 172 W. Somar cerca de 20 a 30 W na recarga das baterias. Em modo ECO (97%) cai para cerca de 85 W.

## 3. Painel traseiro (fig. 2.2.2 do manual, F2)

De cima para baixo:

- **Topo esquerdo:** porta RS232 e conector EPO.
- **Topo direito:** porta USB (padrão) e slot inteligente opcional (SNMP / RS485 / contato seco).
- **Lado esquerdo, meio:** 2 ventoinhas de exaustão (cooling fan).
- **Lado direito, meio:** 6 tomadas de saída (4 de 10 A e 2 de 20 A, padrão NBR 14136).
- **Base esquerda:** conector de bateria externa (engate rápido).
- **Base direita:** entrada de energia (tomada/cabo de entrada) e protetor de sobrecorrente (disjuntor rearmável).

Painel frontal: display LCD e botões (ON, OFF, SELECT etc.).

## 4. Elétrica

| Item | Valor | Fonte |
|------|-------|-------|
| Potência | 3000 VA / 2700 W (FP 0,9) (F2, F4); a ficha F1 informa 3000 VA / 3000 W (FP 1,0) | ver divergências |
| Tecnologia | On Line dupla conversão, alta frequência, DSP, sem transformador | F1 |
| Entrada | 220 V monofásica, faixa 120 a 295 V, 45 a 66 Hz | F1 |
| Derating | 75% abaixo de 175/176 Vca; 50% abaixo de 154/155 Vca | F1, F2 |
| Conexão de entrada | Cabo CA com plugue 20 A NBR 14136 | F1 |
| Disjuntor de entrada recomendado | 32 A (corrente máxima 18 A) | F2, seção 3.2.1 |
| Saída | 220 V ±1%, selecionável 208/220/230/240 V, senoidal | F1 |
| Tomadas de saída | 4 x 10 A + 2 x 20 A | F1 |
| Comutação rede/bateria | 0 ms | F1 |
| Eficiência | ≥ 94% (rede), ≥ 97% (ECO) | F1 |
| Sobrecarga | até 130% por 1 min; até 150% por 1 s; acima disso 200 ms | F2 |

## 5. Baterias

| Item | Valor | Fonte |
|------|-------|-------|
| Banco interno | 6 x 12 V 9 Ah VRLA, 72 V | F1 |
| Autonomia | aprox. 3 min a plena carga | F2 |
| Recarga | 1 A; recuperação em menos de 10 h | F1, F2 |
| Expansão | Conector de bateria externa (engate rápido) com cabo 84.C0.001321 | F1, F2 |
| Módulos externos compatíveis | MBFP 6x9Ah 72V (94.MB.007203); MBFG 6x17/18Ah 72V (94.MB.007202); MBMV 6x45Ah 72V (94.MB.007200) | F1 |

## 6. Comunicação

USB (padrão), RS232, EPO; slot opcional SNMP/RS485/contato seco; adaptador Ethernet externo 94.C0.000014 (opcional). Software PGE. (F1, F2)

## 7. Divergências entre fontes

1. **Potência/FP:** F1 diz 3000 W (FP 1,0); F2 e F4 dizem 2700 W (FP 0,9). Para o projeto térmico uso o pior caso coerente com a eficiência (2700 W é o valor do manual técnico).
2. **Peso:** 22,9 kg (F1, F4) contra 22,5 kg (F2). Uso **22,9 kg** (maior) para dimensionar o case.
3. **Expansão de bateria:** F4 (loja) diz "sem conexão para expansão"; F1 e F2 (fabricante) mostram conector de bateria externa. Vale a informação do fabricante.

⚠️ Confira com uma trena as medidas reais do seu aparelho (incluindo pés, puxadores e o raio de curvatura do cabo e dos plugues na traseira) antes de cortar qualquer material.

## 8. Requisitos derivados para o case (proposta inicial, criação original)

Estes números são **sugestão minha**, derivados dos dados acima, e ainda precisam ser validados:

- Medidas internas mínimas: 190 x 400 x 330 mm + folga de 10 mm nas laterais e topo.
- Folga traseira para plugues e cabos: no mínimo 100 mm (plugues NBR 14136 com cabo dobrado).
- Exaustão traseira desobstruída, já que o fabricante pede 300 a 500 mm livres atrás e nas laterais. Um case fechado precisa de duto ou exaustor auxiliar dimensionado para cerca de 170 a 200 W.
- Entrada de ar frontal livre (grade ou abertura na frente do painel).
- Acesso ao display e aos botões frontais (janela ou porta).
- Base para pelo menos 25 kg com margem (sugestão: dimensionar para 40 kg) e, se tiver rodízios, com trava.
- Manter o nobreak sempre na vertical.
