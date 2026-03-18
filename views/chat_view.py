import streamlit as st
from datetime import datetime
from typing import Tuple


class ChatView:
    def __init__(self):
        st.set_page_config(page_title="Chat Styven IA", page_icon="🤖", layout="wide")
        st.title("🤖 Chat Styven IA")
        st.markdown("Uma interface simples e agradável para conversar com a IA.")
        self.init_session()

    def init_session(self) -> None:
        """Inicializa variáveis de sessão necessárias."""
        if "messages" not in st.session_state:
            st.session_state.messages = []
        if "model" not in st.session_state:
            st.session_state.model = "default"

    def render_chat(self) -> None:
        """Renderiza o histórico de mensagens em ordem cronológica."""
        st.subheader("Histórico de conversas")
        if not st.session_state.messages:
            st.info("Nenhuma mensagem ainda — envie a primeira mensagem abaixo.")
            return

        for msg in st.session_state.messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            ts = msg.get("ts")
            with st.chat_message(role):
                st.markdown(content)
                if ts:
                    st.caption(ts)

    def input_area(self) -> Tuple[str, bool]:
        """Área de entrada com formulário para enviar prompts (Enter ou botão)."""
        with st.form(key="prompt_form", clear_on_submit=True):
            cols = st.columns([8, 2, 1])
            prompt = cols[0].text_input("Digite sua mensagem...", key="input_text")
            cols[1].selectbox("Modelo", options=["default", "ollama"], index=0, key="model_select")
            submit = cols[2].form_submit_button("Enviar")
            return prompt, submit

    def add_to_history(self, role: str, content: str) -> None:
        """Adiciona uma mensagem ao histórico com timestamp."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.session_state.messages.append({"role": role, "content": content, "ts": ts})

    def clear_history(self) -> None:
        """Limpa o histórico de mensagens da sessão."""
        st.session_state.messages = []

    def sidebar(self) -> None:
        """Renderiza controles e instruções na barra lateral."""
        with st.sidebar:
            st.header("Configurações")
            st.write("Escolha o modelo e opções rápidas.")
            if st.button("Limpar histórico"):
                self.clear_history()
                st.experimental_rerun()
            st.markdown("---")
            st.subheader("Instruções rápidas")
            st.write("- Escreva sua mensagem e pressione Enter ou 'Enviar'\n- Use 'Limpar histórico' para reiniciar")

    def render(self) -> None:
        """Renderiza toda a view (sidebar + chat + input)."""
        self.sidebar()
        self.render_chat()