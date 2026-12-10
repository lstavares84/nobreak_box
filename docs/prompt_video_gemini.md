<!-- versão 1.1 | 2026-12-10 18:30 UTC | calços de PE 30 mm e apoio de EVA; altura 383/468 mm -->

# Prompt para vídeo do produto no Gemini

Prompt de **criação original**, baseado no projeto do case ([projeto_case.md](projeto_case.md)) e no modelo 3D ([cad/](../cad/README.md)).

## Como usar

Os geradores de vídeo do Gemini costumam criar **clipes curtos, de cerca de 8 segundos**. Por isso o prompt tem duas partes:

1. **Bloco A, contexto fixo:** descreve o produto. Cole o bloco A **junto com cada cena**, para o visual não mudar de um clipe para o outro.
2. **Bloco B, cenas:** 7 cenas de cerca de 8 segundos. Gere uma por vez (bloco A + uma cena) e junte os clipes num editor de vídeo.

Se quiser um único vídeo curto, use o **bloco C**, que resume tudo numa cena só.

⚠️ Anexe as imagens `cad/img/preview_fechado.png` e `cad/img/preview_tampa_levantada_corte.png` como referência de formato e proporção, se o Gemini aceitar imagem no pedido.

## Bloco A: contexto fixo (cole em todas as cenas)

```text
# Bloco A | versão 1.1 | 2026-12-10 | contexto fixo do produto

Crie um vídeo fotorrealista de apresentação de produto, em estilo de comercial de equipamento profissional,
com qualidade cinematográfica, 4K, proporção 16:9, 24 quadros por segundo.

PRODUTO: um hard case de transporte (flight case) feito sob medida para um nobreak (UPS) do tipo torre.
O case tem DUAS PARTES:
1) BASE COM RODÍZIOS: uma plataforma retangular baixa, de 15 mm de espessura, revestida em laminado preto
   texturizado, com borda de perfil de alumínio escovado e cantos de metal cromado arredondados (cantos bola).
   Embaixo, 4 rodízios giratórios de 2 polegadas (50 mm) com roda de poliuretano preto fosco e garfo de aço
   zincado. Os 2 rodízios da frente têm pedal de freio. Em cima da base há uma placa de EVA preto de
   10 mm, onde o nobreak fica apoiado.
2) TAMPA ÚNICA (topo e 4 laterais): uma caixa sem fundo, em compensado revestido de laminado preto
   texturizado (textura fina, levemente fosca), que desce por cima do nobreak e encaixa na base.
   Detalhes externos:
   - cantoneiras de alumínio escovado em L, de 25 mm, em todas as arestas verticais e do topo;
   - 8 cantos de metal cromado arredondados (4 em cima da tampa e 4 na base);
   - perfil de alumínio na junção entre a tampa e a base;
   - 4 fechos tipo borboleta cromados, embutidos, um no centro de cada lateral, na linha de junção;
   - 2 alças de metal cromado com mola, uma em cada face menor (frente e traseira), perto do topo.
   Interior da tampa: forro de espuma de polietileno cinza claro de 10 mm em todas as faces, e calços de
   espuma de polietileno cinza escuro de 30 mm (faixas verticais largas nas laterais, 2 faixas transversais
   no topo, 2 faixas estreitas na frente).
   Perto da face traseira, uma divisória de compensado forma um compartimento estreito, aberto por baixo,
   onde fica guardado o cabo de força enrolado.

PROPORÇÕES (manter sempre): o case fechado é um bloco retangular estreito e comprido.
Medidas externas da tampa: 562 mm de comprimento x 276 mm de largura x 383 mm de altura.
Altura total com rodízios: cerca de 468 mm (mais ou menos na altura do joelho de um adulto).
A largura é cerca de metade do comprimento. A altura é cerca de 2/3 do comprimento.

NOBREAK (dentro do case): equipamento torre, gabinete metálico preto fosco, 400 mm de profundidade,
190 mm de largura e 330 mm de altura. Na frente: painel com grade de ventilação vertical e um pequeno
display LCD retroiluminado em azul com botões. Na traseira: 2 ventoinhas, 6 tomadas brasileiras de 3 pinos
e conectores de comunicação. NÃO mostre logotipos, marcas ou textos legíveis no nobreak nem no case.

CABO: cabo de força preto grosso, destacável nas duas pontas, com plugue macho brasileiro de 3 pinos numa
ponta e conector fêmea na outra.

AMBIENTE PADRÃO: estúdio limpo com piso de concreto polido cinza escuro e fundo infinito cinza grafite.
Luz principal suave e difusa vinda de cima à esquerda, luz de recorte quente por trás destacando as bordas
de alumínio, reflexos discretos nos cromados. Profundidade de campo rasa nos planos de detalhe.

ESTILO DE CÂMERA: movimentos lentos, estáveis e suaves (dolly, slider, órbita lenta), sem cortes bruscos
dentro do clipe. Cor neutra, contraste moderado, aparência premium e industrial.

ÁUDIO: trilha eletrônica minimalista, leve e moderna, em volume baixo. Efeitos sonoros reais e nítidos:
clique metálico dos fechos, rodar macio dos rodízios no piso, leve zumbido das ventoinhas.
Narração (quando indicada) em português do Brasil, voz masculina ou feminina calma, tom profissional.

EVITAR: logotipos, marcas, textos na tela gerados pela IA, pessoas com rosto visível, mãos deformadas,
dedos extras, peças que mudam de forma ou cor entre os quadros, case com proporção de cubo ou de mala
de rodinhas de viagem, alça telescópica, rodas grandes, nobreak deitado, faíscas, fumaça, fogo,
ambiente sujo, câmera tremida.
```

