---
ref: luxcar-website
layout: post
title: A LuxCar está online — uma lavagem que se marca num minuto
description: Como construímos o luxcar.com.pt — um site de uma página para um serviço de lavagem automóvel em Vila Praia de Âncora, onde o cliente escolhe os serviços, vê o preço na hora e marca um horário livre que vai direto para o Google Calendar do dono. Sem app, sem painel de administração, sem passo de build.
category: tech
emoji: 🚗
read_time: 6 min de leitura
lede: A LuxCar lava carros em Vila Praia de Âncora. Até esta semana, cada marcação começava com "quanto custa?" e "tem vaga no sábado?" numa conversa. Agora começa em luxcar.com.pt, onde o preço está no ecrã e os horários livres vêm diretamente do calendário do dono. Eis como funciona.
author_emoji: 🍪
author_note: Escrito enquanto o carro lá fora ficou exatamente tão sujo como estava. O Rocky tentou marcar um "Premium" para a cama dele. O calendário disse que não havia horários livres.
---

<figure>
  <img src="/assets/blog/luxcar/banner-pt.png" alt="LuxCar — site e marcações online, pela CookieBytes">
</figure>

## O pedido

A LuxCar é um negócio de lavagem automóvel de uma só pessoa, em Vila Praia de Âncora: interiores, exteriores, uma limpeza completa "Premium" e polimento de faróis. Antes do site, cada marcação era uma conversa. Quanto custa o interior? E com o exterior? O sábado de manhã está livre? Quando se chegava a uma hora, o dono já tinha respondido outra vez às mesmas quatro perguntas.

Por isso o objetivo era estreito de propósito: **uma página onde o cliente vê quanto custa tudo e marca uma hora que está mesmo livre**, sem o dono ter de aprender uma ferramenta nova. Ele já vive no Google Calendar do telemóvel. O site tinha de se encaixar nisso, não de o substituir.

<div class="divider">🍪 🍪 🍪</div>

## O que está na página

