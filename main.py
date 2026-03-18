import streamlit as st
from views.chat_view import ChatView
from drivers.ollama_driver import OllamaDriver

def main():
    # Setup inicial
    view = ChatView()
    # Driver configurado com o modelo testado (tinyllama)
    driver = OllamaDriver(model_name="tinyllama")
    
    view.init_session()
    
    # Exibe histórico de mensagens
    view.render_chat()

    # Captura prompt e clique no botão
    user_prompt, clicked = view.input_area()

    if clicked and user_prompt:
        # Registra mensagem do usuário
        view.add_to_history("user", user_prompt)
        
        # Envia histórico completo para manter contexto (opcional) ou apenas a última
        with st.spinner("Processando resposta..."):
            # O Ollama no endpoint /api/chat espera a lista de mensagens
            resposta = driver.send_chat_prompt(st.session_state.messages)
        
        # Registra resposta da LLM
        view.add_to_history("assistant", resposta)
        
        # Atualiza a tela para mostrar a nova conversa
        st.rerun()

if __name__ == "__main__":
    main()