# Playbook — Olhos na estrada, da pasta vazia ao kit funcionando

Para quem quer montar o mesmo kit (ou um parecido, para outra conta de segurança) do zero.

## 1. Pastas

```
olhos-na-estrada/
├── kit/
│   ├── olhos_na_estrada.py          # a conta
│   ├── test_olhos_na_estrada.py     # os testes
│   ├── checklist-antes-de-comprar.md
│   └── calculadora/index.html       # a conta numa página
├── guia/                            # guia PT + en/ + es/
└── README.md · README.en.md · README.es.md · PLAYBOOK.md
```

## 2. A conta (kit/olhos_na_estrada.py)

Três funções puras, sem biblioteca externa:

- `metros_por_segundo(kmh)` = `kmh * 1000 / 3600`
- `distancia_cega(kmh, segundos)` = `metros_por_segundo(kmh) * segundos`
- `reacao_com_ganho(reacao_s, ganho_pct)` = `reacao_s * (1 - ganho_pct/100)`, com `ganho_pct` entre 0 e 99

E uma linha de comando (`argparse`) com `--kmh`, `--olhar`, `--reacao`, `--ganho` e `--tabela`. Valor negativo ou ganho fora da faixa sai com código 2 e mensagem de erro.

**Prompt para o Claude Code ou o Codex:**

> Crie kit/olhos_na_estrada.py em Python 3, sem dependências, com as funções metros_por_segundo, distancia_cega, reacao_com_ganho e comparar (antes, depois e economia em metros), e uma linha de comando com --kmh, --olhar, --reacao, --ganho e --tabela (40 a 120 km/h, olhar de 1 a 3 s). Valor inválido devolve código 2. Escreva os testes em unittest antes do código e rode até passar.

## 3. Os testes

```bash
cd kit && python3 -m unittest -v
```

Casos: 80 km/h = 22,2 m/s; 2 s a 80 km/h = 44,4 m; reação de 1 s com 32% = 0,68 s e 7,1 m a menos; ganho zero não muda nada; valores negativos e ganho ≥ 100 dão erro; as saídas `--olhar`, `--reacao --ganho`, `--tabela`, erro sem dados e ganho inválido.

## 4. A calculadora (kit/calculadora/index.html)

Uma página só, sem build: quatro `<input type="range">` (velocidade, olhar, reação, ganho), a mesma conta em JavaScript (`kmh/3.6`), resultado grande em amarelo. Cores do padrão INEMA (`--bg #0c0c10`, `--amb #FACC15`). O aviso de que os 32% são do fabricante fica na própria página.

## 5. O checklist

Sete blocos de perguntas, sem recomendar marca: certificação do capacete, o que aparece na viseira, mãos no guidão, bateria, números do fabricante, compra e garantia, regra de ouro.

## 6. Publicar

```mermaid
flowchart LR
  A[kit + testes] --> B[guia PT]
  B --> C[guia EN/ES]
  C --> D[pronto-para-revisar]
  D --> E[revisor independente]
  E --> F[git push]
  F --> G[GitHub Pages pelo Actions]
  G --> H[card no portal]
```

- O guia sai pelo `novo-guia.py` da skill `projetos-landing-guia`; os vídeos entram sozinhos pelo `guia-videos`.
- Pages serve da raiz da `main` por GitHub Actions (`.github/workflows/pages.yml`): o guia fica em `/guia/` e a calculadora em `/kit/calculadora/`.

## 7. Agendamento

Nada roda sozinho neste kit: a conta é feita na hora. O único agendamento é o do `guia-videos` (fora deste repo), que atualiza a seção de vídeos do guia.
