<p align="center"><img src="assets/demo.gif" alt="ARA 1618 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1618 logo" width="120"></p>

# ARA 1618 — Cuaderno de Transferencia de Calor

**Conducción, convección y radiación lado a lado: mira qué camino lleva tu calor.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1618/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1618 estima los tres caminos de transferencia de calor por una superficie que describes: conducción de Fourier en una placa, convección newtoniana hacia un fluido y radiación de Stefan-Boltzmann entre dos temperaturas absolutas. Muestra cada camino en vatios, su parte del total, el camino dominante y el flujo por metro cuadrado.

- Pared de gradiente térmico: cara caliente, placa y cara fría de un vistazo
- Partes y camino dominante, no solo un número
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada

## Interfaz

![ARA 1618](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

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

## Entrada de ejemplo

See [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1618","porta":16180}` |
| GET | `/api/demo` | resumen determinístico de la demo |
| POST | `/api/analyze` | analiza la entrada JSON |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Estimaciones en régimen permanente y unidimensionales, con propiedades constantes. Las paredes reales tienen puentes térmicos, humedad, viento y transitorios; esto es un cuaderno de estudio, no una certificación energética ni un diseño de climatización.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
