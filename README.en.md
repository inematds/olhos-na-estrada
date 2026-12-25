# 🏍️ Eyes on the Road

[![Eyes on the Road](guia/assets/banner-en.jpg)](https://inematds.github.io/olhos-na-estrada/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Eyes on the Road is a free kit for motorcyclists who use their phone for navigation. A calculator shows how many meters you travel without looking at the road each time you glance at your phone (at 80 km/h, two seconds is 44 meters). The guide explains what changes when a helmet projects GPS directions onto the visor and which benefits are still manufacturer claims. A checklist gives you questions to ask before buying. All you need is a browser.

## 📖 User guide

[Full guide with an overview and step-by-step instructions](https://inematds.github.io/olhos-na-estrada/guia/en/)

[Browser-based calculator](https://inematds.github.io/olhos-na-estrada/kit/calculadora/) (in Portuguese)

🎬 [Video](https://youtube.com/shorts/ChS5jiDCXEs)

## To get started, paste this prompt into your AI assistant (Claude Code or Codex)

```
Read the repository at https://github.com/inematds/olhos-na-estrada, including the README, kit/olhos_na_estrada.py, and kit/checklist-antes-de-comprar.md. Explain what it does in plain language. Wait for my approval before installing or changing anything. Once I approve, download the kit into a folder of mine, run the tests, and show me that they passed. Then ask how fast I usually ride and how many seconds I spend looking at my phone each time. Run the calculation and tell me how many meters I travel without looking at the road. If I'm thinking about buying a helmet with a visor display, go through the checklist with me item by item and tell me what I still need to ask the seller. Remember that “up to 32% faster” is a manufacturer claim without independent test results.
```

## Just want to use it without installing anything? · Where can I download it?

- The [calculator](https://inematds.github.io/olhos-na-estrada/kit/calculadora/) (in Portuguese) opens in your browser, including on your phone. You can also read the [checklist](kit/checklist-antes-de-comprar.md) (in Portuguese) directly.
- **Download the kit** from the [GitHub repository](https://github.com/inematds/olhos-na-estrada). There is no installer.

## What we know about the helmet with GPS in the visor

- The GT-Air 3 Smart combines a helmet from Shoei (Japan) with a display system from EyeLights (France). It was shown at the Milan motorcycle show.
- It projects the next turn arrow, speed, and speed camera alerts about 3 meters ahead. It also supports voice-controlled call answering and intercom with helmets from other brands. The manufacturer lists 10 hours of battery life.
- The helmet and display system are sold separately and cost about €1,199 together. They are sold outside Brazil, and a Brazilian launch has yet to be officially announced.
- EyeLights claims reaction times are “up to 32% faster.” The claim lacks independent test results. Wearing the helmet cannot guarantee that you will avoid a crash.

## How much it costs

The guide, the calculator, and the checklist are free and open in your browser, with no usage fees. You only need access to Claude Code or Codex if you want the AI to walk you through everything: check the price on the official website. The helmet is a separate purchase, and you don't need it to use the kit.

- **🧠 AI:** Optional: Claude Code or Codex reads the kit, explains it, runs the calculation, and goes through the checklist with you. This counts against your plan's usage limit.
- **⚙️ Software, no AI:** The calculator runs in your browser. The Python program and the 10 tests run on your computer. When you use them yourself, they don't use any AI.

## What’s in the kit

This kit helps you find out how far you travel without looking at the road when you check GPS directions on your phone, and know what to ask before buying a helmet with a display. Here’s what you get:

**The main pieces**

- **[Blind distance calculator](kit/calculadora/index.html)**: shows how far your motorcycle travels while you look at your phone, based on the speed and time you set with the sliders.
- **[Reaction time comparison](kit/calculadora/index.html)**: compares, on the same page, how far you'd travel before braking with and without the reaction improvement you choose.
- **[Checklist before you buy (in Portuguese)](kit/checklist-antes-de-comprar.md)**: includes 7 sets of questions about safety certification, display, battery, warranty, and the manufacturer's numbers, without recommending any brand.
- **[Program for your computer](kit/olhos_na_estrada.py)**: runs the same math on your computer, with Python, and shows a table from 40 to 120 km/h with glances of 1 to 3 seconds.

**What else is included**

- **[Playbook to build your own (in Portuguese)](PLAYBOOK.md)**: teaches you how to build the same kit from scratch, with the folders, the formulas, and a ready-made prompt for your AI to create the program.
- **[Math tests](kit/test_olhos_na_estrada.py)**: checks with 10 tests whether the computer program gets the math right and rejects invalid values.

---

## Technical installation

**Prerequisites** are Python 3.8 or later (tested with Python 3.12 on Linux, 18/12/2026). The kit has no external dependencies.

```bash
git clone https://github.com/inematds/olhos-na-estrada
cd olhos-na-estrada/kit
python3 -m unittest -v                                   # 10 tests
python3 olhos_na_estrada.py --kmh 80 --olhar 2           # 44.4 m without looking at the road
python3 olhos_na_estrada.py --kmh 80 --reacao 1 --ganho 32   # 22.2 m → 15.1 m (7.1 m less)
python3 olhos_na_estrada.py --tabela                     # 40 to 120 km/h, glances of 1 to 3 s
```

### Files

| File | What it does |
|---|---|
| `kit/olhos_na_estrada.py` | Converts km/h to m/s and calculates meters traveled while looking away and reaction distance with and without an improvement |
| `kit/test_olhos_na_estrada.py` | 10 tests covering unit conversion, meters traveled while looking away, a 32% improvement, zero improvement, invalid values, and command-line output |
| `kit/calculadora/index.html` | Runs the same calculation in a browser with no installation (in Portuguese) |
| `kit/checklist-antes-de-comprar.md` | 7 groups of questions to ask before buying a helmet with a display |
| `guia/` | The Portuguese guide, with English and Spanish versions in `guia/en/` and `guia/es/` |
| `PLAYBOOK.md` | How to build this kit from scratch |

### What the calculation covers

- It shows how far you travel before you **start** braking. The distance needed to come to a full stop also depends on the tires, road surface, and brakes.
- The kit uses the reaction-time improvement you enter and provides no verification of the 32% claim.

## The process from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | The video about the helmet with GPS in the visor is published on the channel | explicavideo watcher | ⚙️ script |
| 2 | Check for a project on the same topic and decide to create a new one based on the video | `projeto "<topic>"` | 🤖 `claude -p` |
| 3 | Build the kit with the calculation, tests, calculator, and checklist | `cd kit && python3 -m unittest -v` | 🤖 `claude -p` |
| 4 | Build the PT/EN/ES guide using the INEMA standard | `novo-guia.py olhos-na-estrada --monta` / `--idiomas` | 🤖 `claude -p` |
| 5 | Check the guide against the standard and have it independently reviewed | `pronto-para-revisar.py olhos-na-estrada` | ⚙️ script + 🤖 reviewer |
| 6 | Commit and push to publish to GitHub Pages via Actions | `git push` | 🤖 `claude -p` |
| 7 | Add a card to the inema.club portal | `atualiza-portal` skill | 🤖 `claude -p` |
| 8 | Videos appear in the guide automatically when published | `~/projetos/guia-videos` (30 min timer) | ⚙️ timer |
| 9 | Make adjustments and get approval | — | 🧠 session with Nei |

---

Free online at [inema.club](https://inema.club).