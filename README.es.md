# 🏍️ Ojos en el camino

[![Ojos en el camino](guia/assets/banner-es.jpg)](https://inematds.github.io/olhos-na-estrada/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Ojos en el camino es un kit gratuito para quienes andan en moto y usan el GPS del celular. Una calculadora muestra cuántos metros recorres sin mirar el camino cada vez que miras el celular (a 80 km/h, dos segundos son 44 metros). La guía explica qué cambia con un casco que proyecta el GPS en el visor y qué sigue siendo una promesa del fabricante. Una lista de verificación reúne las preguntas que conviene hacer antes de comprar. Para usar el kit, basta con un navegador.

## 📖 Guía de uso

Guía completa (página de inicio y paso a paso) **https://inematds.github.io/olhos-na-estrada/guia/es/**

Calculadora en el navegador **https://inematds.github.io/olhos-na-estrada/kit/calculadora/** (en portugués)

🎬 Video https://youtube.com/shorts/ChS5jiDCXEs

## Para empezar, pega esta solicitud en tu IA (Claude Code o Codex)

```
Lee el repositorio https://github.com/inematds/olhos-na-estrada (el README, kit/olhos_na_estrada.py y kit/checklist-antes-de-comprar.md). Explícame en palabras sencillas qué hace. Espera mi autorización antes de instalar o cambiar cualquier cosa. Cuando te dé permiso, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después, pregúntame a qué velocidad suelo andar en moto y cuántos segundos miro el celular cada vez. Haz el cálculo y dime cuántos metros recorro sin mirar el camino. Si estoy pensando en comprar un casco con pantalla en el visor, repasa conmigo la lista de verificación punto por punto y dime qué me falta preguntarle al vendedor. Recuerda que lo de «hasta 32% más rápido» es una afirmación del fabricante que no ha sido verificada mediante una prueba independiente.
```

## ¿Solo quieres usarlo sin instalar nada? · ¿Dónde descargarlo?

- **Sin instalar nada.** La [calculadora](https://inematds.github.io/olhos-na-estrada/kit/calculadora/) (en portugués) se abre en el navegador, incluso en el celular. Puedes leer directamente la [lista de verificación](kit/checklist-antes-de-comprar.md) (en portugués).
- **Dónde descargarlo.** El kit está disponible en este repositorio y se distribuye sin instalador. https://github.com/inematds/olhos-na-estrada

## Qué se sabe del casco con GPS en el visor

- El GT-Air 3 Smart combina un casco de Shoei (Japón) con el sistema de pantalla de EyeLights (Francia). Se presentó en la feria de motocicletas de Milán.
- Proyecta la flecha del próximo giro, la velocidad y las alertas de radar a unos 3 metros por delante. Permite contestar llamadas por voz y comunicarse por intercomunicador con cascos de otras marcas. La batería dura 10 horas, según el fabricante.
- El casco y el sistema se venden por separado. El conjunto cuesta alrededor de €1.199. Se vende fuera de Brasil y aún no hay un anuncio oficial sobre su llegada al país.
- La afirmación de EyeLights sobre una reacción «hasta 32% más rápida» carece de verificación mediante pruebas independientes. El casco no garantiza que se evite un accidente.

## Cuánto cuesta

La guía, la calculadora y la lista de verificación son gratis y se abren en el navegador, sin cobro por uso. Solo si quieres que la IA lo haga todo por ti necesitas acceso a Claude Code o a Codex: consulta el precio en el sitio oficial. El casco se compra aparte y no hace falta para usar el kit.

- **🧠 IA:** Opcional: Claude Code o Codex lee el kit, lo explica, ejecuta el cálculo y repasa la lista de verificación contigo. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** La calculadora funciona en el navegador. El programa en Python y las 10 pruebas se ejecutan en tu computadora. Si los usas tú directamente, no consumen IA.

## Qué incluye el kit

Este kit te ayuda a descubrir cuántos metros recorres sin ver la carretera al mirar el GPS en el celular y a saber qué preguntar antes de comprar un casco con pantalla. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Calculadora de metros a ciegas](kit/calculadora/index.html)**: muestra cuántos metros recorre la moto mientras miras el celular, según la velocidad y el tiempo que indiques en las barras.
- **[Comparación del tiempo de reacción](kit/calculadora/index.html)**: compara, en la misma página, los metros que recorres antes de empezar a frenar con y sin la ventaja de reacción que elijas.
- **[Lista de verificación antes de comprar (en portugués)](kit/checklist-antes-de-comprar.md)**: trae 7 bloques de preguntas sobre sello de seguridad, pantalla, batería, garantía y cifras del fabricante, sin recomendar ninguna marca.
- **[Programa para la computadora](kit/olhos_na_estrada.py)**: hace las mismas cuentas en la computadora, con Python, y muestra una tabla de 40 a 120 km/h con miradas de 1 a 3 segundos.

**Qué más incluye**

- **[Playbook para armar el tuyo (en portugués)](PLAYBOOK.md)**: enseña a armar el mismo kit desde cero, con las carpetas, las fórmulas y una instrucción lista para que tu IA cree el programa.
- **[Pruebas de la cuenta](kit/test_olhos_na_estrada.py)**: verifica con 10 pruebas si el programa de la computadora acierta las cuentas y rechaza valores inválidos.

---

## Instalación técnica

Se requiere Python 3.8 o posterior (probado con Python 3.12 en Linux, 18/12/2026). Sin dependencias externas.

```bash
git clone https://github.com/inematds/olhos-na-estrada
cd olhos-na-estrada/kit
python3 -m unittest -v                                   # 10 pruebas
python3 olhos_na_estrada.py --kmh 80 --olhar 2           # 44.4 m sin mirar el camino
python3 olhos_na_estrada.py --kmh 80 --reacao 1 --ganho 32   # 22.2 m → 15.1 m (7.1 m menos)
python3 olhos_na_estrada.py --tabela                     # 40 a 120 km/h, miradas de 1 a 3 s
```

### Archivos

| Archivo | Qué hace |
|---|---|
| `kit/olhos_na_estrada.py` | Convierte de km/h a m/s y calcula los metros recorridos sin mirar el camino y la distancia de reacción con y sin mejora |
| `kit/test_olhos_na_estrada.py` | 10 pruebas de conversión, metros recorridos sin mirar el camino, mejora del 32%, mejora nula, valores no válidos y salidas de la línea de comandos |
| `kit/calculadora/index.html` | El mismo cálculo en una página, sin instalar nada (en portugués) |
| `kit/checklist-antes-de-comprar.md` | 7 bloques de preguntas para hacer antes de comprar un casco con pantalla |
| `guia/` | La guía en PT, `guia/en/` y `guia/es/` |
| `PLAYBOOK.md` | Cómo armar este kit desde cero |

### Límites del cálculo

- Muestra la distancia recorrida hasta **empezar** a frenar. La distancia hasta que la moto se detiene depende de los neumáticos, la superficie del camino y los frenos.
- El cálculo usa el valor que ingresas para la mejora en la reacción. El kit no verifica el 32%.

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Se publica en el canal el video del casco con GPS en el visor | monitor de explicavideo | ⚙️ script |
| 2 | El video se convierte en un proyecto. Se buscan proyectos sobre el mismo tema y se decide crear uno nuevo | `projeto "<assunto>"` | 🤖 `claude -p` |
| 3 | Se arma el kit con el cálculo, las pruebas, la calculadora y la lista de verificación | `cd kit && python3 -m unittest -v` | 🤖 `claude -p` |
| 4 | Se prepara la guía en PT/EN/ES según el estándar de INEMA | `novo-guia.py olhos-na-estrada --monta` / `--idiomas` | 🤖 `claude -p` |
| 5 | Se verifica el cumplimiento del estándar y se realiza una revisión independiente | `pronto-para-revisar.py olhos-na-estrada` | ⚙️ script + 🤖 revisor |
| 6 | Se publica con commit y push. GitHub Pages se actualiza mediante Actions | `git push` | 🤖 `claude -p` |
| 7 | Se agrega una tarjeta al portal inema.club | skill `atualiza-portal` | 🤖 `claude -p` |
| 8 | Los videos se agregan automáticamente a la guía cuando se publican | `~/projetos/guia-videos` (temporizador de 30 min) | ⚙️ temporizador |
| 9 | Ajustes y aprobación | — | 🧠 sesión con Nei |

---

Gratis en [inema.club](https://inema.club), directamente en internet.