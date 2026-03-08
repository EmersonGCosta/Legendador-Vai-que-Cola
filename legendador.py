from openai import OpenAI
from dotenv import load_dotenv
from pydub import AudioSegment

# Função para receber o arquivo e reconhecer a extesão do arquivo automaticamente

def legendar(arquivo_video, contexto):
    # arquivo_selecionado="ja começou a jornada full stack.mp4", linha para teste antes de ser criada a função
    extensao_arquivo = arquivo_video.name.split(".")[1]

    # extrair o segmento de áudio de um vídeo
    audio = AudioSegment.from_file(file=arquivo_video, format= extensao_arquivo)

    # exportar o arquivo de audio retirado do vídeo

    audio.export("audio.mp3", format = "mp3")

    # ler a chave da API e criar o cliente Openai
    load_dotenv()
    cliente = OpenAI()

    #contexto sobre o áudio, serve para ajudar a IA a entender o áudio e a forma mais axporimada para trazer uma liguagem similar ao que é dito

    prompt = " esse é o áudio de um anúncio da jornada Full Stack da Hastag Treinamentos, um conteúdo completaço sobre dedenvolvimento"

    #carregar o áudio em formato de bytes, modo "rb" Leitura e padrão bytes. e fazer a transcrição
    # parametros usados,file= arquivo de audio desejado, model= modelo escolhido, language= idioma do audio, quando fornecido melhora a velocidade da transcrição.
    # response_format = srt, formato de legenda 
    with open ('audio.mp3', 'rb') as arquivo:
        transcricao = cliente.audio.transcriptions.create(file= arquivo, 
                    model= "whisper-1", 
                    language= "pt", 
                    response_format="srt" )

    # print(transcricao)
    # criar um arquivo de texto com a legenda gerada, parametro "w" escrita, utf-8 para reconhecer caracteres especiais.
    with open("legenda.str", "w", encoding= "utf-8") as arquivo_legenda:
        arquivo_legenda.write(transcricao)
    return transcricao