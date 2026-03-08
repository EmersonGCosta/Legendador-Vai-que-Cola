from legendador import legendar
import streamlit as st


# legenda = legendar("ja começou a jornada full stack.mp4", contexto=)


def meu_app():
    # título, parametro divider = true, insere uma linha abaixo do título
    st.header("Legendador Vai que cola", divider= True)
    # subtítulo
    st.markdown("#### Gere a legenda de qualquer áudio ou vídeo automaticamente")
    # contexto do vídeo ou Audio
    contexto = st.text_input("dê uma pequena descrição do que se trata, para ajudar a criar a legenda ")
    # caixa para seleção do arquivo do vídeo ou áudio
    arquivo = st.file_uploader("selecione o vídeo (.mp4) ou o áudio (.mp3) para legendar", type=["mp4", "mp3"])
    if arquivo:
        legenda = legendar(arquivo, contexto)
        # exibir se foi legendado
        st.write(f"Arquivo {arquivo.name} lengendado com sucesso")
        # exibir a legenda na tela
        st.write(legenda)

if __name__=="__main__":
    meu_app()
