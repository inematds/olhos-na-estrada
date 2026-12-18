#!/usr/bin/env python3
"""olhos_na_estrada.py — quantos metros você anda sem ver a estrada.

Conta simples de física (distância = velocidade x tempo), sem nenhum dado de fabricante embutido:
  - distância "às cegas": o que a moto anda enquanto você olha o celular ou o painel;
  - distância de reação: o que a moto anda entre ver o perigo e começar a frear;
  - comparação: a mesma reação com um ganho percentual que VOCÊ informa
    (ex.: 32, que é a afirmação da EyeLights, não um teste independente).

Uso:
  python3 olhos_na_estrada.py --kmh 80 --olhar 2
  python3 olhos_na_estrada.py --kmh 80 --olhar 2 --reacao 1.0 --ganho 32
  python3 olhos_na_estrada.py --tabela
"""
import argparse
import sys


def metros_por_segundo(kmh: float) -> float:
    """Converte km/h em metros por segundo."""
    if kmh < 0:
        raise ValueError("velocidade não pode ser negativa")
    return kmh * 1000 / 3600


def distancia_cega(kmh: float, segundos: float) -> float:
    """Metros percorridos com os olhos fora da estrada."""
    if segundos < 0:
        raise ValueError("tempo não pode ser negativo")
    return metros_por_segundo(kmh) * segundos


def reacao_com_ganho(reacao_s: float, ganho_pct: float) -> float:
    """Tempo de reação se ele cair `ganho_pct` por cento (32 = 32% mais rápido)."""
    if reacao_s < 0:
        raise ValueError("tempo de reação não pode ser negativo")
    if not 0 <= ganho_pct < 100:
        raise ValueError("ganho precisa estar entre 0 e 99")
    return reacao_s * (1 - ganho_pct / 100)


def comparar(kmh: float, reacao_s: float, ganho_pct: float) -> dict:
    """Distância de reação sem e com o ganho informado, e a diferença em metros."""
    antes = distancia_cega(kmh, reacao_s)
    depois = distancia_cega(kmh, reacao_com_ganho(reacao_s, ganho_pct))
    return {"antes_m": antes, "depois_m": depois, "economia_m": antes - depois}


def tabela(velocidades=(40, 60, 80, 100, 120), olhares=(1, 2, 3)) -> str:
    linhas = ["km/h  " + "  ".join(f"olhar {s}s" for s in olhares)]
    for v in velocidades:
        linhas.append(f"{v:>4}  " + "  ".join(f"{distancia_cega(v, s):>7.1f} m" for s in olhares))
    return "\n".join(linhas)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Quantos metros você anda sem ver a estrada.")
    p.add_argument("--kmh", type=float, help="velocidade em km/h")
    p.add_argument("--olhar", type=float, help="segundos com os olhos fora da estrada")
    p.add_argument("--reacao", type=float, help="seu tempo de reação em segundos (para comparar)")
    p.add_argument("--ganho", type=float, default=0, help="ganho de reação em %% (ex.: 32)")
    p.add_argument("--tabela", action="store_true", help="mostra a tabela de 40 a 120 km/h")
    a = p.parse_args(argv)
    try:
        if a.tabela:
            print(tabela())
            return 0
        if a.kmh is None or (a.olhar is None and a.reacao is None):
            p.error("informe --kmh e --olhar (ou --reacao), ou use --tabela")
        print(f"A {a.kmh:g} km/h você anda {metros_por_segundo(a.kmh):.1f} metros por segundo.")
        if a.olhar is not None:
            print(f"Olhando {a.olhar:g} s para baixo: {distancia_cega(a.kmh, a.olhar):.1f} m sem ver a estrada.")
        if a.reacao is not None:
            c = comparar(a.kmh, a.reacao, a.ganho)
            print(f"Reação de {a.reacao:g} s: {c['antes_m']:.1f} m até começar a frear.")
            if a.ganho:
                print(f"Com {a.ganho:g}% mais rápido: {c['depois_m']:.1f} m ({c['economia_m']:.1f} m a menos).")
                print("Atenção: o ganho é o número que você informou; confira de onde ele vem.")
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
