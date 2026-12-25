# 🏍️ Olhos na estrada

[![Olhos na estrada](guia/assets/banner.jpg)](https://inematds.github.io/olhos-na-estrada/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Olhos na estrada é um kit gratuito para quem anda de moto e usa o GPS do celular. Uma calculadora mostra quantos metros você anda sem ver a estrada cada vez que olha o celular (a 80 km/h, dois segundos são 44 metros). O guia explica o que muda com o capacete que projeta o GPS na viseira e o que ainda é promessa do fabricante. Um checklist traz as perguntas para fazer antes de comprar. Para usar, basta um navegador.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/olhos-na-estrada/guia/**

Calculadora no navegador: **https://inematds.github.io/olhos-na-estrada/kit/calculadora/**

🎬 Vídeo: https://youtube.com/shorts/ChS5jiDCXEs

## Para começar, cole este pedido na sua IA (Claude Code ou Codex)

```
Leia o repositório https://github.com/inematds/olhos-na-estrada (o README, o kit/olhos_na_estrada.py e o kit/checklist-antes-de-comprar.md). Me explique em linguagem simples o que ele faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois me pergunte a velocidade em que eu costumo andar de moto e quantos segundos eu olho o celular de cada vez, rode a conta e me diga quantos metros eu ando sem ver a estrada. Se eu estiver pensando em comprar um capacete com tela na viseira, passe o checklist comigo, item por item, e me diga o que eu ainda preciso perguntar ao vendedor. Lembre que o "até 32% mais rápido" é afirmação do fabricante, não teste independente.
```

## Quer só usar, sem instalar? · Onde baixar?

- **Sem instalar:** a [calculadora](https://inematds.github.io/olhos-na-estrada/kit/calculadora/) abre no navegador, inclusive no celular. O [checklist](kit/checklist-antes-de-comprar.md) é só ler.
- **Onde baixar:** não há instalador. O kit é este repositório: https://github.com/inematds/olhos-na-estrada

## O que se sabe do capacete com GPS na viseira

- O GT-Air 3 Smart junta o capacete da Shoei (Japão) e o sistema de tela da EyeLights (França), e foi mostrado na feira de motos de Milão.
- Projeta seta da próxima curva, velocidade e aviso de radar a cerca de 3 metros à frente; atende chamadas pela voz; conversa (intercom) com capacetes de outras marcas; bateria de 10 horas, segundo o fabricante.
- Capacete e sistema são vendidos separados; o conjunto sai por cerca de €1.199. Venda fora do Brasil; não há nada oficial sobre a chegada aqui.
- O "até 32% mais rápido" na reação é afirmação da EyeLights, não teste independente. O capacete não garante que um acidente não aconteça.

## Quanto custa

O guia, a calculadora e o checklist são grátis e abrem no navegador, sem cobrança por uso. Só se quiser que a IA conduza tudo você precisa de acesso ao Claude Code ou ao Codex: confira o preço no site oficial. O capacete é compra à parte e não é preciso para usar o kit.

- **🧠 IA:** Opcional: o Claude Code ou o Codex lê o kit, explica, roda a conta e passa o checklist com você. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** A calculadora roda no navegador. O programa em Python e os 10 testes rodam no seu computador. Usados direto por você, não gastam IA.

## O que vem no kit

Este kit serve para você descobrir quantos metros anda sem ver a estrada ao olhar o GPS no celular e saber o que perguntar antes de comprar um capacete com tela. Para isso, você recebe:

**As peças principais**

- **[Calculadora de metros sem ver](kit/calculadora/index.html)**: mostra quantos metros a moto anda enquanto você olha o celular, conforme a velocidade e o tempo que você põe nas barras.
- **[Comparação do tempo de reação](kit/calculadora/index.html)**: compara, na mesma página, os metros até começar a frear com e sem o ganho de reação que você escolher.
- **[Checklist antes de comprar](kit/checklist-antes-de-comprar.md)**: traz 7 blocos de perguntas sobre selo de segurança, tela, bateria, garantia e números do fabricante, sem indicar marca.
- **[Programa para o computador](kit/olhos_na_estrada.py)**: faz as mesmas contas no computador, com Python, e mostra uma tabela de 40 a 120 km/h com olhares de 1 a 3 segundos.

**O que vem junto**

- **[Playbook para montar o seu](PLAYBOOK.md)**: ensina a montar o mesmo kit do zero, com as pastas, as fórmulas e um pedido pronto para a sua IA criar o programa.
- **[Testes da conta](kit/test_olhos_na_estrada.py)**: confere com 10 testes se o programa do computador acerta as contas e recusa valores inválidos.

---

## Instalação técnica

**Pré-requisitos:** Python 3.8 ou mais novo (testado com Python 3.12 em Linux, 18/12/2026). Sem dependências externas.

```bash
git clone https://github.com/inematds/olhos-na-estrada
cd olhos-na-estrada/kit
python3 -m unittest -v                                   # 10 testes
python3 olhos_na_estrada.py --kmh 80 --olhar 2           # 44.4 m sem ver a estrada
python3 olhos_na_estrada.py --kmh 80 --reacao 1 --ganho 32   # 22.2 m → 15.1 m (7.1 m a menos)
python3 olhos_na_estrada.py --tabela                     # 40 a 120 km/h, olhar de 1 a 3 s
```

### Arquivos

| Arquivo | O que faz |
|---|---|
| `kit/olhos_na_estrada.py` | a conta: km/h → m/s, metros às cegas, distância de reação com e sem ganho |
| `kit/test_olhos_na_estrada.py` | 10 testes: conversão, metros às cegas, ganho de 32%, ganho zero, valores inválidos, saídas da linha de comando |
| `kit/calculadora/index.html` | a mesma conta numa página, sem instalar (em português) |
| `kit/checklist-antes-de-comprar.md` | 7 blocos de perguntas antes de comprar um capacete com tela |
| `guia/` | o guia em PT, `guia/en/` e `guia/es/` |
| `PLAYBOOK.md` | como montar este kit do zero |

### Limites da conta

- Mostra a distância até **começar** a frear, não a distância até a moto parar (essa depende de pneu, piso e freio).
- O ganho de reação é o número que você informa; o kit não confirma os 32%.

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | O vídeo do capacete com GPS na viseira é publicado no canal | vigia do explicavideo | ⚙️ script |
| 2 | O vídeo vira projeto: busca de projeto do mesmo assunto, decisão (novo) | `projeto "<assunto>"` | 🤖 `claude -p` |
| 3 | Kit: conta + testes + calculadora + checklist | `cd kit && python3 -m unittest -v` | 🤖 `claude -p` |
| 4 | Guia PT/EN/ES no padrão INEMA | `novo-guia.py olhos-na-estrada --monta` / `--idiomas` | 🤖 `claude -p` |
| 5 | Conferência do padrão e revisor independente | `pronto-para-revisar.py olhos-na-estrada` | ⚙️ script + 🤖 revisor |
| 6 | Publicar: commit + push, GitHub Pages pelo Actions | `git push` | 🤖 `claude -p` |
| 7 | Card no portal inema.club | skill `atualiza-portal` | 🤖 `claude -p` |
| 8 | Vídeos do guia entram sozinhos quando publicados | `~/projetos/guia-videos` (timer 30 min) | ⚙️ timer |
| 9 | Ajustes e aprovação | — | 🧠 sessão com o Nei |

---

Grátis no [inema.club](https://inema.club), direto na internet.
