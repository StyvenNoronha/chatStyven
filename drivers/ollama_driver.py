import requests

class OllamaDriver:
    def __init__(self, model_name="tinyllama"):
        # Endpoint atualizado conforme seu teste no Insomnia
        self.url = "http://127.0.0.1:11434/api/chat"
        self.model = model_name

    def send_chat_prompt(self, messages: list):
        """
        Envia a lista de mensagens para o Ollama via Requests.
        A estrutura de 'messages' segue o padrão: [{'role': 'user', 'content': '...'}]
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        try:
            # Uso obrigatório da biblioteca Requests
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            
            # Extração do conteúdo da mensagem de resposta
            data = response.json()
            return data.get("message", {}).get("content", "Erro: Resposta vazia.")
        except requests.exceptions.RequestException as e:
            return f"Erro de conexão: {str(e)}"