## Bloco B: cenas (gere uma por vez, sempre com o bloco A antes)

```text
# Bloco B | versão 1.1 | 2026-12-10 | cenas de cerca de 8 segundos

CENA 1 | ABERTURA (8 s)
O case fechado está parado no centro do estúdio, em penumbra. Uma faixa de luz percorre lentamente a
tampa da esquerda para a direita, revelando a textura do laminado preto, as cantoneiras de alumínio e os
cantos cromados. A câmera faz uma órbita lenta de 45 graus ao redor do case, na altura do topo,
terminando em vista três quartos da frente. Som: um grave suave e o início da trilha.
Narração: "Proteção sob medida para quem leva energia a sério."

CENA 2 | RODÍZIOS E FREIO (8 s)
Plano baixo, câmera quase no nível do piso, ao lado de um rodízio da frente. Uma mão (só mão e punho,
com luva de trabalho preta) empurra o case devagar, que rola de forma suave sobre o piso de concreto.
O case para. A ponta de um sapato preto pressiona o pedal de freio do rodízio, que trava com um clique.
Foco nítido na roda de poliuretano e no garfo de aço. Som: rodar macio e o clique do freio.
Narração: "Rodízios de duas polegadas, dois com freio, para mover e travar com segurança."

CENA 3 | FECHOS (8 s)
Plano de detalhe na junção entre a tampa e a base, numa das laterais longas. Uma mão com luva abre o
fecho borboleta cromado: gira a borboleta, solta o gancho, e o fecho abre com um clique metálico.
Corte suave dentro do mesmo movimento de câmera para uma visão mais aberta mostrando os 4 fechos,
um em cada lateral. Profundidade de campo rasa, reflexos no cromado.
Narração: "Quatro fechos borboleta embutidos travam a tampa na base."

CENA 4 | TAMPA SUBINDO E INTERIOR (8 s)
Vista três quartos de frente, um pouco acima. Duas mãos com luvas seguram as alças cromadas das faces
menores e levantam a tampa verticalmente, devagar, até cerca de 30 cm acima. Revela-se o nobreak preto
de pé sobre a base, com a placa de EVA preto embaixo. Dentro da tampa suspensa veem-se o forro de espuma
cinza claro e os calços de espuma cinza escuro que encostavam no nobreak. A tampa sai de quadro para cima.
Som: leve atrito de espuma e um "whoosh" suave.
Narração: "Por dentro, calços de espuma de trinta milímetros seguram e protegem o equipamento."

CENA 5 | COMPARTIMENTO DO CABO (8 s)
Plano médio da parte de trás da base, atrás do nobreak. Sobre a base, na faixa estreita entre a traseira
do nobreak e a borda, está o cabo de força preto enrolado, preso com uma fita de velcro, com os dois
plugues ao lado. Uma mão com luva solta o velcro, pega o conector fêmea e o encaixa na entrada de energia
na traseira do nobreak, perto da base. A câmera sobe devagar mostrando as tomadas e as ventoinhas.
Narração: "O cabo de força viaja num compartimento próprio e fica pronto para ligar."

CENA 6 | EM OPERAÇÃO (8 s)
A tampa está no chão ao lado, de cabeça para baixo. O nobreak está ligado sobre a base com rodízios,
display azul aceso e luz de status verde, cabos pretos conectados na traseira. A câmera faz um dolly lento
para trás, mostrando o conjunto inteiro, com bastante espaço livre atrás e dos lados do nobreak.
Partículas de ar muito sutis (efeito de fluxo de ar) saindo pela traseira, sem exagero.
Som: zumbido leve e constante das ventoinhas.
Narração: "Em operação, a tampa fica fora, e o nobreak respira livremente."

CENA 7 | ENCERRAMENTO (8 s)
O case está fechado de novo, travado, em vista três quartos de frente, com iluminação de estúdio completa
e um leve reflexo no piso polido. A câmera faz um push-in lento até enquadrar o case por inteiro no
centro. Os cromados brilham uma vez com um reflexo de luz passando. Fundo escurece levemente no final.
Som: a trilha termina com um acorde suave.
Narração: "Case em duas partes: base com rodízios e tampa acolchoada. Pronto para a estrada."
```

## Bloco C: versão única e curta (opcional)

```text
# Bloco C | versão 1.0 | 2026-12-10 | vídeo único de cerca de 8 segundos (cole o bloco A antes)

Em um único plano contínuo de cerca de 8 segundos: a câmera começa baixa, perto de um rodízio da frente,
enquanto o case fechado rola devagar e para; a câmera sobe numa órbita lenta de 90 graus até a vista três
quartos de frente, mostrando as cantoneiras de alumínio, os cantos cromados, um fecho borboleta e uma alça
com mola. No final, duas mãos com luvas levantam a tampa alguns centímetros, revelando o nobreak preto
com display azul aceso sobre a base. Som: rodar macio, clique do fecho e trilha eletrônica suave.
Narração em português do Brasil: "Proteção sob medida: base com rodízios e tampa acolchoada."
```

## Dicas para ajustar o resultado

- Se o case sair com formato de mala de viagem, repita no início da cena: "flight case retangular de madeira laminada preta com cantoneiras de alumínio, sem alça telescópica".
- Se aparecer logotipo ou texto, acrescente: "superfícies lisas, sem nenhuma marca, logotipo ou texto".
- Se as proporções mudarem entre clipes, use a mesma imagem de referência em todas as cenas e mantenha o bloco A idêntico.
- O vídeo é ilustrativo e gerado por IA. Ele não substitui o desenho técnico nem o modelo 3D para a fabricação.
