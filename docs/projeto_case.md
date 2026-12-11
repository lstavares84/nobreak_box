<!-- versão 1.9 | 2026-12-11 14:30 UTC | rodízio Colson Black 41 mm, placa 60 x 43, 30 kg -->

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

Madeira: a Som Case trabalha com compensado de **6, 8 e 10/11 mm**; a escolha de cada peça está na seção 2.4 (revisão 1.8). Medidas calculadas com forro de polietileno de 30 mm, apoio de EVA de 10 mm (seção 2.1) e porta-cabo (seção 2.2):

| Item | Cálculo | Valor |
|------|---------|-------|
| Interno da tampa, W | 190 + 2 x 30 (forro PE) + 2 x 3 (folga) | **256 mm** |
| Interno da tampa, L | 30 (forro frente) + 3 + 400 + 3 + 30 (forro) + 6 (divisória) + 70 (porta-cabo) | **542 mm** |
| Interno da tampa, H | 10 (apoio EVA) + 330 + 3 + 30 (forro do topo) | **373 mm** |
| Externo da tampa (compensado de 8 mm) | | **272 x 558 x 381 mm** |
| Base | mesma pegada da tampa, 272 x 558 mm, chapa de 10/11 mm + perfil | 11 mm |
| Altura total com rodízio Colson Black 41 mm | 55 (estimado) + 11 + 381 | **cerca de 447 mm** |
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

### 2.2 Porta-cabo (revisão 1.8)

O cabo de entrada é destacável nas duas pontas e viaja guardado no **porta-cabo**, atrás do nobreak, dentro da tampa. Proposta (criação original sobre o esboço que você enviou):

- **Divisória de compensado de 6 mm**, fixa na tampa, paralela à face 5, da borda inferior até o topo.
- Vão livre de **70 mm** (sem forro), na largura interna de 256 mm.
- **Tampa do porta-cabo em compensado de 8 mm** com laminado na face externa, **rente à borda da tampa do case**.
- **Folga de 0,5 mm por lado**: vão de 256 x 70 mm e tampa de **255 x 69 mm**. Madeira sem folga incha com a umidade e trava.
- **Chanfro de 3 x 45°** nas arestas de cima (lado interno, não aparece por fora). Sem ele, uma peça rígida trava ao girar.
- **2 ímãs N35 em disco Ø15 x 3 mm**, colados com epóxi em rebaixos Ø15,4 x 3,2 mm na face de cima da tampa, **junto a cantos opostos** (centro a 12 mm das bordas). Eles ficam longe da linha de centro.
- **2 discos de aço adesivos Ø20 x 0,5 mm** (cortados da placa de 50 x 38 x 0,5 mm), colados sob **2 blocos pequenos de 25 x 25 mm** (sobra de compensado de 8 mm) nos mesmos cantos. Só o disco de aço encosta na tampa; o bloco fica 0,5 mm acima.
- **Por que agora gira (revisão 1.8):** na versão anterior, os ímãs de 40 x 30 mm e os blocos de 45 x 55 mm cobriam os dois lados da diagonal e atravessavam a linha de centro, então prendiam a tampa como um grampo, sem deixar girar. Com contato pequeno só nos cantos, os 2 ímãs funcionam como **dobradiça na diagonal**.
- **Para retirar:** levante a tampa do case, vire-a e aperte um dos **cantos sem bloco (X)**. A tampa gira no eixo entre os ímãs e o canto oposto desce. Puxe por ele.
- **No transporte**, a tampa do porta-cabo fica apoiada na base do case. Os ímãs só precisam segurar quando a tampa do case é levantada (tampa de madeira mais o cabo, cerca de 1 kg).
- No desenho do conjunto, a **folha 6** mostra a tampa em 1:1 com o **eixo de giro e o braço do ponto X**, um corte pelo ímã e o **detalhe 8:1 da folga e do chanfro em destaque**. No caderno de peças, a **P-10** traz o mesmo detalhe.

