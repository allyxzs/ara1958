# ara1958 · Laboratório de Panificação Sem Glúten

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Misturas de farinha por colherada: equilíbrio de amidos, hidratação e ligantes, na escala da sua fornada.**

## O que faz

Analisa uma mistura sem glúten (participações de grão integral, amido e ligante, proteína ponderada), escala para o peso alvo da fornada, sugere faixa de hidratação e gramas de água para pão, bolo, biscoito ou massa, e notas sobre ligantes como psyllium e goma xantana.

## Demo (determinística, offline)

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

Gráfico gerado pela própria ferramenta (`./bin/ara1958 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1958 serve        # http://127.0.0.1:19580
./bin/ara1958 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês por padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1958","porta":19580}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/blend` | cálculo principal, corpo JSON como `exemplo/blend.json` |

Todos os endpoints são JSON local; nada sai da sua máquina. O servidor escuta só em 127.0.0.1.

## Testes

```bash
make check
```

Os testes cobrem a matemática da mistura e a escala, faixas de hidratação, notas de ligante, erros de validação, a página trilíngue (dicionários EN/PT/ES, seletor, preferência salva) e os três READMEs linkados.

## Privacidade

Local-first: sem contas, sem telemetria, sem chamadas de rede externas, zero dependências (só biblioteca padrão). Seus dados ficam na sua máquina.

## Limites honestos

Orientação de panificação apenas: resultados variam com marca, moagem e umidade, trate a hidratação como faixa inicial. Para segurança celíaca, use ingredientes certificados sem glúten e bancada limpa — este laboratório não certifica receita como segura.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