O [luxcar.com.pt](https://luxcar.com.pt/) é um único scroll:

- **Serviços** — Interior (15 €), Exterior (20 €), Premium (40 €: interior, exterior, tratamento de plásticos e brilho dos pneus) e Polimento de faróis (70 €). Escolhe-se um ou vários.
- **Estimativa** — o preço atualiza à medida que se escolhe, com o tempo que o serviço demora.
- **Quando?** — os próximos dias e horas livres para *essa* combinação de serviços, depois o nome e um email ou telemóvel. É essa a marcação toda.
- **Trabalhos feitos** — fotografias de antes e depois (à espera das primeiras a sério).
- **Contactos** — telefone, email, Instagram e a morada, que no telemóvel abre um pequeno menu "Abrir com" para Google Maps, Apple Maps ou Waze.

<figure>
  <img src="/assets/blog/luxcar/booking-pt.jpg" alt="A secção de marcação: Interior e Exterior escolhidos, estimativa de 30 € com 5 € de poupança, dias e horas livres e o formulário de contacto">
  <figcaption>Interior + Exterior fica a 30 € em vez de 35 €. Os dias e horas que aparecem são só aqueles onde cabe um serviço de 2h30.</figcaption>
</figure>

### Preços que fazem as contas por si

Alguns serviços ficam mais baratos juntos. Interior e Exterior em separado somam 35 €, mas juntos ficam a 30 €. Premium com polimento de faróis fica a 100 € em vez de 110 €. A estimativa mostra o total antigo riscado e um selo "Poupa", para que o desconto se veja antes de alguém o pedir.

O Premium já inclui o interior e o exterior, por isso escolhê-lo desmarca esses dois (e vice-versa). Ninguém marca e paga a mesma lavagem duas vezes por engano.

O código dos preços é um único ficheiro pequeno, e **a página e o servidor correm o mesmo ficheiro**. Quando chega uma marcação, o servidor volta a calcular o preço do zero em vez de confiar no número que o browser enviou. O que o cliente vê é o que fica no calendário.

<div class="divider">🍪 🍪 🍪</div>

## O calendário é o painel de administração

É a parte de que mais gostamos. Não há backoffice da LuxCar, não há login, não há app para instalar. O dono gere as marcações a partir do Google Calendar que já tinha:

- **Para abrir horários**, cria um evento chamado **"Disponível"** — por exemplo, sábado das 09:00 às 13:00. Eventos repetidos funcionam, por isso "todas as tardes de semana" é um só evento.
- **O site só oferece horas dentro desses eventos**, só onde o serviço cabe inteiro, com pelo menos duas horas de antecedência, até 30 dias à frente, e com 15 minutos livres à volta de tudo o resto que está no calendário. Uma consulta no médico a meio de um bloco "Disponível" simplesmente bloqueia esse tempo.
- **Cada marcação volta como um evento no calendário**, do género `Maria: Interior + Exterior (30 €)`, com o contacto do cliente, os serviços, o total e as notas na descrição, e um link de WhatsApp para confirmar com o cliente num toque.
- **Para cancelar**, apaga o evento. A hora fica livre outra vez.

Os horários livres são lidos do calendário em tempo real, e a função de marcação volta a confirmar a hora mesmo antes de escrever, por isso duas pessoas a tocar no mesmo sábado às 10:00 não ficam as duas com ela. A segunda é convidada a escolher outra hora.

Se não houver horários livres para o que a pessoa escolheu, o formulário nem aparece. Em vez disso, aparece o telefone e o WhatsApp do dono, para que uma semana cheia dê lugar a uma conversa e não a um beco sem saída.

### Emails, na língua do cliente

Depois de marcar, o cliente recebe um email de confirmação (com um convite de calendário em anexo) e o dono recebe outro, ambos enviados de `reservas@luxcar.com.pt` através do Resend. Quem deixa só o telemóvel pode ser confirmado por WhatsApp a partir do link no evento; as mensagens automáticas de WhatsApp pela Meta Cloud API já estão feitas e ficam desligadas até valer a pena pagar por elas.

<div class="divider">🍪 🍪 🍪</div>

## Quatro línguas, claro e escuro

Vila Praia de Âncora é uma vila de praia a poucos quilómetros da fronteira com Espanha, com muitos visitantes, e emigrantes de volta no verão. O site todo — página, mensagens de erro, emails e o texto do WhatsApp — está em **português, espanhol, francês e inglês**, com um seletor no topo e links `hreflang` para os motores de pesquisa.

Também segue o modo claro ou escuro do telemóvel. A versão escura, preta e dourada como o logótipo, é a que a maioria vai ver à noite.

<figure style="max-width: 360px;">
  <img src="/assets/blog/luxcar/mobile-dark-pt.jpg" alt="A LuxCar num telemóvel em modo escuro: Premium e Polimento de faróis escolhidos, estimativa de 100 € com 10 € de poupança e uma barra fixa Marcar em baixo">
  <figcaption>No telemóvel, uma barra fixa mantém o total à vista e salta para a marcação.</figcaption>
</figure>

<div class="divider">🍪 🍪 🍪</div>

## Com que é feito

| Peça | Escolha |
| --- | --- |
| Página | HTML, CSS e JavaScript simples, sem framework e sem passo de build |
| Servidor | Três pequenas Vercel Functions: preços, horários livres, marcação |
| Definições | Vercel Global Config (antes Edge Config) |
| Marcações | Google Calendar API, através de uma service account |
| Email | Resend, a partir do domínio luxcar.com.pt |
| Alojamento | Vercel, em luxcar.com.pt |

A página é um único ficheiro HTML com uma folha de estilos e alguns scripts pequenos. Três funções fazem o trabalho do lado do servidor: uma entrega os preços, outra lê os horários livres do calendário, e a terceira volta a confirmar tudo e faz a marcação.

**Os preços, as durações, os pacotes e as regras de marcação vivem no Vercel Global Config**, não no código. Mudar o preço do Interior, acrescentar um pacote ou mexer na hora limite é uma edição no painel da Vercel que entra em vigor em segundos, sem novo deploy. Se a configuração alguma vez não estiver acessível, o site usa valores por omissão sensatos em vez de partir.

Para desenvolvimento, o site corre localmente com um calendário falso, por isso o fluxo todo — escolher, estimar, marcar, emails — pode ser experimentado sem tocar no verdadeiro. As regras de preços e horários têm testes, incluindo os casos chatos: pacotes que se sobrepõem, o Premium a trocar o Interior e o Exterior, a margem de 15 minutos à volta de outros eventos, e a hora de verão em Lisboa.

<div class="divider">🍪 🍪 🍪</div>

## O que vem a seguir

O site está online e a receber marcações. Falta só a melhor parte: **fotografias reais de antes e depois** para substituir os "Fotos em breve" da galeria. Isso fica a cargo da LuxCar e de uns quantos carros bem sujos.

<div class="divider">🍪 🍪 🍪</div>

## Espreite

Marque uma lavagem em [luxcar.com.pt](https://luxcar.com.pt/), ou siga a [@luxcar.lavagem](https://www.instagram.com/luxcar.lavagem) no Instagram. O projeto também está [nos nossos projetos](/pt/portfolio/luxcar/).

Tem um negócio onde cada marcação começa com "quanto custa?" e "quando?"? [Fazemos sites como este](/pt/#contact) — preços na página, marcações no calendário que já usa.
