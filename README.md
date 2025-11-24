# Gerador de Conteúdo com IA 🤖

Este projeto é um **gerador de conteúdo para redes sociais** feito em Python, usando **Streamlit**, **LangChain** e a API da **Groq**.

A ideia é ajudar pequenos negócios (e social media) a criar textos rápidos com SEO, CTA e hashtags para redes como Instagram, Facebook, LinkedIn, blog e e-mail.

---

## 🚀 Funcionalidades

- Formulário de **briefing rápido**:
  - Tema do conteúdo
  - Plataforma (Instagram, Facebook, LinkedIn, Blog, E-mail)
  - Tom de voz (normal, informativo, inspirador, urgente, informal)
  - Tamanho do texto (curto, médio, longo)
  - Público-alvo
  - Palavras-chave para SEO
  - Opção de incluir **CTA**
  - Opção de retornar **hashtags**

- Interface em **Streamlit** com layout em duas colunas:
  - Briefing do cliente
  - Dicas rápidas de uso

- Geração de texto usando:
  - `langchain-groq`
  - Modelo `llama-3.3-70b-versatile`

---

## 🧠 Tecnologias usadas

- Python 3.x
- [Streamlit](https://streamlit.io/)
- [LangChain](https://python.langchain.com/)
- [Groq API](https://console.groq.com/)
- python-dotenv

---

## 📂 Estrutura do projeto

```text
agente_marketing/
├── .venv/              # ambiente virtual (não vai para o GitHub)
├── app.py              # código principal do app (Streamlit)
├── requirements.txt    # dependências do projeto
├── .gitignore          # arquivos/pastas ignorados pelo Git
└── README.md           # este arquivo
