# Chat Styven IA

Uma interface simples em Streamlit para conversar com um modelo local (via Ollama).

## Descrição

Este projeto fornece uma UI mínima para enviar prompts e exibir respostas de uma LLM através de um driver que se comunica com o endpoint do Ollama.

## Estrutura do projeto

- `main.py` — ponto de entrada (app Streamlit).
- `drivers/ollama_driver.py` — cliente para o endpoint HTTP do Ollama.
- `views/chat_view.py` — componentes e lógica da interface Streamlit.

## Requisitos

- Python 3.10+ (recomendado)
- Bibliotecas Python: `streamlit`, `requests`

## Instalação rápida

1. Crie e ative um virtualenv (opcional mas recomendado):

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. Instale dependências:

```bash
pip install streamlit requests
```

## Como rodar

Inicie o Streamlit apontando para `main.py`:

```bash
streamlit run main.py
```

Certifique-se de que o serviço Ollama esteja rodando localmente no endpoint `http://127.0.0.1:11434/api/chat` (padrão configurado em `drivers/ollama_driver.py`).

## Uso

- Abra o link mostrado pelo Streamlit no navegador.
- Digite sua mensagem no campo e clique em "Enviar".
- O histórico de mensagens é mantido na sessão do Streamlit.

## Configurações

- Para usar outro modelo, modifique `model_name` ao instanciar `OllamaDriver` em `main.py`.
- O formato esperado de `messages` segue: `[{"role":"user","content":"..."}, ...]`.

## Observações

- Este projeto pressupõe que você esteja usando o Ollama localmente. Se usar outro endpoint/serviço, ajuste `drivers/ollama_driver.py`.
- Se quiser, eu posso adicionar um `requirements.txt` e instruções mais detalhadas de deploy.

---

Se quiser que eu gere `requirements.txt` ou um arquivo de configuração para o Ollama, avise-me.

