---
ref: sonoff-tx-ultimate-esphome
layout: post
title: "Pusemos ESPHome em 21 interruptores de parede — e ensinámos-lhes uns truques novos"
description: Todos os interruptores de parede da casa são Sonoff TX Ultimate. Passámos os 21 do firmware original eWeLink para ESPHome com o TX-Ultimate-Easy e pusemos o painel tátil, o anel de LEDs e o motor de vibração a trabalhar — luzes de presença noturna, controlo dos estores e um toque longo que sabe do alarme.
category: tech
emoji: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-0.12em" fill="none" stroke="#8B4F1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8.5 9.5v5M15.5 9.5v5"/></svg>'
read_time: 7 min de leitura
lede: Os interruptores desta casa são Sonoff TX Ultimate — painéis quadrados de vidro tátil, com um anel de LEDs à volta e um pequeno motor de vibração lá dentro. São 21, para as luzes e para os estores. Estão no Home Assistant desde o primeiro dia, através do firmware da própria Sonoff. No início de dezembro abrimo-los um a um e pusemos ESPHome em todos. Isto é o que mudou, e o que os interruptores fazem agora que antes não conseguiam.
author_emoji: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-0.12em" fill="none" stroke="#8B4F1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8.5 9.5v5M15.5 9.5v5"/></svg>'
author_note: O Rocky confirmou que a luz âmbar da noite chega para encontrar a taça da água às 3 da manhã. A Cookie pede que fique registado que sentar-se em cima do interruptor também abre os estores.
---

## O ponto de partida: 21 interruptores com o firmware da Sonoff

O TX Ultimate é um bom equipamento. Frente em vidro, toque capacitivo, até três relés por trás, um anel de LEDs RGB à volta, um besouro e um motor de vibração para dar resposta ao toque. Nesta casa há **21**:

- **15 nas luzes** — cozinha, sala, quartos, casas de banho, escritório, hall, lavandaria, as luzes de fora;
- **6 nos estores** — sala, escritório, closet, quarto de hóspedes e dois no quarto principal.

De origem trazem o firmware da Sonoff e falam com a app **eWeLink**. O Home Assistant chegava-lhes através de uma integração Sonoff e, para ligar e desligar uma luz, chegava.

Só que o equipamento conseguia fazer muito mais. Estava tudo lá — a faixa tátil que sabe onde se pôs o dedo, o anel de LEDs, o motor de vibração — e quase nada disso se usava a partir do Home Assistant. Os interruptores eram um relé com uma bonita frente de vidro.

<div class="divider">🍪 🍪 🍪</div>

## O firmware: ESPHome, com o TX-Ultimate-Easy

