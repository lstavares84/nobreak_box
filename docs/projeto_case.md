<!-- versão 1.7 | 2026-12-11 02:15 UTC | madeira 11 mm em todas as peças; porta-cabo com tampa de madeira, folga 0,5, chanfro 3 x 45° e 2 ímãs 40 x 30 x 3 na diagonal -->

# Projeto do case: base com rodízios + tampa única

Proposta inicial, **criação original** a partir dos dados do nobreak ([especificacoes_nobreak.md](especificacoes_nobreak.md)) e dos materiais que a Som Case usa nos produtos do site dela.

## 1. Conceito

O case tem duas partes, usando a numeração de faces do sketch:

| Parte | Faces | Função |
|-------|-------|--------|
| **Base** | 6 | Chapa com rodízios por baixo. O nobreak fica em cima dela o tempo todo, inclusive em operação. |
| **Tampa** | 1, 2, 3, 4, 5 | Peça única, acolchoada por dentro. Desce por cima do nobreak só para transporte e trava na base com 4 fechos. |

Orientação do nobreak no case: a profundidade do nobreak (400 mm) fica ao longo de **L**, a largura (190 mm) ao longo de **W** e a altura (330 mm) ao longo de **H**. Assim:

- **Face 3** = frente do nobreak (display e entrada de ar).
- **Face 5** = traseira do nobreak (tomadas, ventoinhas e conectores).
- **Faces 2 e 4** = laterais do nobreak.
- **Face 1** = topo.

Em operação a tampa fica fora, então a ventilação (entrada frontal, exaustão traseira) não é prejudicada. ⚠️ **Nunca ligue o nobreak com a tampa colocada.** A exaustão é de cerca de 170 W de calor e a espuma isola tudo.

## 2. Dimensões propostas (cálculo próprio)

Medidas do nobreak usadas (ficha técnica e manual oficiais da NHS): **largura 190 mm, comprimento (profundidade) 400 mm, altura 330 mm**. No sketch: L = 400, W = 190, H = 330.

Madeira: a Som Case informou que todas as peças de madeira têm **11 mm** (revisão 1.7). Medidas calculadas com forro de polietileno de 30 mm, apoio de EVA de 10 mm (seção 2.1) e porta-cabo (seção 2.2):

| Item | Cálculo | Valor |
|------|---------|-------|
| Interno da tampa, W | 190 + 2 x 30 (forro PE) + 2 x 3 (folga) | **256 mm** |
| Interno da tampa, L | 30 (forro frente) + 3 + 400 + 3 + 30 (forro) + 11 (divisória) + 70 (porta-cabo) | **547 mm** |
| Interno da tampa, H | 10 (apoio EVA) + 330 + 3 + 30 (forro do topo) | **373 mm** |
| Externo da tampa (madeira de 11 mm) | | **278 x 569 x 384 mm** |
| Base | mesma pegada da tampa, 278 x 569 mm, chapa de 11 mm + perfil | 11 mm |
| Altura total com rodízio de 2" | 70 + 11 + 384 | **cerca de 465 mm** |
| Peso total estimado com nobreak e cabo | | **cerca de 35 kg** |

A folga de 3 mm por lado serve para a tampa deslizar sobre o nobreak sem arrastar o forro.

### 2.1 Acolchoamento (revisão 1.5)

Materiais informados pela Som Case em 10/12/2026, por WhatsApp (mensagem repassada por você): **polietileno expandido (PE)** de 10 mm e de 30 mm e **EVA de 30 mm**.

Decisão (revisão 1.5): **um só forro, de PE 30 mm**. O PE de 10 mm foi eliminado.

- **Forro de PE 30 mm na face inteira** do topo (face 1), da frente (face 3), das laterais (faces 2 e 4) e da divisória, do lado do nobreak. Folga de 3 mm até o nobreak.
- Carga estática estimada (cálculo próprio): cerca de 0,25 psi nas laterais e 0,4 psi no topo. É um pouco mais macio que os calços de 120 mm da revisão anterior, mas fica dentro da faixa usual do PE expandido.
- **Rebaixo de 10 mm** no forro da divisória, sobre as tomadas e a entrada CA da traseira do nobreak, que saem de 4 a 6 mm. Sem ele, a espuma ficaria apertada contra os plugues. ⚠️ A posição do rebaixo é aproximada (figura do manual): confira no seu nobreak.
- **Apoio de EVA de 10 mm** sob o nobreak (400 x 190 mm). Dá alguma proteção nos impactos verticais e quase não afunda com o nobreak apoiado o tempo todo.
- ⚠️ Pergunte à Som Case a densidade (kg/m³) do PE de 30 mm e do EVA.

