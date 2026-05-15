import pandas as pd 
from datetime import datetime

mensal = {
  "genero":[],
  "origem":[],
  "valor":[],
  "formaPagamento":[]         
}

print("=== Resgistro das despesas ===")
print("Digite 'sair' para encerrar")

while True:
  print("--- Nova despesa ---")

  genero = input("Qual o genero da despesa?").strip()
  if genero.lower() == "sair":
    break

  origem = input("Qual a origem da despesa?").strip()
  if origem.lower() == "sair":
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

  mensal["genero"].append(genero.capitalize())
  mensal["origem"].append(origem.capitalize())
  mensal["valor"].append(valor)
  mensal["formaPagamento"].append(Pagamento.capitalize())

  print(f"Despesa registrada: {genero} - {origem} - R${valor:.2f} - {Pagamento}\n")

# exportar para csv
if mensal["genero"]:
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