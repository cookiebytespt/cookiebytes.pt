---
ref: luxcar               # shared with the English version (_portfolio/luxcar.md)
title: LuxCar
client: Lavagem automóvel · Vila Praia de Âncora
kind: Site e marcações online
year: 2026
status: wip             # live | wip
order: 4
description: Um site de uma página para um serviço de lavagem automóvel onde o cliente escolhe os serviços, vê o preço na hora e marca um horário livre que vai direto para o Google Calendar do dono. Já está feito e a correr numa pré-visualização; falta o domínio luxcar.com.pt e abrir os primeiros horários.
progress: 70            # % shown on the "baking progress" bar (wip only)
progress_note: Site e marcações feitos · lançamento em luxcar.com.pt a seguir
mock: luxcar
highlights:
  - Estimativa na hora à medida que se escolhem os serviços, com preços de pacote (exterior + interior fica mais barato do que os dois em separado), calculada pelo mesmo código na página e no servidor.
  - Marcações lidas em tempo real do Google Calendar: o dono abre horários ao criar um evento "Disponível", e cada marcação aparece como um evento com os dados do cliente.
  - Preços, durações, pacotes e regras de marcação ficam no Vercel Global Config, por isso mudam sem novo deploy.
  - Emails de confirmação pelo Resend, WhatsApp opcional pela Meta Cloud API, e o site todo em português, espanhol, francês e inglês, em modo claro ou escuro conforme o telemóvel.
stack:
  - HTML · CSS · JS estáticos
  - Vercel Functions
  - Vercel Global Config
  - Google Calendar API
  - Resend
  - PT / ES / FR / EN
---

A LuxCar lava carros: exteriores, interiores desde uma aspiração rápida a uma limpeza a fundo, e lavagem de chassis. As marcações eram feitas mensagem a mensagem, o que queria dizer muitos "quanto custa?" e "tem vaga no sábado?" antes de haver alguma coisa marcada.

## O que construímos

Uma única página, sem passo de build. O cliente escolhe um ou mais serviços, vê a estimativa a atualizar, escolhe um dia e uma hora que estão mesmo livres, e deixa o nome e um email ou telemóvel. É essa a marcação toda.

Por trás, três pequenas funções na Vercel fazem o trabalho: uma serve os preços, outra lê os horários livres do Google Calendar, e a terceira volta a confirmar o preço e o horário antes de escrever a marcação no calendário e enviar email ao cliente e ao dono. O dono não tem de entrar em nada novo: abrir o sábado de manhã para marcações é criar um evento "Disponível" no calendário, e cancelar uma marcação é apagá-la.

## Em que ponto está

O site e as marcações estão feitos, testados e publicados numa pré-visualização, já ligados ao Google Calendar. Antes do lançamento: apontar o luxcar.com.pt, verificar o domínio para o envio de emails, abrir os primeiros horários e trocar os "fotos em breve" por fotografias reais de antes e depois.