Por dentro, o TX Ultimate é um **ESP32**. Isso quer dizer que pode correr **[ESPHome](https://esphome.io/)** — e já existe um projeto que faz o trabalho difícil todo: o **[TX-Ultimate-Easy](https://github.com/edwardtfn/TX-Ultimate-Easy)**, do edwardtfn. Conhece o controlador tátil, os relés, o anel de LEDs e o motor de vibração, e transforma tudo isso em entidades normais do Home Assistant.

O que cada interruptor nos dá agora, diretamente pela API do ESPHome:

- **Cada toque, como um evento próprio** — por botão: toque, duplo toque, toque longo, mais deslizar para a esquerda e para a direita e multitoque. Só ligamos os que usamos.
- **Uma ação configurável por botão**, escolhida no Home Assistant: alternar um relé, abrir um estore, fechar um estore, ou nada.
- **O anel de LEDs como uma luz** — o anel inteiro ou cada lado, com cor e efeitos.
- **Um Modo Noturno** com cor própria, que também pode silenciar a vibração, o som e os LEDs dos relés.
- **Uma entidade de estore a sério** nos interruptores dos estores, com os tempos de abrir e fechar guardados no próprio interruptor.

E, como é ESPHome, os 21 atualizam-se sem fios juntamente com tudo o resto que já temos em ESPHome — hoje estão todos no TX-Ultimate-Easy 2026.11.3.

### A gravação

Pôr o ESPHome pela primeira vez obriga a abrir o interruptor. Sai a frente, sai a placa, e o ESP32 é gravado por série: quatro fios no conector da placa — alimentação, massa, TX e RX — até um adaptador USB-série em cima da secretária.

<figure style="max-width: 420px;">
  <img src="/assets/blog/sonoff-tx-ultimate-esphome/flashing.jpg" alt="A placa do Sonoff TX Ultimate fora da moldura, numa secretária de madeira, com quatro fios ligados ao conector série">
  <figcaption>Um dos 21, fora da parede e ligado para a primeira gravação.</figcaption>
</figure>

Isto faz-se uma vez por interruptor. A partir daí, todas as atualizações vão por Wi-Fi.

<div class="divider">🍪 🍪 🍪</div>

## Trocar 21 interruptores sem estragar a casa

Esta foi a parte em que tivemos mais cuidado. A casa tem muitas automações que mexem nestes interruptores: luzes por presença, as regras do sol para os estores, o Boa Noite, o alarme a apagar as luzes. Trocar o firmware quer dizer que cada interruptor volta como um **dispositivo novo, com entidades novas**.

O que nos salvou foi um hábito deste outono: **as automações nunca falam diretamente com um relé**. Cada circuito de luz tem a sua própria entidade de luz, cada divisão tem um grupo de luzes, e cada estore tem um grupo de estore com os seus próprios nomes para a voz. Automações, dashboards e voz apontam todos para esses. Por isso, na maioria dos interruptores, a troca foi só apontar o grupo para a entidade nova — e as automações nem deram por isso.

Os poucos sítios que precisaram de mudar foram os que usavam algo que o firmware antigo tinha e que o ESPHome faz de outra maneira — sobretudo as luzes da noite, mais abaixo.

<div class="divider">🍪 🍪 🍪</div>

## O que os interruptores fazem agora

### Luz de presença noturna no próprio interruptor

À noite, a casa não acende as luzes do teto quando alguém se levanta. Na sala e na casa de banho, quando a casa está em modo *a dormir* e há presença no escuro, o Home Assistant liga antes o **Modo Noturno** dos interruptores: o anel de LEDs inteiro acende num âmbar quente, a cerca de um quarto da intensidade.

- Na **casa de banho**, é o interruptor da casa de banho.
- Em baixo, acendem juntos os interruptores do **estore da sala, da parede do fundo, da cozinha e das luzes da sala** — o suficiente para atravessar a sala e encontrar as escadas.

A cor está guardada no interruptor, por isso fica sempre igual. E enquanto o Modo Noturno está ligado, o interruptor **não vibra** ao toque — ninguém leva um zumbido às 3 da manhã. Quando a casa acorda, as luzes da noite apagam-se e as regras normais de presença voltam a mandar.

### Os interruptores dos estores

Cada interruptor de estore tem três zonas de toque, e configurámo-las da mesma forma em todo o lado:

- **Esquerda** — abrir.
- **Direita** — fechar.
- **Meio, um toque** — parar, no próprio interruptor.

Os tempos de percurso do estore (na sala, 28 segundos a abrir e 27 a fechar) estão guardados no interruptor, por isso ele sabe mais ou menos onde está o estore mesmo sem o Home Assistant.

E continuam a dar-se bem com as **regras do sol**: quando se mexe um estore à mão na parede, o Home Assistant percebe que foi uma pessoa e não uma automação, e deixa esse estore onde o puseram até à manhã seguinte.

### Um toque longo que sabe do alarme

O botão do meio do interruptor do estore da sala tem mais uma função. Um **toque longo** abre o estore — e, se o alarme estiver ligado, desliga-o primeiro.

Esta tinha de ser cuidadosa:

- Só desliga o modo **noite ou casa**, e só se um de nós estiver em casa. Um alarme em modo ausente ou férias **nunca** se desliga a partir de um interruptor.
- Se o alarme continuar ligado depois disso, o estore fica fechado, e o registo diz porquê.
- Desligar o alarme corre a mesma rotina do painel do alarme, por isso as portas destrancam-se como sempre.

Uma pequena lição da primeira versão: começámos por ouvir os eventos em bruto do interruptor, e a automação nunca disparava. Mudá-la para o **sensor de toque longo** do botão — uma entidade que o TX-Ultimate-Easy cria para cada botão, desligada por omissão — tornou-a fiável. Usem a entidade, não o evento.

### Primeiro, um interruptor

Tudo isto é extra. Os **botões dos relés alternam o relé localmente**, no próprio interruptor, com ou sem Home Assistant. Os LEDs de baixo mostram se o relé está ligado, e o painel dá uma vibração curta a cada toque. Se o servidor estiver em baixo, um interruptor de luz continua a ser um interruptor de luz.

<div class="divider">🍪 🍪 🍪</div>

## O que tirámos disto

- **O equipamento sempre foi capaz.** A faixa tátil, os LEDs e o motor de vibração estavam lá desde o primeiro dia. Era o firmware que os prendia.
- **Apoiar-se em bons ombros.** O [TX-Ultimate-Easy](https://github.com/edwardtfn/TX-Ultimate-Easy) fez a parte difícil. Obrigado, edwardtfn.
- **Pôr uma camada entre as automações e os dispositivos.** Grupos e auxiliares transformaram 21 trocas de dispositivo numa alteração pequena, em vez de reescrever a casa.
- **Usar a entidade, não o evento.** O nosso toque longo só ficou fiável quando passou a disparar num sensor em vez de num evento em bruto.
- **Mantê-lo um interruptor.** O controlo local dos relés garante que nenhuma das partes espertas deixa alguém às escuras.

Têm interruptores que podiam fazer mais, ou uma casa para preparar para eles? [Fazemos instalações, cablagem e integrações](/#contact) — gravação incluída.
