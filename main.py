import os
from tkinter.filedialog import askdirectory


caminho = askdirectory(title="Selecione uma pasta")

if caminho:  
    lista_arquivos = os.listdir(caminho)

    print("Arquivos encontrados:", lista_arquivos)

  
    locais = {
        "imagens": [".png", ".jpeg", ".jpg"],
        "videos": [".mp4", ".avi", ".mov"],
        "áudios": [".mp3", ".mpeg", ".m4a", ".wav"],
        "planilhas": [".xlsx", ".xls"],
        "csv": [".csv"],
        "pdfs": [".pdf"],
        "textos": [".txt", ".docx"],
    }

    
    for arquivo in lista_arquivos:
        nome, extensao = os.path.splitext(arquivo)
        for pasta in locais:
            if extensao.lower() in locais[pasta]:
                destino = os.path.join(caminho, pasta)
                if not os.path.exists(destino):
                    os.makedirs(destino)
                origem = os.path.join(caminho, arquivo)
                novo_caminho = os.path.join(destino, arquivo)
                os.rename(origem, novo_caminho)
                print(f"Movido: {arquivo} -> {pasta}")

    print("\n Organização concluída!")
else:
    print("Nenhuma pasta selecionada.")
