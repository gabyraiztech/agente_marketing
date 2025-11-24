import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# --- conexão com a LLM ---
id_model = "llama-3.3-70b-versatile"
llm = ChatGroq(
    model=id_model,
    temperature=0.7,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)


# --- função de geração ---
def llm_generate(llm, prompt: str) -> str:
    template = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você é um especialista em marketing digital com foco em SEO e escrita persuasiva.",
            ),
            ("human", "{prompt}"),
        ]
    )

    chain = template | llm | StrOutputParser()
    res = chain.invoke({"prompt": prompt})
    return res


# --- CONFIG VISUAL DO APP ---
st.set_page_config(
    page_title="Gerador de conteúdo 🤖",
    page_icon="🤖",
    layout="wide",
)

# CSS simples pra deixar mais bonito
st.markdown(
    """
    <style>
    .main {
        background-color: #f5f5fb;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    .title-text {
        font-size: 2.4rem;
        font-weight: 700;
        color: #111827;
        margin-bottom: 0.3rem;
    }
    .subtitle-text {
        font-size: 0.95rem;
        color: #6b7280;
        margin-bottom: 1.5rem;
    }
    .card {
        background-color: #ffffff;
        padding: 1.5rem 1.7rem;
        border-radius: 1rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
    }
    .result-box {
        background-color: #ffffff;
        padding: 1.5rem 1.7rem;
        border-radius: 1rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
        margin-top: 1rem;
        white-space: pre-wrap;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- LAYOUT ---
st.markdown('<div class="title-text">Gerador de conteúdo</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle-text">Preencha o briefing rápido e deixe a IA montar o texto pra você, já com CTA e hashtags.</div>',
    unsafe_allow_html=True,
)

col_form, col_side = st.columns([2.5, 1])

with col_form:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 🎯 Briefing")

    # Primeira linha: tema + plataforma
    c1, c2 = st.columns([2, 1.5])
    with c1:
        topic = st.text_input(
            "Tema:",
            placeholder="Ex: alimentação saudável, saúde mental...",
        )
    with c2:
        platform = st.selectbox(
            "Plataforma:",
            ["Instagram", "Facebook", "LinkedIn", "Blog", "E-mail"],
        )

    # Segunda linha: tom + tamanho
    c3, c4 = st.columns(2)
    with c3:
        tone = st.selectbox(
            "Tom:",
            ["Normal", "Informativo", "Inspirador", "Urgente", "Informal"],
        )
    with c4:
        length = st.selectbox("Tamanho:", ["Curto", "Médio", "Longo"])

    # Terceira linha: público + opções
    c5, c6 = st.columns([2, 1.4])
    with c5:
        audience = st.selectbox(
            "Público-alvo:",
            ["Geral", "Jovens adultos", "Famílias", "Idosos", "Adolescentes"],
        )
    with c6:
        cta = st.checkbox("Incluir CTA", value=True)
        hashtags = st.checkbox("Retornar hashtags", value=True)

    keywords = st.text_area(
        "Palavras-chave (SEO):",
        placeholder="Ex: bem-estar, medicina preventiva, receitas saudáveis...",
    )

    gerar = st.button("🚀 Gerar conteúdo", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)  # fecha card


with col_side:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 💡 Dica rápida")
    st.write(
        "- Use temas específicos (ex: “almoço saudável na marmita”).\n"
        "- Em palavras-chave, coloque termos que seu cliente realmente pesquisaria.\n"
        "- Depois, você pode copiar e colar o texto direto no Instagram."
    )
    st.markdown("</div>", unsafe_allow_html=True)


# --- GERAÇÃO ---
if gerar:
    if not topic.strip():
        st.warning("Coloca pelo menos um tema pra eu começar 😉")
    else:
        prompt = f"""
        Escreva um texto com SEO otimizado sobre o tema '{topic}'.
        Retorne em sua resposta apenas o texto final e não inclua ele dentro de aspas.
        - Onde será publicado: {platform}.
        - Tom: {tone}.
        - Público-alvo: {audience}.
        - Comprimento: {length}.
        - {"Inclua uma chamada para ação clara." if cta else "Não inclua chamada para ação."}
        - {"Retorne ao final do texto hashtags relevantes." if hashtags else "Não inclua hashtags."}
        {"- Palavras-chave que devem estar presentes nesse texto (para SEO): " + keywords if keywords else ""}
        """

        with st.spinner("Gerando conteúdo..."):
            try:
                res = llm_generate(llm, prompt)
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.markdown(res)
                st.markdown("</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Erro: {e}")
