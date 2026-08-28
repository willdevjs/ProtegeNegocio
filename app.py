import streamlit as st
import string
import secrets


# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="ProtegeNegócio",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# ESTILO VISUAL
# ============================================================

st.markdown("""
<style>

    .main-title {
        font-size: 48px;
        font-weight: 800;
        margin-bottom: 0px;
    }

    .subtitle {
        font-size: 20px;
        margin-bottom: 30px;
    }

    .card {
        padding: 25px;
        border-radius: 15px;
        border: 1px solid rgba(128,128,128,0.25);
        margin-bottom: 20px;
    }

    .big-number {
        font-size: 45px;
        font-weight: bold;
    }

    .footer {
        text-align: center;
        margin-top: 50px;
        padding: 20px;
        opacity: 0.7;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# MENU
# ============================================================

st.sidebar.title("🛡️ ProtegeNegócio")

st.sidebar.write(
    "Educação em segurança digital para pequenos negócios."
)

pagina = st.sidebar.radio(
    "Navegação",
    [
        "🏠 Início",
        "🔐 Gerador de Senhas",
        "🛡️ Avaliação de Segurança",
        "🎣 Quiz de Segurança",
        "📚 Guia de Segurança",
        "ℹ️ Sobre o Projeto"
    ]
)


# ============================================================
# FUNÇÃO DO RODAPÉ
# ============================================================

def rodape():
    st.markdown(
        """
        <div class="footer">
            🛡️ ProtegeNegócio<br>
            Projeto desenvolvido para fins educacionais e acadêmicos.
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# PÁGINA INICIAL
# ============================================================

if pagina == "🏠 Início":

    st.markdown(
        '<div class="main-title">🛡️ ProtegeNegócio</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Segurança digital para pequenos negócios'
        '</div>',
        unsafe_allow_html=True
    )

    st.info(
        "O ProtegeNegócio é uma ferramenta educativa criada "
        "para ajudar pequenos empreendedores a compreender "
        "e melhorar seus hábitos de segurança digital."
    )

    st.header("🚀 O que você pode fazer aqui?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        ### 🔐 Senhas

        Gere senhas fortes e aleatórias para aumentar a
        segurança das suas contas.
        """)

    with col2:
        st.markdown("""
        ### 🛡️ Avaliação

        Descubra quais hábitos de segurança do seu negócio
        podem ser melhorados.
        """)

    with col3:
        st.markdown("""
        ### 🎣 Quiz

        Teste seus conhecimentos e aprenda a reconhecer
        golpes digitais.
        """)

    st.divider()

    st.header("🎯 Objetivo")

    st.write(
        """
        Pequenos empreendedores utilizam diariamente redes sociais,
        aplicativos de mensagens, sistemas de pagamento e serviços
        bancários. A falta de conhecimento sobre segurança digital
        pode aumentar o risco de golpes, perda de dados e invasões
        de contas.

        O ProtegeNegócio busca apresentar informações simples e
        práticas para auxiliar esses usuários na prevenção de
        problemas relacionados à segurança digital.
        """
    )

    st.warning(
        "💡 Dica: comece fazendo a Avaliação de Segurança "
        "para descobrir quais pontos precisam de mais atenção."
    )

    rodape()


# ============================================================
# GERADOR DE SENHAS
# ============================================================

elif pagina == "🔐 Gerador de Senhas":

    st.title("🔐 Gerador de Senhas")

    st.write(
        "Crie uma senha aleatória utilizando diferentes tipos "
        "de caracteres."
    )

    tamanho = st.slider(
        "Tamanho da senha",
        min_value=8,
        max_value=40,
        value=16
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        usar_maiusculas = st.checkbox(
            "Letras maiúsculas",
            value=True
        )

    with col2:
        usar_numeros = st.checkbox(
            "Números",
            value=True
        )

    with col3:
        usar_simbolos = st.checkbox(
            "Símbolos",
            value=True
        )

    if st.button(
        "🔐 Gerar Senha",
        use_container_width=True
    ):

        caracteres = string.ascii_lowercase

        if usar_maiusculas:
            caracteres += string.ascii_uppercase

        if usar_numeros:
            caracteres += string.digits

        if usar_simbolos:
            caracteres += "!@#$%&*()-_=+[]{}?"

        senha = "".join(
            secrets.choice(caracteres)
            for _ in range(tamanho)
        )

        st.success("Senha gerada com sucesso!")

        st.code(
            senha,
            language=None
        )

        st.caption(
            "💡 Evite reutilizar a mesma senha em diferentes serviços."
        )

    st.divider()

    st.subheader("🔒 Boas práticas para senhas")

    st.markdown("""
    - Use senhas diferentes para serviços diferentes.
    - Prefira senhas longas.
    - Evite nomes, datas de nascimento e informações pessoais.
    - Não compartilhe suas senhas.
    - Sempre que possível, utilize autenticação em dois fatores.
    """)

    rodape()


# ============================================================
# AVALIAÇÃO DE SEGURANÇA
# ============================================================

elif pagina == "🛡️ Avaliação de Segurança":

    st.title("🛡️ Avaliação de Segurança")

    st.write(
        "Responda às perguntas abaixo para obter uma avaliação "
        "educativa dos hábitos de segurança do seu negócio."
    )

    st.divider()

    pontos = 0

    respostas = []

    respostas.append(
        st.radio(
            "1. Você utiliza uma senha diferente para cada serviço importante?",
            ["Sim", "Não"],
            key="avaliacao_1"
        )
    )

    respostas.append(
        st.radio(
            "2. Você utiliza autenticação em dois fatores (2FA)?",
            ["Sim", "Não"],
            key="avaliacao_2"
        )
    )

    respostas.append(
        st.radio(
            "3. Você mantém o celular e o computador atualizados?",
            ["Sim", "Não"],
            key="avaliacao_3"
        )
    )

    respostas.append(
        st.radio(
            "4. Você realiza backup de informações importantes?",
            ["Sim", "Não"],
            key="avaliacao_4"
        )
    )

    respostas.append(
        st.radio(
            "5. Você verifica links antes de clicar?",
            ["Sim", "Não"],
            key="avaliacao_5"
        )
    )

    respostas.append(
        st.radio(
            "6. Você evita compartilhar códigos recebidos por SMS ou aplicativos?",
            ["Sim", "Não"],
            key="avaliacao_6"
        )
    )

    respostas.append(
        st.radio(
            "7. Os arquivos importantes do seu negócio possuem alguma proteção?",
            ["Sim", "Não"],
            key="avaliacao_7"
        )
    )

    if st.button(
        "📊 Calcular minha avaliação",
        use_container_width=True
    ):

        for resposta in respostas:

            if resposta == "Sim":
                pontos += 1

        percentual = int((pontos / 7) * 100)

        st.divider()

        st.subheader("📊 Resultado")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Pontuação",
                f"{pontos}/7"
            )

        with col2:
            st.metric(
                "Índice de segurança",
                f"{percentual}%"
            )

        if pontos <= 2:

            st.error(
                "🔴 Atenção! Seus hábitos de segurança precisam "
                "de melhorias importantes."
            )

            st.write(
                "Recomendamos começar utilizando senhas fortes, "
                "ativando o 2FA e realizando backups."
            )

        elif pontos <= 5:

            st.warning(
                "🟡 Seu nível de segurança é intermediário."
            )

            st.write(
                "Você já possui alguns bons hábitos, mas ainda "
                "existem pontos que podem ser melhorados."
            )

        else:

            st.success(
                "🟢 Muito bom! Seus hábitos apresentam um bom "
                "nível de segurança."
            )

            st.write(
                "Continue mantendo seus dispositivos atualizados "
                "e revisando suas práticas de segurança."
            )

    rodape()


# ============================================================
# QUIZ
# ============================================================

elif pagina == "🎣 Quiz de Segurança":

    st.title("🎣 Quiz de Segurança Digital")

    st.write(
        "Teste seus conhecimentos sobre golpes e segurança digital."
    )

    perguntas = [
        {
            "pergunta": "Você recebe uma mensagem dizendo que sua conta será bloqueada e pedindo para clicar em um link. O que deve fazer?",
            "opcoes": [
                "Clicar rapidamente para evitar o bloqueio",
                "Ignorar a mensagem e verificar diretamente no aplicativo oficial",
                "Enviar seus dados para confirmar a identidade"
            ],
            "resposta": "Ignorar a mensagem e verificar diretamente no aplicativo oficial"
        },
        {
            "pergunta": "Qual dessas é uma boa prática de segurança?",
            "opcoes": [
                "Usar a mesma senha em todos os sites",
                "Compartilhar sua senha com colegas",
                "Ativar autenticação em dois fatores"
            ],
            "resposta": "Ativar autenticação em dois fatores"
        },
        {
            "pergunta": "O que é phishing?",
            "opcoes": [
                "Um tipo de backup",
                "Uma tentativa de enganar alguém para obter informações",
                "Um programa de edição de fotos"
            ],
            "resposta": "Uma tentativa de enganar alguém para obter informações"
        },
        {
            "pergunta": "Qual atitude é mais segura ao receber um link desconhecido?",
            "opcoes": [
                "Clicar para descobrir o que é",
                "Compartilhar com outras pessoas",
                "Verificar a origem antes de acessar"
            ],
            "resposta": "Verificar a origem antes de acessar"
        },
        {
            "pergunta": "Por que é importante fazer backup?",
            "opcoes": [
                "Para aumentar o brilho do computador",
                "Para recuperar informações caso sejam perdidas",
                "Para deixar a internet mais rápida"
            ],
            "resposta": "Para recuperar informações caso sejam perdidas"
        }
    ]

    respostas_quiz = []

    for i, pergunta in enumerate(perguntas):

        st.subheader(
            f"{i + 1}. {pergunta['pergunta']}"
        )

        resposta = st.radio(
            "Escolha uma opção:",
            pergunta["opcoes"],
            key=f"quiz_{i}"
        )

        respostas_quiz.append(resposta)

        st.divider()

    if st.button(
        "🎯 Finalizar Quiz",
        use_container_width=True
    ):

        acertos = 0

        for i, pergunta in enumerate(perguntas):

            if respostas_quiz[i] == pergunta["resposta"]:
                acertos += 1

        percentual = int(
            (acertos / len(perguntas)) * 100
        )

        st.header("🏆 Resultado")

        st.metric(
            "Acertos",
            f"{acertos}/{len(perguntas)}"
        )

        st.progress(percentual / 100)

        if acertos == 5:

            st.success(
                "🏆 Excelente! Você demonstrou um ótimo conhecimento "
                "sobre segurança digital."
            )

        elif acertos >= 3:

            st.warning(
                "👍 Bom resultado! Continue estudando para melhorar "
                "seus conhecimentos."
            )

        else:

            st.error(
                "📚 Você precisa estudar um pouco mais sobre "
                "segurança digital."
            )

        st.info(
            "O quiz possui finalidade educativa e não substitui "
            "orientações profissionais de segurança da informação."
        )

    rodape()


# ============================================================
# GUIA DE SEGURANÇA
# ============================================================

elif pagina == "📚 Guia de Segurança":

    st.title("📚 Guia de Segurança Digital")

    st.write(
        "Confira algumas práticas simples que podem ajudar "
        "a proteger seu negócio."
    )

    with st.expander("🔐 1. Proteja suas senhas"):

        st.write(
            """
            Utilize senhas longas e diferentes para contas
            importantes. Evite utilizar informações fáceis
            de descobrir, como nomes e datas.
            """
        )

    with st.expander("🔑 2. Ative o 2FA"):

        st.write(
            """
            A autenticação em dois fatores adiciona uma camada
            extra de proteção. Mesmo que uma senha seja descoberta,
            o invasor poderá encontrar outra barreira.
            """
        )

    with st.expander("🎣 3. Cuidado com phishing"):

        st.write(
            """
            Golpes de phishing tentam convencer a vítima a
            fornecer informações ou acessar páginas falsas.
            Sempre verifique a origem das mensagens.
            """
        )

    with st.expander("💾 4. Faça backups"):

        st.write(
            """
            Mantenha cópias de segurança de documentos importantes,
            principalmente informações relacionadas ao funcionamento
            do negócio.
            """
        )

    with st.expander("💻 5. Mantenha seus dispositivos atualizados"):

        st.write(
            """
            Atualizações podem corrigir falhas de segurança.
            Sempre que possível, mantenha sistemas e aplicativos
            atualizados.
            """
        )

    with st.expander("📱 6. Proteja o celular"):

        st.write(
            """
            Utilize bloqueio de tela, biometria ou senha.
            Evite instalar aplicativos de fontes desconhecidas.
            """
        )

    with st.expander("🚨 7. Desconfie de urgência"):

        st.write(
            """
            Golpistas frequentemente tentam criar sensação de
            urgência. Antes de realizar pagamentos ou fornecer
            informações, pare e confirme a situação por um
            canal oficial.
            """
        )

    rodape()


# ============================================================
# SOBRE O PROJETO
# ============================================================

elif pagina == "ℹ️ Sobre o Projeto":

    st.title("ℹ️ Sobre o ProtegeNegócio")

    st.subheader("Projeto de Extensão")

    st.write(
        """
        O ProtegeNegócio foi desenvolvido como uma proposta
        de projeto de extensão acadêmica na área de Engenharia
        de Software.
        """
    )

    st.divider()

    st.subheader("🎯 Problema identificado")

    st.write(
        """
        Pequenos empreendedores utilizam diversas ferramentas
        digitais para administrar seus negócios, mas nem sempre
        possuem conhecimento suficiente sobre segurança da
        informação.

        Isso pode aumentar a exposição a golpes, phishing,
        roubo de contas, perda de dados e outros problemas
        relacionados ao ambiente digital.
        """
    )

    st.subheader("💡 Solução proposta")

    st.write(
        """
        Criar uma aplicação educativa, simples e acessível,
        capaz de apresentar boas práticas de segurança digital
        e permitir que o usuário teste seus conhecimentos.
        """
    )

    st.subheader("👥 Público-alvo")

    st.write(
        """
        Pequenos empreendedores, trabalhadores autônomos e
        pessoas que utilizam ferramentas digitais para suas
        atividades profissionais.
        """
    )

    st.subheader("🛠️ Tecnologias utilizadas")

    st.markdown("""
    - Python
    - Streamlit
    - Visual Studio Code
    - HTML/CSS integrado à interface do Streamlit
    """)

    st.subheader("📌 Funcionalidades")

    st.markdown("""
    ✅ Gerador de senhas

    ✅ Avaliação de segurança

    ✅ Quiz educativo

    ✅ Guia de boas práticas

    ✅ Interface web

    ✅ Sistema de pontuação
    """)

    st.success(
        "Este aplicativo possui finalidade educacional e "
        "faz parte de uma proposta acadêmica."
    )

    rodape()