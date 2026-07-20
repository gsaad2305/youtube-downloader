from pytubefix import YouTube
from pytubefix .cli import on_progress


def baixarvideo():
    url = input("Cole a sua url: ")
    yt = YouTube(url, on_progress_callback=on_progress)
    ys = yt.streams.get_highest_resolution()

    print(yt.title)
    ys.download("Pasta_de_Vídeos")

def baixar_audio():
    url = input("Cole a sua url: ")
    yt = YouTube(url, on_progress_callback=on_progress)
    ys = yt.streams.get_audio_only()

    print(yt.title)
    ys.download("Pasta_de_Músicas")


def sair_do_programa():
    print("Tchau até a próxima" )

while True:
    try:
        print("""
                [1] - Baixar vídeo do youtube
                [2] - Baixar aúdio
                [3] - Sair do programa\n

          """)
        
        opcao = int(input("Digite uma opção: "))
        
        if opcao == 1:

            baixarvideo()

        elif opcao ==2:
            baixar_audio()

        elif opcao ==3:
            sair_do_programa()
            break
        else:
            print("Digite uma opção entre 1 e 3")
    except :
        print(f"\nOpção inválida..... Tente Novamente")