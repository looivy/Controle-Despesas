from pathlib import Path
import shutil 

def organizarArquivos(pastaOrigem):
  caminhoBase = Path(pastaOrigem)

  mapeamento = {
    ".png": "Imagens", 
    ".jpg": "Imagens",
    ".jpeg": "Imagens",
    ".gif": "Imagens",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".mp3": "Musicas",
    ".wav": "Musicas",
    ".exe": "Programas",
    ".msi": "Programas"
  }

  pastasNecessarias = set(mapeamento.values())
  pastasNecessarias.add("Outros")

  for pasta in pastasNecessarias:
    (caminhoBase / pasta).mkdir(exist_ok=True)

  for arquivo in caminhoBase.iterdir():
    if arquivo.is_file():
      extensao = arquivo.suffix.lower()
      subpasta = mapeamento.get(extensao, "Outros")
      destino = caminhoBase / subpasta / arquivo.name
      shutil.move(str(arquivo), str(destino))
      print(f"Movido: {arquivo.name} para {subpasta}")

if __name__ == "__main__":
    pastaOrigem = r"" # Insira o caminho da pasta que deseja organizar
    organizarArquivos(pastaOrigem)  