### 2.2 Porta-cabo (revisão 1.7)

O cabo de entrada é destacável nas duas pontas e viaja guardado no **porta-cabo**, atrás do nobreak, dentro da tampa. Proposta (criação original sobre o esboço que você enviou):

- **Divisória de compensado de 11 mm**, fixa na tampa, paralela à face 5, da borda inferior até o topo.
- Vão livre de **70 mm** (sem forro), na largura interna de 256 mm.
- **Tampa do porta-cabo em compensado de 11 mm** com laminado na face externa, **rente à borda da tampa do case**.
- **Folga de 0,5 mm por lado**: vão de 256 x 70 mm e tampa de **255 x 69 mm**. Madeira sem folga incha com a umidade e trava.
- **Chanfro de 3 x 45°** nas arestas de cima (lado interno, não aparece por fora). Sem ele, uma peça rígida trava ao girar: pelo meu cálculo, girar só 10° no sentido dos 70 mm pediria quase 1 mm a mais de espaço.
- **2 ímãs N35 de 40 x 30 x 3 mm** colados com epóxi em rebaixos de 30,4 x 40,4 x 3,2 mm na face de cima da tampa, em **cantos opostos** (diagonal), como no seu esboço.
- **2 placas de aço adesivas de 50 x 38 x 0,5 mm** (adesivo 3M 300LSE) como contrapeça, coladas sob **2 blocos de compensado de 11 mm** (45 x 55 mm) fixos nos mesmos cantos. Os blocos também são o batente que deixa a tampa rente.
- **Para retirar:** levante a tampa do case, vire-a e aperte um dos **cantos sem bloco (X)**. A tampa gira na diagonal dos ímãs, que funcionam como dobradiça, e o canto oposto desce. Puxe por ele.
- O cabo sobe junto com a tampa. A base fica livre atrás do nobreak.
- No desenho do conjunto, a **folha 6** mostra a tampa em 1:1, um corte pelo ímã e o **detalhe 8:1 da folga e do chanfro em destaque**. No caderno de peças, a **P-10** traz o mesmo detalhe.

Força dos ímãs (estimativa própria): o anúncio do ímã não informa a força. Ímãs N35 de 3 mm com face menor (40 x 10 e 30 x 10 mm) são vendidos com cerca de 5 kg em aço grosso; para 40 x 30 mm estimo 7 a 10 kg. Com placa de aço de só 0,5 mm a força cai bastante (a placa satura), mas a necessidade é de cerca de 1 kg (tampa de uns 0,12 kg mais o cabo). ⚠️ **Teste com uma amostra** antes de fabricar.

Verificação do vão (cálculo próprio, com dados presumidos): um cabo de 1,8 m com cerca de 12 mm de diâmetro, enrolado em oval de cerca de 200 x 300 mm, ocupa cerca de 24 mm de espessura. Os plugues de 20 A têm cerca de 35 a 45 mm. O vão de 70 mm deixa folga.

⚠️ Meça o seu cabo: comprimento, diâmetro e as 3 medidas de cada plugue.

⚠️ Antes de fechar as medidas com a Som Case, meça o seu nobreak com trena (largura, profundidade e altura, incluindo as grades das ventoinhas e os plugues da traseira).

### Por que a base é plana e não uma bandeja

Pela figura do painel traseiro do manual (cálculo meu sobre a escala da figura), a **tomada de entrada fica a cerca de 40 mm do chão** e o **conector de bateria externa a cerca de 65 mm**. Uma bandeja com bordas de 30 a 50 mm (como as "tampas de 5 cm" dos racks da Som Case) atrapalharia ligar esses cabos em operação. Por isso a proposta é:

- base **plana**, com o perfil de encaixe só na borda (o perfil macho e fêmea padrão da Som Case);
- um **apoio de EVA de 10 mm** em cima da base, sob o nobreak, que também evita que ele escorregue;
- opcional: 2 batentes baixos (até 10 mm) nas laterais, só para centralizar o nobreak.

### 2.3 Modelo 3D

O modelo 3D paramétrico (assembly e peças em STEP) e o desenho técnico em PDF ([cad/desenho_tecnico.pdf](../cad/desenho_tecnico.pdf)) estão na pasta [cad/](../cad/README.md). O caderno com subconjuntos e peças cotadas é o [cad/desenho_pecas.pdf](../cad/desenho_pecas.pdf).

