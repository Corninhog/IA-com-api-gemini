import streamlit as st
import google.generativeai as genai

# Configura a chave de API de forma segura
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

st.title("chat do jota")

# Configura a personalidade
configuracao_personalidade = "Você é um amigo do usuario e vai ser direto com o usuario,tenha carisma,seu criador é o Julio"

# Função com cache para não recriar o modelo toda hora que o Streamlit rodar o script
@st.cache_resource
def inicializar_modelo():
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=configuracao_personalidade
    )

# Inicializa a memória do chat no session_state
if "chat" not in st.session_state:
    model = inicializar_modelo()
    st.session_state.chat = model.start_chat(history=[])

# Mostra as mensagens antigas na tela
for message in st.session_state.chat.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Caixa de texto para enviar mensagens
if prompt := st.chat_input("Mande sua mensagem aqui..."):
    # Mostra a mensagem do usuário imediatamente
    with st.chat_message("user"):
        st.markdown(prompt)
        
    # Envia para a API tratando possíveis erros de cota de forma amigável
    try:
        resposta = st.session_state.chat.send_message(prompt)
        with st.chat_message("assistant"):
            st.markdown(resposta.text)
    except Exception as e:
        if "ResourceExhausted" in str(e) or "429" in str(e):
            st.error("Ei, o Gemini tá sem fôlego! 🥵 Muitas mensagens seguidas. Espera uns 30 segundinhos e tenta mandar de novo.")
        else:
            st.error(f"Eita, deu um erro aqui: {e}")