Força (estimativa própria): ímãs N35 Ø15 x 3 mm são vendidos com cerca de 1,6 a 2,7 kg em aço grosso ([RS Eclipse](https://uk.rs-online.com/web/p/neodymium-magnets/6950181), [Ropro](https://www.ropro.eu/en/magneetschijfjes-15mm-diameter-3mm-dikte-n35.html)). Com disco de aço de 0,5 mm, conto com algo como 1 a 1,5 kg por ímã: segura o cerca de 1 kg necessário. O braço do ponto X até o eixo dos ímãs é de cerca de 41 mm (medido no desenho); a força para girar fica em **cerca de 0,5 a 0,9 kg** (2 x força do ímã x 7,5 mm / 41 mm). Com os ímãs grandes da versão anterior seriam mais de 5 kg, fora o travamento dos blocos. ⚠️ **Teste com amostra** antes de fabricar.

Verificação do vão (cálculo próprio, com dados presumidos): um cabo de 1,8 m com cerca de 12 mm de diâmetro, enrolado em oval de cerca de 200 x 300 mm, ocupa cerca de 24 mm de espessura. Os plugues de 20 A têm cerca de 35 a 45 mm. O vão de 70 mm deixa folga.

⚠️ Meça o seu cabo: comprimento, diâmetro e as 3 medidas de cada plugue.

⚠️ Antes de fechar as medidas com a Som Case, meça o seu nobreak com trena (largura, profundidade e altura, incluindo as grades das ventoinhas e os plugues da traseira).

### Por que a base é plana e não uma bandeja

Pela figura do painel traseiro do manual (cálculo meu sobre a escala da figura), a **tomada de entrada fica a cerca de 40 mm do chão** e o **conector de bateria externa a cerca de 65 mm**. Uma bandeja com bordas de 30 a 50 mm (como as "tampas de 5 cm" dos racks da Som Case) atrapalharia ligar esses cabos em operação. Por isso a proposta é:

- base **plana**, com o perfil de encaixe só na borda (o perfil macho e fêmea padrão da Som Case);
- um **apoio de EVA de 10 mm** em cima da base, sob o nobreak, que também evita que ele escorregue;
- opcional: 2 batentes baixos (até 10 mm) nas laterais, só para centralizar o nobreak.

### 2.4 Espessuras: custo-benefício (revisão 1.8)

Quanto mais grossa a chapa, mais cara e mais pesada. Escolha por peça (análise própria):

| Peça | Espessura | Justificativa |
|------|-----------|---------------|
| Tampa (faces 1 a 5) | **8 mm** | Não carrega o nobreak; o peso fica na base. O perfil de alumínio, as cantoneiras e os cantos enrijecem a caixa. A Som Case usa 8 mm em racks de amplificador, que são pesados. |
| Base (face 6) | **10/11 mm** | É a peça mais carregada: o nobreak, os rodízios e os impactos. Ver cálculo abaixo. |
| Divisória do porta-cabo | **6 mm** | Só separa o cabo do nobreak, sem esforço. |
| Tampa do porta-cabo | **8 mm** | Precisa caber o rebaixo de 3,2 mm do ímã e o chanfro de 3 mm. Com 6 mm sobrariam só 2,8 mm sob o ímã. |
| Blocos do porta-cabo | **8 mm** | Peças pequenas, tiradas da sobra da tampa. |

Cálculo da base (próprio, simplificado): vão de 478 mm entre os eixos dos rodízios, nobreak de 22,9 kg distribuído em 400 mm, largura de 272 mm. Momento de cerca de 15,6 N·m; com impacto de 3 vezes o peso, cerca de 47 N·m.

| Base | Tensão estática | Tensão no impacto (x3) | Flecha (carga concentrada, conservador) |
|------|-----------------|------------------------|-----------------------------------------|
| 6 mm | 9,6 MPa | 28,7 MPa | — |
| 8 mm | 5,4 MPa | 16,1 MPa | cerca de 7 mm |
| 10/11 mm | 2,8 MPa | 8,5 MPa | cerca de 3 mm |

Considerando uma resistência à flexão do compensado da ordem de 30 MPa (valor típico; depende da madeira e do fabricante), 6 mm fica no limite, 8 mm tem margem de cerca de 2 e flexiona demais, e 10/11 mm tem margem de cerca de 3,5. Por isso a base fica em 10/11 mm e o resto desce para 8 e 6 mm.

Com a tampa em 8 mm e a divisória em 6 mm, o case fica **558 x 272 mm** e cerca de **447 mm** de altura com o rodízio de 41 mm (antes 569 x 278 x 465) e um pouco mais leve.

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

- Estrutura revestida em Laminado TX preto: **tampa de 8 mm, base de 10/11 mm e divisória de 6 mm** (seção 2.4).
- Perfil macho e fêmea de **10 mm** em alumínio na junção tampa e base.
- Cantoneira em L de **25 mm** e 8 cantos de metal cromado (canto bola).
- **4 fechos borboleta cromados embutidos tamanho GR**, um em cada face lateral (2, 3, 4 e 5), ou 2 nas faces 2 e 4 se preferir menos fechos.
- **2 alças**: veja a seção 5.
- Interno da tampa com **forro único de PE 30 mm** (faces 1, 2, 3, 4 e divisória), apoio de EVA de 10 mm sob o nobreak e porta-cabo com tampa de compensado de 8 mm (seções 2.1 e 2.2).
- Base de **10/11 mm** para fixar os rodízios com **parafuso passante, arruela larga e porca travante**, não com parafuso de madeira.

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

1. **Diâmetro pequeno (43 mm):** trava em soleira, junta de piso, cabo no chão e rampa de veículo. A parada brusca é perigosa porque o case é **estreito e alto**: o tombamento lateral começa com cerca de 21° de inclinação (cálculo próprio: bitola de 192 mm e centro de gravidade a cerca de 247 mm do chão).
2. **Roda de plástico duro:** faz barulho, risca piso e passa toda a vibração para o nobreak e as baterias.
3. **Não tem versão com freio na mesma referência:** você quer 2 com trava, então teria de misturar modelos de alturas diferentes, e o case ficaria desnivelado.

### Decisão (revisão 1.9): rodízio Colson Black 41 mm

Você preferiu o rodízio **Colson série Black 1-5/8" (41 mm)**, de placa, com rolamento duplo de esferas e roda de PVC, **até 30 kg** (dados da etiqueta). O modelo com freio é o **GLPBF.1.5/8.BP.E (ref. 6047)** e o sem freio é o **GLPB.1.5/8.BP.E (ref. 6045)**. Ambos têm **placa de 60 x 43 mm** ([Loja do Mecânico, 6047](https://www.lojadomecanico.com.br/produto/594903/42/492/rodizio-giratorio-158-pol-serie-black-com-freio-placa-60x43-30kg-glpbf-158-bp-e-colson-6047); [6045](https://www.lojadomecanico.com.br/produto/594901/42/492/rodizio-giratorio-glpb158bpe-com-placa-60x43-30kg-colson-6045)). O modelo 3D e os desenhos já usam esse rodízio.

- **Resolve o problema 3:** a mesma linha tem versão com e sem freio, então as 4 rodas ficam na mesma altura.
- **Carga:** cerca de 8 kg por rodízio parado e cerca de 22 kg num impacto, abaixo dos 30 kg. Atende.
- **Continua valendo (problemas 1 e 2):** a roda é pequena e dura. Em piso liso e dentro de casa vai bem. Em soleira, cabo no chão, rua ou rampa de carro, ela pode travar e a roda dura faz barulho. Empurre devagar, sempre no sentido do comprimento, e levante pelas alças para vencer degraus.
- **Altura:** não achei a altura total publicada. O modelo usa **55 mm** (estimativa minha). ⚠️ Meça o rodízio que você tem e me passe o valor, que eu ajusto.
- **Estabilidade** (cálculo próprio, com rodízio de 55 mm): o centro de gravidade desce para cerca de 232 mm, e o tombamento lateral começa com cerca de 22° de inclinação.

### Recomendação original (antes da decisão)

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

Se preferir alças nas faces 2 e 4 (laterais longas), dá para usar as embutidas retráteis, mas o transporte por uma só pessoa fica ruim, porque o case tem só 272 mm de largura.

## 6. Pontos em aberto

1. Medição real do nobreak (⚠️ trena).
2. ~~Espessura da espuma~~: resolvido, forro único de PE 30 mm + apoio de EVA 10 mm. Falta conferir o rebaixo da divisória e a densidade das espumas.
3. ~~Rodízio~~: Colson Black 41 mm (GLPBF/GLPB 1.5/8 BP E). Falta medir a altura total (⚠️ trena).
4. Alças nas faces 3 e 5 (externas) ou 2 e 4 (embutidas).
5. ~~Espaço para o cabo~~: porta-cabo de 70 mm com tampa de madeira de fixação magnética (seção 2.2). Falta medir o cabo e os plugues (⚠️ trena) e testar a força dos ímãs.