## 3. Materiais da Som Case (levantados no site dela)

Levantamento feito em 2026-12-10 em cerca de 290 páginas de produto do site [somcase.com.br](https://www.somcase.com.br/). O que eles usam:

| Item | Opções encontradas | Exemplo |
|------|-------------------|---------|
| Estrutura | Compensado de **6 mm, 8 mm ou 10 mm** revestido em **Laminado TX** (preto ou "Vintage") | [Rack 6U EMB10](https://www.somcase.com.br/cases-pro-audio/rack/hard-case-rack-6u-amplificadores-potencias-emb10) usa 8 mm |
| Perfil de fechamento | **Alumínio macho e fêmea** de 6, 8 ou 10 mm (natural ou black) | |
| Cantoneira | Alumínio em L de 15 mm ou 25 mm (natural ou black) | |
| Cantos | Metal cromado: canto bola, canto quadrado | |
| Fechos | **Borboleta cromado** (externo ou embutido, tamanho PQ ou GR), engate rápido, fecho com chave | |
| Alças | Metal externa, metal externa com mola, **embutida retrátil**, emborrachada, anatômica plástica | |
| Rodas | "4 Rodas Giratórias (2 com trava)", "4 Rodas Giratórias 360°" | [Caixa Marshall 412](https://www.somcase.com.br/cases-music-line/cubo-amplificadores/hard-case-caixa-marshall-412) |
| Acabamento interno | **Espuma de alta densidade** de 5 mm ou 10 mm; espuma + carpete; bloco de espuma para recorte; espuma "poli" | |
| Outros | Batentes de borracha antiderrapantes, mata-juntas, grade de ventilação, gavetas com corrediça | |

Produtos mais parecidos com o seu (estrutura de 10 mm com rodas), com os pesos informados pela Som Case:

| Produto | Estrutura | Rodas | Interno (L x P x A) | Peso |
|---------|-----------|-------|---------------------|------|
| [Caixa Marshall 412](https://www.somcase.com.br/cases-music-line/cubo-amplificadores/hard-case-caixa-marshall-412) | 10 mm, perfil 10 mm, cantoneira 25 mm | 4 giratórias, 2 com trava | 80 x 40 x 80 cm (externo) | 15,0 kg |
| [Mark Audio LMK15 C/ Roda](https://www.somcase.com.br/cases-pro-audio/caixa-de-som/hard-case-caixa-de-som-mark-audio-lmk15-individual-c-roda) | 10 mm, perfil 10 mm, cantoneira 25 mm | 4 giratórias, 2 com trava | 65 x 57,2 x 43,6 cm | 10,9 kg |
| [Baú 100x50x50 com rodas](https://www.somcase.com.br/cases-bau-e-utilitarios/bau-para-acessorios/hard-case-bau-acessorios-100x50x50-com-rodas-emb10) | 10 mm, perfil 10 mm, cantoneira 25 mm, espuma 10 mm | 4 giratórias 360° | 100 x 50 x 50 cm | 16,9 kg |

**Observações:**
- O site não cita EVA nem espuma de 15 mm. A Som Case confirmou por WhatsApp que usa **PE expandido de 10 mm** no acabamento e **EVA de 30 mm** em calços (veja a seção 2.1).
- O site não informa o diâmetro nem a carga das rodas que eles usam.

### Especificação sugerida para o seu case

- Estrutura de **11 mm** revestida em Laminado TX preto (padrão informado pela Som Case para todas as peças de madeira).
- Perfil macho e fêmea de **10 mm** em alumínio na junção tampa e base.
- Cantoneira em L de **25 mm** e 8 cantos de metal cromado (canto bola).
- **4 fechos borboleta cromados embutidos tamanho GR**, um em cada face lateral (2, 3, 4 e 5), ou 2 nas faces 2 e 4 se preferir menos fechos.
- **2 alças**: veja a seção 5.
- Interno da tampa com **forro único de PE 30 mm** (faces 1, 2, 3, 4 e divisória), apoio de EVA de 10 mm sob o nobreak e porta-cabo com tampa de madeira de 11 mm (seções 2.1 e 2.2).
- Base de **11 mm** para fixar os rodízios com **parafuso passante, arruela larga e porca travante**, não com parafuso de madeira.

## 4. Parecer sobre o rodízio Colson 43 mm de plástico (30 kg)

Não consegui abrir a página da Leroy Merlin (o site bloqueia acesso automatizado com captcha). Então a análise usa os dados do nome do produto: **roda de plástico, 43 mm, sem freio, até 30 kg** (presumo que seja por rodízio).

### Carga

Peso estimado do case (cálculo próprio): tampa cerca de 4 kg de compensado + base cerca de 1 kg + ferragens, perfis e alças cerca de 3,5 kg + espuma e rodízios cerca de 1 kg, ou seja, **cerca de 10 kg**. Isso bate com o LMK15 da Som Case (10,9 kg, maior que o seu). Somando o nobreak: **cerca de 33 kg no total**.

| Situação | Carga por rodízio |
|----------|-------------------|
| 4 rodízios apoiados | cerca de 8 kg |
| 3 rodízios apoiados (piso irregular) | cerca de 11 kg |
| 3 rodízios com impacto x2 (soleira, degrau, rampa) | cerca de 22 kg |

Na carga, o de 30 kg **atende**, mas com pouca margem para impacto.

### Problemas do rodízio escolhido

1. **Diâmetro pequeno (43 mm):** trava em soleira, junta de piso, cabo no chão e rampa de veículo. A parada brusca é perigosa porque o case é **estreito e alto**: o tombamento lateral começa com cerca de 21° de inclinação (cálculo próprio: bitola de 198 mm e centro de gravidade a cerca de 251 mm do chão).
2. **Roda de plástico duro:** faz barulho, risca piso e passa toda a vibração para o nobreak e as baterias.
3. **Não tem versão com freio na mesma referência:** você quer 2 com trava, então teria de misturar modelos de alturas diferentes, e o case ficaria desnivelado.

### Recomendação

Trocar por rodízio **giratório de 2" (50 mm), com placa, roda de poliuretano ou gel (borracha termoplástica), carga a partir de 40 kg por rodízio, na mesma linha com e sem freio** (para ter a mesma altura). Exemplos encontrados em pesquisa (não verifiquei as fichas completas):

- Colson série GEL 2" com freio e placa, 40 kg ([Loja do Mecânico](https://www.lojadomecanico.com.br/produto/594915/42/492/rodizio-giratorio-2-pol-com-freio-serie-gel-placa-40kg-glpf-210-gel-fp-colson-8126)), mais a versão sem freio da mesma série.
- Schioppa GL210-PN-FP, PU 50 mm com freio, até 80 kg (citado na Loja do Mecânico).

Se o case for andar na rua, em estacionamento ou subir rampa de carro, prefira **3" (75 mm)**. Isso aumenta a altura total em cerca de 25 mm.

A alternativa mais simples é **pedir os rodízios à própria Som Case**. Eles já fazem "4 Rodas Giratórias (2 com trava)" em cases de 15 a 20 kg e montam com a fixação certa. ⚠️ Pergunte o diâmetro e a carga das rodas deles.

Outras dicas:
- Coloque os rodízios **com freio na face 3** (frente), que é a mais acessível com o pé. O manual pede o nobreak em piso sem vibração e com inclinação menor que 5°, então trave sempre em operação.
- Empurre o case **no sentido do comprimento (L)**. Nesse sentido o tombamento só começa com cerca de 44° de inclinação.

## 5. Alças: onde colocar

Recomendo as 2 alças nas **faces 3 e 5** (extremidades), do tipo **metal externa com mola**:

- Para duas pessoas levantarem 33 kg, as alças nas pontas são as mais equilibradas.
- A alça **embutida** ocupa cerca de 25 a 30 mm para dentro e bateria no display (face 3) e nos conectores traseiros (face 5). A externa não invade o interior.
- Quem levanta pela tampa ergue o conjunto todo pelos 4 fechos. Os fechos borboleta GR aguentam isso, mas ⚠️ confira se estão bem fechados antes de levantar.

Se preferir alças nas faces 2 e 4 (laterais longas), dá para usar as embutidas retráteis, mas o transporte por uma só pessoa fica ruim, porque o case tem só 278 mm de largura.

## 6. Pontos em aberto

1. Medição real do nobreak (⚠️ trena).
2. ~~Espessura da espuma~~: resolvido, forro único de PE 30 mm + apoio de EVA 10 mm. Falta conferir o rebaixo da divisória e a densidade das espumas.
3. Rodízio: 2" ou 3", e se compra separado ou pela Som Case.
4. Alças nas faces 3 e 5 (externas) ou 2 e 4 (embutidas).
5. ~~Espaço para o cabo~~: porta-cabo de 70 mm com tampa de madeira de fixação magnética (seção 2.2). Falta medir o cabo e os plugues (⚠️ trena) e testar a força dos ímãs.
