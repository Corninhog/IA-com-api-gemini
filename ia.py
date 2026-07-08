import streamlit as st
import google.generativeai as genai

# O Streamlit vai buscar a chave de forma segura nas configurações da nuvem (Secrets
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

st.title("Minha IA Pessoal 🤖")

# Configura a personalidade para não ser genérica
configuracao_personalidade = "Você é um brother do usuário, fala de forma muito descontraída, gírias e direto."

# Inicializa a memória do chat no navegador
if "chat" not in st.session_state:
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=configuracao_personalidade
    )
    st.session_state.chat = model.start_chat(history=[])

# Mostra as mensagens antigas na tela do navegador
for message in st.session_state.chat.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Caixa de texto no navegador para você digitar qualquer coisa
if prompt := st.chat_input("Mande sua mensagem aqui..."):
    with st.chat_message("user"):
        st.markdown(prompt)
        
    # Envia para a API e joga a resposta na tela
    resposta = st.session_state.chat.send_message(prompt)
    with st.chat_message("assistant"):
        st.markdown(resposta.text)