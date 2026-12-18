<p align="center"><img src="assets/demo.gif" alt="ARA 1618 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1618 logo" width="120"></p>

# ARA 1618 — Caderno de Transferência de Calor

**Condução, convecção e radiação lado a lado — veja qual caminho carrega o seu calor.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1618/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1618 estima os três caminhos de transferência de calor por uma superfície que você descreve: condução de Fourier numa placa, convecção newtoniana para um fluido e radiação de Stefan-Boltzmann entre duas temperaturas absolutas. Mostra cada caminho em watts, sua fatia do total, o caminho dominante e o fluxo por metro quadrado.

- Parede de gradiente térmico: face quente, placa e face fria num olhar
- Fatias e caminho dominante, não só um número
- Interface trilíngue EN (padrão) / PT / ES com preferência salva

## Interface

![ARA 1618](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1618 demo
./bin/ara1618 analyze exemplo/parede.json
./bin/ara1618 grafico assets/grafico.svg
./bin/ara1618 serve   # http://127.0.0.1:16180
make check
```

Campos de entrada: `area_m2, delta_t_k, thickness_m, conductivity_w_mk, h_w_m2k, emissivity (0-1), hot_k, cold_k`. CLI accepts `--lang en|pt|es`.

## Demo determinística

```text
ARA 1618 — Heat Transfer Notebook (demo, 2026-12-18)
- Conduction                   1036.8 W
- Convection                   1836.0 W
- Radiation                    1012.62 W
- Total                        3885.42 W
  Conduction share             26.68 %
  Convection share             47.25 %
  Radiation share              26.06 %
  Dominant path                convection 
  Heat flux                    323.78 W/m2
```

## Entrada de exemplo

See [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1618","porta":16180}` |
| GET | `/api/demo` | resumo determinístico da demo |
| POST | `/api/analyze` | analisa a entrada JSON |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Estimativas em regime permanente e unidimensionais, com propriedades constantes. Paredes reais têm pontes térmicas, umidade, vento e transientes; isto é um caderno de estudo, não certificação energética nem projeto de climatização.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
