---
ref: luxcar               # shared with the English version (_portfolio/luxcar.md)
title: LuxCar
client: Lavagem automóvel · Vila Praia de Âncora
kind: Site e marcações online
year: 2026
status: live            # live | wip
order: 4
description: Um site de uma página para um serviço de lavagem automóvel onde o cliente escolhe os serviços, vê o preço na hora e marca um horário livre que vai direto para o Google Calendar do dono. Online em luxcar.com.pt.
site_url: https://luxcar.com.pt/
mock: luxcar
highlights:
  - Estimativa na hora à medida que se escolhem os serviços, com preços de pacote (Interior + Exterior por 30 € em vez de 35 €, Premium + polimento de faróis por 100 € em vez de 110 €), calculada pelo mesmo código na página e no servidor.
  - Marcações lidas em tempo real do Google Calendar: o dono abre horários ao criar um evento "Disponível", e cada marcação aparece como um evento com os dados do cliente e um link de WhatsApp para confirmar num toque.
  - Preços, durações, pacotes e regras de marcação ficam no Vercel Global Config, por isso mudam sem novo deploy.
  - Emails de confirmação a partir do domínio luxcar.com.pt pelo Resend, WhatsApp opcional pela Meta Cloud API, e o site todo em português, espanhol, francês e inglês, em modo claro ou escuro conforme o telemóvel.
stack:
  - HTML · CSS · JS estáticos
  - Vercel Functions
  - Vercel Global Config
  - Google Calendar API
  - Resend
  - PT / ES / FR / EN
---

A LuxCar lava carros em Vila Praia de Âncora: interiores, exteriores, uma limpeza completa Premium e polimento de faróis. As marcações eram feitas mensagem a mensagem, o que queria dizer muitos "quanto custa?" e "tem vaga no sábado?" antes de haver alguma coisa marcada.

## O que construímos

O [luxcar.com.pt](https://luxcar.com.pt/) é uma única página, sem passo de build. O cliente escolhe um ou mais serviços, vê a estimativa a atualizar, escolhe um dia e uma hora que estão mesmo livres, e deixa o nome e um email ou telemóvel. É essa a marcação toda.

Por trás, três pequenas funções na Vercel fazem o trabalho: uma serve os preços, outra lê os horários livres do Google Calendar, e a terceira volta a confirmar o preço e o horário antes de escrever a marcação no calendário e enviar email ao cliente e ao dono. O dono não tem de entrar em nada novo: abrir o sábado de manhã para marcações é criar um evento "Disponível" no calendário, e cancelar uma marcação é apagá-la. Quando não há horários livres, o formulário dá lugar ao telefone e ao WhatsApp dele.

A história completa está no [artigo do blog](/pt/blog/site-luxcar-marcacoes-online/).

## Em que ponto está

Online em luxcar.com.pt desde dezembro de 2026 e a receber marcações. A seguir: fotografias reais de antes e depois no lugar dos "Fotos em breve".
