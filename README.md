# Controle de Despesas

Script em Python para registrar despesas no terminal e exportar para um arquivo `.csv` organizado por data.

---

## Funcionalidades

- Registra despesas informando:
  - **Categoria** — categoria da despesa (ex: transporte, alimentação)
  - **Subcategoria** — onde ocorreu o gasto (ex: Uber, Padaria)
  - **Valor** — em reais (ex: 10,50)
  - **Forma de pagamento** — como foi pago (ex: pix, cartão, dinheiro)
- Valida se o valor digitado é numérico
- Exibe resumo com o total de despesas ao final
- Exporta tudo para um arquivo `.csv` com a data do dia no nome

---

## Exemplo de uso

```
=== Registro das Despesas ===
Digite 'sair' para encerrar.

--- Nova despesa ---
Categoria da despesa: transporte
Subcategoria da despesa: uber
Valor: R$ 10
Forma de pagamento: pix
Despesa registrada: Transporte - Uber - R$ 10,00 - Pix

--- Nova despesa ---
Categoria da despesa: sair

Total de despesas: R$10,00
Despesas exportadas para despesas_15-05-2026.csv
```

---

## Arquivo gerado

O arquivo é salvo na mesma pasta do script com o nome:

```
despesas_DD-MM-AAAA.csv
```

Exemplo: `despesas_15-05-2026.csv`

| Categoria   | Subcategoria | valor | forma_pagamento |
| ----------- | ------------ | ----- | --------------- |
| Transporte  | Uber         | 10.0  | Pix             |
| Alimentação | Padaria      | 99.0  | Dinheiro        |

---

## Requisitos

- Python 3.x
- Biblioteca `pandas`

---

## Instalação

**1. Clone ou baixe o script**

**2. Instale a dependência:**

```bash
pip install pandas
```

> O CSV não precisa do `openpyxl` (necessário apenas para `.xlsx`)

---

## Como executar

```bash
python organizador.py
```

---

## Como encerrar

Digite `sair` em qualquer campo para encerrar o registro e exportar o arquivo.

---

## Observações

- Valores devem ser digitados com `.` ou `,` como separador decimal (ex: `10.50` ou `10,50`)
- O arquivo `.csv` abre normalmente no Excel, Google Sheets e LibreOffice
- Acentos são preservados corretamente graças ao encoding `utf-8-sig`
