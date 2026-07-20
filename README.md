# YouTube Downloader com Python

Um projeto simples desenvolvido em **Python** para realizar o download de vídeos e áudios do YouTube diretamente pelo terminal.

O programa utiliza a biblioteca **pytubefix** para acessar os vídeos e fazer o download da melhor qualidade disponível.

## Funcionalidades

* Download de vídeos em alta resolução.
* Download apenas do áudio.
* Menu interativo no terminal.
* Barra de progresso durante o download.
* Tratamento básico para entradas inválidas.

## Tecnologias Utilizadas

* Python 3
* pytubefix

## Instalação

Clone este repositório:

```bash
git clone https://github.com/gsaad2305/youtube-downloader.git
```

Acesse a pasta do projeto:

```bash
cd youtube-downloader
```

Instale a dependência necessária:

```bash
pip install pytubefix
```

## Como executar

Execute o arquivo principal:

```bash
python main.py
```

Será exibido um menu semelhante a este:

```text
[1] - Baixar vídeo do YouTube
[2] - Baixar áudio
[3] - Sair
```

Escolha uma opção e cole a URL do vídeo quando solicitado.

## Estrutura do Projeto

```text
youtube-downloader/
│
├── main.py
├── README.md
└── requirements.txt
```

## Diretórios de Download

Atualmente o programa salva os arquivos nos seguintes diretórios:

**Vídeos**

```text
Pasta_de_Vídeos
```

**Áudios**

```text
Pasta_de_Músicas
```

Caso utilize outro sistema operacional ou deseje salvar em outro local, basta alterar os caminhos utilizados no método `download()`.

## Exemplo

```text
[1] - Baixar vídeo do YouTube
[2] - Baixar áudio
[3] - Sair

Digite uma opção: 1

Cole a sua URL:
https://www.youtube.com/watch?v=xxxxxxxxxxx

Título do vídeo

Downloading...
```

## Possíveis melhorias

* Interface gráfica com Tkinter.
* Escolha da pasta de download.
* Seleção da qualidade do vídeo.
* Download de playlists.
* Histórico de downloads.
* Barra de progresso personalizada.
* Suporte para múltiplos downloads simultâneos.

## Licença

Este projeto foi desenvolvido para fins de estudo e aprendizado em Python.
