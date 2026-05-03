# FRA - Aula 25
# Prática - Streamlit + ChatGPT


""" 
Streamlit é uma biblioteca em Python que permite a criação rápida e fácil de aplicativos web interativos.

Com Streamlit, é possível transformar scripts de Python em aplicativos de visualização e interação em poucos minutos, sem a necessidade de conhecimentos avançados.
Nessa prática, iremos construir um chatbot simples usando a biblioteca Streamlit para a interface e a API do ChatGPT para processar as mensagens.

""" 

# 1. Instalação das bibliotecas

# comentário para não instalar toda vez que rodar o código
# pip install openai==0.28

# 2. Configurar a chave da API do OpenAI
"""
É necessário criar uma conta na [OpenAI](https://platform.openai.com/docs/overview) e obter a chave de API. 
Você pode armazená-la em uma variável de ambiente ou diretamente no código (não recomendado para produção).
"""

# 3. Importação das bibliotecas

import streamlit as st
import openai

# 4. Configuração da chave API

# Configurando uma chave temporária
openai.api_key = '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'

# 5. Função para obter respostas do ChatGPT

def get_chatgpt_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message['content']

# 6. Configurar a interface Streamlit

st.title("Chatbot com ChatGPT")
user_input = st.text_input("Você: ", "")

if st.button("Enviar"):
    if user_input:
        response = get_chatgpt_response(user_input)
        st.text_area("ChatGPT:", response, height=200)
    else:
        st.warning("Por favor, digite uma mensagem.")

# 7. Executar a aplicação

## No terminal, navegue até o diretório onde o app.py está localizado e execute o seguinte comando:
# streamlit run app.py



# 8. Interagir com o Chatbot: 
# Acesse o link fornecido no terminal (geralmente http://localhost:8501) e interaja com o chatbot. 
