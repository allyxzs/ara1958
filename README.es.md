# ara1958 · Laboratorio de Panadería Sin Gluten

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Mezclas de harina por cucharada: equilibrio de almidones, hidratación y aglutinantes, a la escala de tu hornada.**

## Qué hace

Analiza una mezcla sin gluten (participaciones de grano integral, almidón y aglutinante, proteína ponderada), la escala al peso objetivo, sugiere rango de hidratación y gramos de agua para pan, pastel, galletas o pasta, y notas sobre aglutinantes como psyllium y goma xantana.

## Demo (determinista, sin conexión)

```bash
./bin/ara1958 demo
./bin/ara1958 blend exemplo/blend.json
```

```json
{
  "product": "bread",
  "total_g": 500,
  "starch_pct": 32,
  "whole_grain_pct": 64,
  "binder_pct": 4,
  "protein_pct": 5.2,
  "hydration_pct": [
    78,
    92
  ],
  "water_g": [
    390,
    460
  ],
  "scaled": [
    {
      "flour": "Brown rice flour",
      "grams": 200,
      "pct": 40
    },
    {
      "flour": "Sorghum flour",
      "grams": 120,
      "pct": 24
    },
    {
      "flour": "Tapioca starch",
      "grams": 110,
      "pct": 22
    },
    {
      "flour": "Potato starch",
      "grams": 50,
      "pct": 10
    },
    {
      "flour": "Psyllium husk",
      "grams": 20,
      "pct": 4
    }
  ],
  "notes": [
    "starch share in a workable range for structure and tenderness",
    "psyllium at 4% should bind a bread dough; gel it in the water first",
    "add water gradually: gluten-free doughs firm up as they rest"
  ]
}
```

![Screenshot](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1958 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1958 serve        # http://127.0.0.1:19580
./bin/ara1958 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1958","porta":19580}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/blend` | cálculo principal, cuerpo JSON como `exemplo/blend.json` |

Todos los endpoints son JSON local; nada sale de tu máquina. El servidor escucha solo en 127.0.0.1.

## Pruebas

```bash
make check
```

Las pruebas cubren la matemática de la mezcla y la escala, rangos de hidratación, notas de aglutinante, errores de validación, la página trilingüe (diccionarios EN/PT/ES, selector, preferencia guardada) y los tres README enlazados.

## Privacidad

Local-first: sin cuentas, sin telemetría, sin llamadas de red externas, cero dependencias (solo biblioteca estándar). Tus datos quedan en tu máquina.

## Límites honestos

Solo orientación de panadería: los resultados varían con marca, molienda y humedad, trata la hidratación como rango inicial. Para seguridad celíaca, usa ingredientes certificados sin gluten y una superficie limpia — este laboratorio no certifica una receta como segura.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
