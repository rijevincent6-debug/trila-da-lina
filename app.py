import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Trilha da Lina — Meu Primeiro Investimento Internacional",
    page_icon="🔆",
    layout="wide",
)

# Prevent mobile browser auto-translation from mutating Streamlit React DOM nodes
components.html(
    """
    <script>
      const doc = window.parent.document;
      doc.documentElement.setAttribute('translate', 'no');
      doc.documentElement.classList.add('notranslate');
      if (!doc.querySelector('meta[name="google"]')) {
        const meta = doc.createElement('meta');
        meta.name = 'google';
        meta.content = 'notranslate';
        doc.head.appendChild(meta);
      }
    </script>
    """,
    height=0,
)

# --- Session State ---
defaults = {
    "step": 0,
    "large_text": False,
    "pre_answers": {},
    "pre_reasons": {},
    "concept_answers": {},
    "post_answers": {},
    "post_reasons": {},
    "comparison": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# --- Finance dashboard styling + high-contrast readability + optional large text ---
base_font_css = ""
if st.session_state.large_text:
    base_font_css = """
    .stApp p, .stApp li, .stApp label, .stApp span, .stApp div[data-testid="stMarkdownContainer"] p {
        font-size: 1.15rem !important;
        line-height: 1.65 !important;
    }
    """

st.markdown(
    f"""
    <style>
    :root {{
      color-scheme: light !important;
      --ink: #102a23;
      --muted: #3b5248;
      --green: #147d59;
      --mint: #e7f5ed;
      --gold: #f0b84b;
    }}
    html, body, .stApp {{
      color-scheme: light !important;
      background: linear-gradient(145deg, #f4faf5 0%, #f5f7f2 54%, #eff6f5 100%) !important;
      color: #102a23 !important;
      font-family: 'Segoe UI', sans-serif;
    }}
    /* Force high-contrast dark text across all native Streamlit widgets (even on Dark Mode phones) */
    .stApp p,
    .stApp li,
    .stApp span,
    .stApp label,
    .stApp small,
    .stApp div[data-testid="stMarkdownContainer"],
    .stApp div[data-testid="stCaptionContainer"],
    .stApp [data-testid="stWidgetLabel"] p,
    .stApp [data-baseweb="radio"] label,
    .stApp [data-baseweb="checkbox"] label,
    .stApp [data-testid="stExpander"] summary,
    .stApp [data-testid="stExpander"] p {{
      color: #102a23 !important;
    }}
    .stApp [data-testid="stCaptionContainer"] p,
    .stApp [data-testid="stMetricLabel"] p {{
      color: #2f463d !important;
      opacity: 1 !important;
    }}
    h1, h2, h3, h4 {{
      color: #0d261f !important;
      font-family: 'Segoe UI', sans-serif;
      letter-spacing: -0.035em;
    }}
    /* Ensure inputs, textareas, selectboxes, and secondary buttons have crisp contrast */
    .stApp input,
    .stApp textarea,
    .stApp [data-baseweb="input"] input,
    .stApp [data-baseweb="textarea"] textarea,
    .stApp [data-baseweb="select"] > div {{
      background-color: #ffffff !important;
      color: #102a23 !important;
      -webkit-text-fill-color: #102a23 !important;
      border-color: #b7cfc2 !important;
    }}
    .stApp input::placeholder,
    .stApp textarea::placeholder {{
      color: #536b61 !important;
      -webkit-text-fill-color: #536b61 !important;
      opacity: 1 !important;
    }}
    .stApp button[kind="secondary"] {{
      background-color: #ffffff !important;
      color: #102a23 !important;
      border: 1px solid #9ab9aa !important;
    }}
    .stApp button[kind="primary"] {{
      background-color: #147d59 !important;
      color: #ffffff !important;
      border: 1px solid #0f6346 !important;
    }}
    .stApp button[kind="primary"] p,
    .stApp button[kind="primary"] span {{
      color: #ffffff !important;
    }}
    /* Alert boxes (info, warning, success, error) high contrast */
    .stApp [data-testid="stAlert"] p,
    .stApp [data-testid="stAlert"] li,
    .stApp [data-testid="stAlert"] strong {{
      color: #102a23 !important;
    }}
    [data-testid="stHeader"] {{ background: rgba(244, 250, 245, 0.92) !important; }}
    [data-testid="stMetric"] {{
      background: #ffffff !important;
      border: 1px solid #cde0d4 !important;
      border-radius: 16px;
      padding: 18px 20px;
      box-shadow: 0 8px 24px rgba(20, 51, 43, 0.05);
    }}
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {{
      color: #0d261f !important;
    }}
    [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] {{
      gap: 1rem;
    }}
    @keyframes bright-light-pulse {{
      0%, 100% {{ box-shadow: 0 0 10px rgba(255, 190, 45, .55), 0 0 24px rgba(255, 190, 45, .25); }}
      50% {{ box-shadow: 0 0 18px rgba(255, 190, 45, .95), 0 0 38px rgba(255, 190, 45, .5); }}
    }}
    .bright-light-badge {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 52px;
      height: 52px;
      border-radius: 50%;
      background: #fff8d8;
      border: 2px solid #9a5a00;
      color: #522d00;
      font-size: 30px;
      line-height: 1;
      animation: bright-light-pulse 2.2s ease-in-out infinite;
    }}
    .hero-card {{
      background: linear-gradient(120deg, #123f32, #167a58) !important;
      color: #ffffff !important;
      border-radius: 24px;
      padding: 26px 30px;
      margin: 4px 0 20px;
      box-shadow: 0 18px 44px rgba(18, 63, 50, .18);
    }}
    .hero-card h2 {{ color: #ffffff !important; margin: 0 0 6px; }}
    .hero-card p {{ color: #e6f7ed !important; margin: 0; }}
    .search-result {{
      background: #ffffff !important;
      color: #102a23 !important;
      border-left: 4px solid #27a675;
      border-radius: 10px;
      padding: 12px 16px;
      margin: 8px 0;
      box-shadow: 0 4px 14px rgba(20, 51, 43, .04);
    }}
    .scenario-card {{
      min-height: 154px;
      background: #ffffff !important;
      color: #102a23 !important;
      border: 1px solid #c9dfd1;
      border-top: 5px solid #e8b44d;
      border-radius: 16px;
      padding: 16px;
      margin-bottom: 10px;
      box-shadow: 0 8px 22px rgba(20, 51, 43, .06);
    }}
    .scenario-card strong,
    .scenario-card p,
    .scenario-card small {{
      color: #102a23 !important;
    }}
    .scenario-card.selected {{
      border-top-color: #16815c;
      background: #e8f7ee !important;
    }}
    .money-visual {{
      background: linear-gradient(135deg, #e6f4eb, #f4f8e9 55%, #e8f4f5) !important;
      color: #102a23 !important;
      border: 1px solid #c5dfd0;
      border-radius: 22px;
      padding: 22px;
      margin: 12px 0;
    }}
    .money-row {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin: 12px 0;
      color: #102a23 !important;
      font-weight: 700;
    }}
    .money-coin {{
      width: 48px;
      height: 48px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: #f3c45f;
      border: 3px solid #dfaa3f;
      color: #4f3509 !important;
      font-size: 19px;
      box-shadow: inset 0 0 0 3px rgba(255,255,255,.35);
    }}
    .money-coin.usd {{ background: #c9e8d2; border-color: #80ba91; color: #0f4730 !important; }}
    .money-bar {{
      height: 12px;
      min-width: 3px;
      border-radius: 99px;
      background: linear-gradient(90deg, #16815c, #75c490);
      margin-top: 5px;
    }}
    .money-bar.usd {{ background: linear-gradient(90deg, #3286a2, #76c6ca); }}
    .section-kicker {{
      color: #166b4d !important;
      text-transform: uppercase;
      letter-spacing: .12em;
      font-size: .75rem;
      font-weight: 800;
    }}
    @media (max-width: 640px) {{
      .hero-card {{ padding: 20px; border-radius: 18px; }}
      .money-visual {{ padding: 15px; }}
      .money-row {{ align-items: flex-start; flex-wrap: wrap; }}
      .money-row > div {{ min-width: 180px; }}
      .scenario-card {{ min-height: 0; }}
    }}
    {base_font_css}
    </style>
    """,
    unsafe_allow_html=True,
)


def go_to_step(step):
    st.session_state.step = step


def toggle_large_text():
    st.session_state.large_text = not st.session_state.large_text


def format_brl(value):
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


CONCEPTS = [
    {
        "id": "cota",
        "title": "1. Cota",
        "analogy": "Como dividir uma pizza grande em 8 fatias: cada fatia é uma fração do todo, sem mudar o tamanho da pizza inteira.",
        "limit": "Uma fatia de pizza não muda sozinha; já uma cota de investimento varia conforme o valor do ativo e o mercado.",
        "example": "Em vez de depender de comprar um pacote inteiro caro, uma cota representa uma fração conforme regras do produto.",
        "situation": "Você vê uma cota simulada de US$ 200, mas seu orçamento simulado equivale a US$ 40.",
        "options": [
            "Uma cota representa uma fração do conjunto/ativo, não a posse de 100% dele.",
            "Comprar uma cota significa virar dono de 100% da empresa ou do fundo.",
        ],
        "correct": 0,
        "ok_msg": "Boa escolha! Cota é uma fração — e seu valor pode oscilar.",
        "no_msg": "Revise: possuir uma cota indica uma fração, não a totalidade do ativo.",
    },
    {
        "id": "tokenizacao",
        "title": "2. Tokenização",
        "analogy": "Como emitir um ingresso digital numerado para um evento: ele representa o acesso, mas não impede atrasos nem mudanças.",
        "limit": "Possuir um token é uma representação digital — não impede perdas, não garante liquidez e não prova sozinho que um ativo existe.",
        "example": "Um token pode representar digitalmente direitos ligados a uma cota conforme o que estiver formalizado na documentação.",
        "situation": "Alguém afirma que, por ser tokenizada, a cota nunca terá perda e terá liquidez instantânea garantida.",
        "options": [
            "O token é uma representação digital; ele não impede perdas nem garante liquidez ou existência do ativo por si só.",
            "A tokenização elimina o risco de queda de preço e garante venda imediata a qualquer hora.",
        ],
        "correct": 0,
        "ok_msg": "Exato! Representação digital, direitos documentais e desempenho do ativo não se confundem.",
        "no_msg": "Atenção: o token em si não impede prejuízos nem garante liquidez automática.",
    },
    {
        "id": "carteira",
        "title": "3. Carteira",
        "analogy": "Como montar uma mochila para uma viagem longa com itens variados em vez de levar tudo de um único tipo.",
        "limit": "Diversificar ajuda a reduzir a concentração em um único fator, mas não elimina todos os riscos.",
        "example": "Distribuir simulações entre diferentes ativos e moedas em vez de colocar tudo em um único ponto.",
        "situation": "Você coloca 100% do valor simulado em um único ativo de um único setor.",
        "options": [
            "Se esse único ativo cair, toda a carteira sente o impacto; diversificar reduz alguns riscos, sem eliminar todos.",
            "Concentrar 100% em um único ativo elimina o risco de mercado e de câmbio.",
        ],
        "correct": 0,
        "ok_msg": "Correto! Carteira é o conjunto de posições; diversificar reduz riscos específicos, mas não zera todos.",
        "no_msg": "Revise: concentrar tudo aumenta a exposição a um único fator, e diversificar também não elimina todo risco.",
    },
    {
        "id": "registro",
        "title": "4. Registro",
        "analogy": "Como o comprovante ou extrato que anota uma movimentação ou entrega.",
        "limit": "Um registro público pode mostrar uma movimentação, mas não atesta a qualidade do investimento nem impede oscilações.",
        "example": "Registrar uma operação em um sistema ou rede mostra o registro em si, não o resultado futuro.",
        "situation": "O preço em dólar da cota não muda, mas o dólar cai frente ao real. O registro em blockchain impediria essa perda em reais?",
        "options": [
            "Não. O registro apenas anota movimentações; ele não impede variação cambial nem queda de valor.",
            "Sim. Se há registro em blockchain, o valor em reais nunca pode cair.",
        ],
        "correct": 0,
        "ok_msg": "Muito bem! Você separou câmbio, preço do ativo e registro.",
        "no_msg": "Lembre-se: tecnologia de registro não controla o câmbio nem impede oscilações.",
    },
    {
        "id": "risco",
        "title": "5. Risco",
        "analogy": "Como andar de bicicleta na cidade: mesmo pedalando bem, chuva, vento contra ou um pneu furado podem acontecer.",
        "limit": "Mesmo com estudo e planejamento, oscilações de mercado, câmbio e necessidade de resgate continuam existindo.",
        "example": "Um ativo cotado em dólar pode variar em reais quando o câmbio muda, mesmo sem mudança no preço em dólar.",
        "situation": "Antes de investir fora do país, o que faz mais sentido fazer?",
        "options": [
            "Questionar riscos, prazo, liquidez e câmbio, sabendo que não há retorno garantido.",
            "Partir do princípio de que investimento internacional não tem risco de perda.",
        ],
        "correct": 0,
        "ok_msg": "Isso aí! Entender o risco e fazer boas perguntas vem antes de qualquer decisão.",
        "no_msg": "Revise: risco envolve incerteza e oscilação; não existe retorno garantido.",
    },
]

TEST_QUESTIONS = [
    {
        "id": "cota",
        "concept": "cota",
        "prompt": "Uma cota simulada custa US$ 200. O que a compra de uma cota representa?",
        "options": [
            "Uma fração conforme as regras do produto, não a totalidade do ativo.",
            "A posse de 100% da empresa ou do fundo.",
            "Um valor que nunca pode oscilar.",
        ],
        "correct": 0,
    },
    {
        "id": "tokenizacao",
        "concept": "tokenizacao",
        "prompt": "O que melhor descreve o limite de possuir um token ligado a uma cota?",
        "options": [
            "Garante lucro e liquidez imediata a qualquer momento.",
            "É uma representação digital; não impede perdas, não garante liquidez e não prova sozinho que o ativo existe.",
            "Elimina a necessidade de entender riscos e regras.",
        ],
        "correct": 1,
    },
    {
        "id": "carteira",
        "concept": "carteira",
        "prompt": "Qual frase resume corretamente o papel da diversificação entre moedas e ativos?",
        "options": [
            "Elimina 100% de todos os riscos possíveis.",
            "Ajuda a reduzir certos riscos de concentração, mas não elimina todos os riscos.",
            "Impede que o dólar ou qualquer ativo oscile.",
        ],
        "correct": 1,
    },
    {
        "id": "registro",
        "concept": "registro",
        "prompt": "O preço em dólar não mudou, mas o dólar caiu frente ao real. O que um registro em blockchain pode garantir?",
        "options": [
            "Que o saldo convertido em reais não cairá.",
            "Apenas que determinada movimentação foi registrada; não controla o câmbio nem o preço.",
            "Que o investimento terá liquidez imediata.",
        ],
        "correct": 1,
    },
    {
        "id": "risco",
        "concept": "risco",
        "prompt": "Antes de considerar um investimento internacional, qual atitude é mais cuidadosa?",
        "options": [
            "Verificar riscos, prazo, liquidez, custos e câmbio, sem presumir retorno garantido.",
            "Partir do princípio de que investimentos internacionais não podem gerar perdas.",
            "Escolher apenas pelo maior retorno simulado.",
        ],
        "correct": 0,
    },
]

GLOSSARY = [
    ("Cota", "Fração de um fundo, conjunto de ativos ou participação.", "Uma fatia de pizza.", "Uma fatia não muda sozinha, mas uma cota oscila com o mercado.", "CVM — Portal do Investidor"),
    ("Tokenização", "Representação digital de um ativo ou direito.", "Ingresso digital numerado.", "Não impede perdas, não garante liquidez e não prova sozinho que o ativo existe.", "CVM — Cuidados ao investir"),
    ("Carteira", "Conjunto de investimentos de uma pessoa ou estratégia.", "Mochila com itens variados.", "Diversificar reduz alguns riscos, mas não elimina todos.", "CVM — Cuidados ao investir"),
    ("Registro", "Anotação ou histórico de movimentações/estados.", "Comprovante de movimentação.", "Pode mostrar uma movimentação, mas não a qualidade do investimento.", "CVM — Cuidados ao investir"),
    ("Risco", "Possibilidade de o resultado diferir do esperado, incluindo perdas.", "Chuva ou vento no trajeto.", "Risco e retorno se relacionam; não há retorno garantido.", "CVM — Risco e retorno"),
]

# --- Header ---
col_icon, col_title, col_a11y = st.columns([0.8, 4.2, 1.5])
with col_icon:
    st.markdown(
        '<div class="bright-light-badge" role="img" aria-label="Luz brilhante">🔆</div>',
        unsafe_allow_html=True,
    )
with col_title:
    st.title("Trilha da Lina")
    st.caption("Aprenda sobre investimentos globais • painel educativo e interativo")
with col_a11y:
    st.button(
        "Aa Texto padrão" if st.session_state.large_text else "Aa Texto maior",
        on_click=toggle_large_text,
        key="btn_large_text",
    )

st.markdown(
    """
    <div class="hero-card">
      <div class="section-kicker" style="color:#b7f2cc !important">FINANÇAS • APRENDIZADO • CRESCIMENTO</div>
      <h2>Seu dinheiro, em uma perspectiva global.</h2>
      <p>Explore conceitos financeiros e teste cenários fictícios em reais e dólares — os números mudam enquanto você ajusta os controles.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

search_query = st.text_input(
    "🔎 Buscar nas aulas e no glossário",
    placeholder="Ex.: câmbio, dólar, tokenização, carteira, risco...",
    key="content_search",
)
if search_query.strip():
    query = search_query.strip().casefold()
    search_documents = [
        (concept["title"], "Aula", " ".join(
            str(concept[field]) for field in ("analogy", "limit", "example", "situation")
        ))
        for concept in CONCEPTS
    ]
    search_documents.extend(
        (term, "Glossário", f"{description} {analogy} {limit} {source}")
        for term, description, analogy, limit, source in GLOSSARY
    )
    matches = [
        (title, category, content)
        for title, category, content in search_documents
        if query in f"{title} {content}".casefold()
    ]
    if matches:
        st.caption(f"{len(matches)} resultado(s) encontrado(s)")
        for title, category, content in matches:
            st.markdown(
                f'<div class="search-result"><b>{category} · {title}</b><br>{content}</div>',
                unsafe_allow_html=True,
            )
    else:
        st.info("Nenhum resultado. Tente buscar por dólar, câmbio, risco ou carteira.")

st.warning(
    "**Aviso de Simulação:** Todos os valores, taxas, cotações e projeções são fictícios/sintéticos para fins educativos. "
    "Não há promessa de retorno nem aconselhamento personalizado ou recomendação de investimento, "
    "e os exemplos não representam taxas ou políticas reais da Glina."
)

step_names = ["1. Boas-vindas", "2. Pré-teste", "3. 5 Conceitos", "4. Perfil e Simulador", "5. Pós-teste"]
st.radio(
    "Navegação da trilha",
    options=list(range(len(step_names))),
    format_func=lambda i: step_names[i],
    index=st.session_state.step,
    horizontal=True,
    label_visibility="collapsed",
    key="step",
)

st.divider()

# --- Step 0: Welcome ---
if st.session_state.step == 0:
    st.header("Entenda 5 conceitos antes de dar o primeiro passo lá fora")
    st.info(
        "**Lina diz:** 'Oi! Muita gente fala em *cota, tokenização, carteira, registro* e *risco*, mas fica entre desconfiar e aceitar sem entender. "
        "Vamos passar por situações simples para você explicar tudo com as suas próprias palavras.'"
    )
    st.markdown("**Público-alvo:** Jovens adultos iniciantes (18–25 anos) que nunca investiram no exterior.")
    st.markdown("**Meta ao final:** Explicar o que é uma cota tokenizada, o que ela não garante, como separar câmbio/preço/registro e quais perguntas fazer antes de investir.")
    st.button("Começar Teste Antes da Trilha →", type="primary", on_click=go_to_step, args=(1,), key="btn_start_pre")

# --- Step 1: Pre-test ---
elif st.session_state.step == 1:
    st.header("Teste Antes da Trilha")
    st.write("Marque a alternativa que faz mais sentido hoje. A justificativa escrita é opcional e rápida.")

    for q in TEST_QUESTIONS:
        with st.container(border=True):
            st.subheader(f"Pergunta ({q['concept']})")
            st.write(q["prompt"])
            prev_idx = st.session_state.pre_answers.get(q["id"])
            choice = st.radio(
                "Escolha uma opção:",
                options=list(range(len(q["options"]))),
                format_func=lambda idx, opts=q["options"]: opts[idx],
                index=prev_idx,
                key=f"pre_radio_{q['id']}",
            )
            st.session_state.pre_answers[q["id"]] = choice

            st.caption("Opcional — escreva em 1 linha se quiser resumir sua lógica:")
            reason = st.text_area(
                "Sua justificativa (opcional):",
                value=st.session_state.pre_reasons.get(q["id"], ""),
                key=f"pre_reason_{q['id']}",
                label_visibility="collapsed",
                height=62,
            )
            st.session_state.pre_reasons[q["id"]] = reason

    c1, c2 = st.columns(2)
    with c1:
        st.button("← Voltar", on_click=go_to_step, args=(0,), key="btn_pre_back")
    with c2:
        st.button("Ir para os 5 Conceitos →", type="primary", on_click=go_to_step, args=(2,), key="btn_pre_next")

# --- Step 2: 5 Concepts ---
elif st.session_state.step == 2:
    st.header("Os 5 Conceitos em Situações do Dia a Dia")
    st.write("Leia cada conceito, veja o limite da analogia e tome uma decisão na situação prática.")

    for c in CONCEPTS:
        with st.expander(c["title"], expanded=True):
            st.write(f"**Analogia:** {c['analogy']}")
            st.write(f"**Limite da analogia:** {c['limit']}")
            st.write(f"**Exemplo:** {c['example']}")
            st.write(f"**Situação:** {c['situation']}")

            prev = st.session_state.concept_answers.get(c["id"])
            ans = st.radio(
                "Sua escolha:",
                options=[0, 1],
                format_func=lambda idx, opts=c["options"]: opts[idx],
                index=prev,
                key=f"concept_{c['id']}",
            )
            st.session_state.concept_answers[c["id"]] = ans

            if ans is None:
                st.caption("Selecione uma opção acima para ver o feedback.")
            elif ans == c["correct"]:
                st.success(f"✓ {c['ok_msg']}")
            else:
                st.error(f"✕ {c['no_msg']}")

    c1, c2 = st.columns(2)
    with c1:
        st.button("← Pré-teste", on_click=go_to_step, args=(1,), key="btn_concepts_back")
    with c2:
        st.button("Ir para Perfil e Simulador →", type="primary", on_click=go_to_step, args=(3,), key="btn_concepts_next")

# --- Step 3: Profile & 10-Year Simulation ---
elif st.session_state.step == 3:
    st.header("Perfil do Investidor e Simulador Fictício (10 Anos)")

    col1, col2, col3 = st.columns(3)
    with col1:
        risk = st.selectbox("Tolerância a oscilações", ["Baixa", "Média", "Alta"], index=1, key="sim_risk")
    with col2:
        horizon = st.selectbox("Horizonte", ["Até 2 anos", "2 a 5 anos", "5 a 10+ anos"], index=2, key="sim_horizon")
    with col3:
        goal = st.selectbox("Objetivo", ["Reserva", "Meta de médio prazo", "Longo prazo"], index=2, key="sim_goal")

    st.info(
        f"**Perfil simulado:** Tolerância **{risk}** • Horizonte **{horizon}** • Objetivo **{goal}**. "
        "Diversificar entre moedas e ativos ajuda a reduzir concentração, mas não elimina todos os riscos."
    )

    st.markdown('<div class="section-kicker">SIMULADOR AO VIVO · VALORES ILUSTRATIVOS</div>', unsafe_allow_html=True)
    st.subheader("Veja uma divisão fictícia entre reais e dólares")
    input_col, mix_col, time_col = st.columns(3)
    with input_col:
        starting_amount = st.number_input(
            "Valor inicial (R$)", min_value=100.0, max_value=1_000_000.0,
            value=10_000.0, step=500.0, key="simulation_start",
        )
    with mix_col:
        usd_pct = st.slider(
            "Parte em dólar (USD)", min_value=0, max_value=100, value=50, step=5,
            format="%d%%", key="sim_usd_pct",
        )
        brl_pct_preview = 100 - usd_pct
        st.caption(
            f"Divisão inicial: **{brl_pct_preview}% em Reais** e **{usd_pct}% em Dólar** (somam 100%). "
            "Se a parte em dólar diminui, a parte em reais aumenta."
        )
    with time_col:
        years = st.slider("Prazo da simulação", min_value=1, max_value=30, value=10, format="%d anos", key="sim_years")

    rate_col, brl_return_col = st.columns(2)
    with rate_col:
        exchange_rate = st.number_input(
            "Câmbio ilustrativo (R$ / US$)", min_value=0.1, max_value=100.0,
            value=5.0, step=0.1, format="%.2f", key="sim_fx_rate",
        )
    with brl_return_col:
        fx_change = st.slider("Variação anual do câmbio", -20, 20, 0, format="%d%%", key="sim_fx_change")

    return_col_brl, return_col_usd = st.columns(2)
    with return_col_brl:
        brl_return = st.slider("Variação anual BRL", -20, 30, 6, format="%d%%", key="sim_brl_return")
    with return_col_usd:
        usd_return = st.slider("Variação anual USD", -20, 30, 7, format="%d%%", key="sim_usd_return")

    brl_pct = 100 - usd_pct
    brl_share = starting_amount * brl_pct / 100
    usd_share = starting_amount * usd_pct / 100
    projected_brl = brl_share * (1 + brl_return / 100) ** years
    projected_usd = (usd_share / exchange_rate) * (1 + usd_return / 100) ** years
    projected_exchange_rate = exchange_rate * (1 + fx_change / 100) ** years
    projected_usd_in_brl = projected_usd * projected_exchange_rate
    projected_total = projected_brl + projected_usd_in_brl

    m1, m2, m3 = st.columns(3)
    m1.metric("Parte em reais hoje", format_brl(brl_share))
    m2.metric("Parte em dólares hoje", f"US$ {usd_share / exchange_rate:,.2f}")
    m3.metric(f"Total simulado em {years} anos", format_brl(projected_total))

    max_value = max(projected_brl, projected_usd_in_brl, 1)
    brl_bar_width = max(3, round(projected_brl / max_value * 100))
    usd_bar_width = max(3, round(projected_usd_in_brl / max_value * 100))
    st.markdown(
        f"""
        <div class="money-visual">
          <div class="section-kicker">VISUALIZAÇÃO DA SUA SIMULAÇÃO</div>
          <div class="money-row">
            <span class="money-coin">R$</span>
            <div style="flex:1">Parcela em reais · {format_brl(projected_brl)}
              <div class="money-bar" style="width:{brl_bar_width}%"></div>
            </div>
          </div>
          <div class="money-row">
            <span class="money-coin usd">$</span>
            <div style="flex:1">Parcela em dólares · US$ {projected_usd:,.2f}
              <div class="money-bar usd" style="width:{usd_bar_width}%"></div>
            </div>
            <strong>{format_brl(projected_usd_in_brl)}</strong>
          </div>
          <div style="color:#243d34;font-size:.88rem">
            A parte em dólar é convertida pelo câmbio projetado de R$ {projected_exchange_rate:.2f} por US$ 1.
            Barras e resultados são exemplos matemáticos, não previsões.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption(
        "Premissas fictícias ajustáveis: os retornos são compostos anualmente e o câmbio é aplicado à parcela em USD. "
        "Não incluem impostos, tarifas, inflação ou volatilidade real."
    )

    st.subheader("Três Cartões de Cenário Fictício")
    scenarios = [
        (
            "Ativo sobe e dólar cai",
            "📈 O ativo sobe +15% em dólar, mas o dólar cai -15% frente ao real.",
            "O ganho no ativo pode ser reduzido ou anulado pela queda cambial em reais.",
        ),
        (
            "Ativo cai e dólar sobe",
            "📉 O ativo cai -10% em dólar, mas o dólar sobe +18% frente ao real.",
            "A alta do dólar pode amenizar parte da queda em reais, sem garantir resultado positivo.",
        ),
        (
            "Resgate antes do prazo",
            "⏱️ Você precisa retirar o valor antes do prazo planejado.",
            "O resgate expõe você ao preço do momento e a possíveis limitações de liquidez.",
        ),
    ]
    scenario_choice = st.radio(
        "Escolha um cenário para destacar:",
        options=list(range(len(scenarios))),
        format_func=lambda index: scenarios[index][0],
        horizontal=True,
        key="scenario_choice",
    )
    for index, (title, example, takeaway) in enumerate(scenarios):
        selected_class = " selected" if index == scenario_choice else ""
        st.markdown(
            f"""
            <div class="scenario-card{selected_class}">
              <strong>{'✓ Em foco · ' if index == scenario_choice else ''}{title}</strong>
              <p>{example}</p>
              <small>{takeaway}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1, c2 = st.columns(2)
    with c1:
        st.button("← 5 Conceitos", on_click=go_to_step, args=(2,), key="btn_sim_back")
    with c2:
        st.button("Fazer Teste Depois da Trilha →", type="primary", on_click=go_to_step, args=(4,), key="btn_sim_next")

# --- Step 4: Post-test & Before/After ---
elif st.session_state.step == 4:
    st.header("Teste Depois da Trilha & Comparação Antes/Depois")
    st.write("Responda às perguntas abaixo. A justificativa escrita é opcional e rápida.")

    for q in TEST_QUESTIONS:
        with st.container(border=True):
            st.subheader(f"Pergunta ({q['concept']})")
            st.write(q["prompt"])
            prev_idx = st.session_state.post_answers.get(q["id"])
            choice = st.radio(
                "Escolha uma opção:",
                options=list(range(len(q["options"]))),
                format_func=lambda idx, opts=q["options"]: opts[idx],
                index=prev_idx,
                key=f"post_radio_{q['id']}",
            )
            st.session_state.post_answers[q["id"]] = choice

            st.caption("Opcional — escreva em 1 linha se quiser resumir sua lógica:")
            reason = st.text_area(
                "Sua justificativa (opcional):",
                value=st.session_state.post_reasons.get(q["id"], ""),
                key=f"post_reason_{q['id']}",
                label_visibility="collapsed",
                height=62,
            )
            st.session_state.post_reasons[q["id"]] = reason

    if st.button("Calcular Comparação Antes vs. Depois", type="primary", key="btn_calc_compare"):
        st.session_state.comparison = {
            "pre_score": sum(
                1
                for q in TEST_QUESTIONS
                if st.session_state.pre_answers.get(q["id"]) == q["correct"]
            ),
            "post_score": sum(
                1
                for q in TEST_QUESTIONS
                if st.session_state.post_answers.get(q["id"]) == q["correct"]
            ),
        }

    if st.session_state.comparison is not None:
        comparison = st.session_state.comparison
        st.success(
            f"**Resultado observado nesta sessão:** Pré-teste: "
            f"**{comparison['pre_score']}/{len(TEST_QUESTIONS)}** • Pós-teste: "
            f"**{comparison['post_score']}/{len(TEST_QUESTIONS)}**."
        )
        for q in TEST_QUESTIONS:
            pre_answer = st.session_state.pre_answers.get(q["id"])
            post_answer = st.session_state.post_answers.get(q["id"])
            pre_txt = "sem resposta" if pre_answer is None else (
                "correta" if pre_answer == q["correct"] else "incorreta"
            )
            post_txt = "sem resposta" if post_answer is None else (
                "correta" if post_answer == q["correct"] else "incorreta"
            )
            st.write(
                f"- **{q['concept'].capitalize()}:** antes **{pre_txt}** · depois **{post_txt}**"
            )

    st.button("← Voltar ao Simulador", on_click=go_to_step, args=(3,), key="btn_post_back")

st.divider()

# --- Glossary ---
st.header("Glossário em Linguagem Simples (Baseado nas Fontes Citadas)")
for term, desc, analogy, limit, src in GLOSSARY:
    st.markdown(f"**{term}** — {desc}")
    st.caption(f"Analogia: {analogy} | Limite: {limit} | Fonte: {src}")