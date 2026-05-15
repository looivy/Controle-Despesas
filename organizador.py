import pandas as pd 
from datetime import datetime

mensal = {
  "categoria":[],
  "subcategoria":[],
  "valor":[],
  "formaPagamento":[]         
}

print("=== Resgistro das despesas ===")
print("Digite 'sair' para encerrar")

while True:
  print("--- Nova despesa ---")

  categoria = input("Qual a categoria da despesa?").strip()
  if categoria.lower() == "sair":
    break

  subcategoria = input("Qual a subcategoria da despesa?").strip()
  if subcategoria.lower() == "sair":
    break
  
  while True:
    valor = input("Qual o valor da despesa?").strip()
    if valor.lower() == "sair":
      break
    try:
      valor = float(valor.replace(",", "."))
      break
    except ValueError:
      print("Valor inválido. Digite um valor válido.")

  Pagamento = input("Qual foi a forma de pagamento?").strip()
  if Pagamento.lower() == "sair":
    break

  mensal["categoria"].append(categoria.capitalize())
  mensal["subcategoria"].append(subcategoria.capitalize())
  mensal["valor"].append(valor)
  mensal["formaPagamento"].append(Pagamento.capitalize())

  print(f"Despesa registrada: {categoria} - {subcategoria} - R${valor:.2f} - {Pagamento}\n")

# exportar para csv
if mensal["categoria"]:
  df = pd.DataFrame(mensal)

  total = df["valor"].sum()
  print(f"\n Total de despesas: R${total:.2f}")
  print(df.to_string(index=False))

  ControleMensal = f"despesas_{datetime.now().strftime('%d-%m-%Y')}.csv"
  df.to_csv(ControleMensal, index=False, encoding="utf-8-sig")
  print(f"Despesas exportadas para {ControleMensal}")
else:
  print("Nada registrado")

print(df)      