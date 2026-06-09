import streamlit as st

class Smartphone:
    """Representa um Smartphone com atributos e comportamentos reais."""

    def __init__(self, marca: str, modelo: str, preco: float, bateria: int = 100):
        self.__marca = marca          # atributo privado
        self.__modelo = modelo        # atributo privado
        self.__preco = preco          # atributo privado
        self.__bateria = bateria      # atributo privado (0–100 %)
        self.__ligado = False
        self.__historico = []

    # ── Getters ──────────────────────────────────────────────
    def get_marca(self) -> str:
        return self.__marca

    def get_modelo(self) -> str:
        return self.__modelo

    def get_preco(self) -> float:
        return self.__preco

    def get_bateria(self) -> int:
        return self.__bateria

    def get_ligado(self) -> bool:
        return self.__ligado

    def get_historico(self) -> list:
        return list(self.__historico)

    # ── Setters ──────────────────────────────────────────────
    def set_marca(self, marca: str):
        self.__marca = marca

    def set_modelo(self, modelo: str):
        self.__modelo = modelo

    def set_preco(self, preco: float):
        if preco < 0:
            raise ValueError("Preço não pode ser negativo.")
        self.__preco = preco

    def set_bateria(self, bateria: int):
        if not (0 <= bateria <= 100):
            raise ValueError("Bateria deve estar entre 0 e 100.")
        self.__bateria = bateria

    # ── Métodos adicionais ───────────────────────────────────
    def ligar(self) -> str:
        if self.__bateria == 0:
            msg = "❌ Sem bateria! Carregue o smartphone antes de ligar."
        elif self.__ligado:
            msg = "⚠️ O smartphone já está ligado."
        else:
            self.__ligado = True
            msg = f"✅ {self.__marca} {self.__modelo} ligado com sucesso!"
        self.__historico.append(msg)
        return msg

    def desligar(self) -> str:
        if not self.__ligado:
            msg = "⚠️ O smartphone já está desligado."
        else:
            self.__ligado = False
            msg = f"🔴 {self.__marca} {self.__modelo} desligado."
        self.__historico.append(msg)
        return msg

    def carregar(self, carga: int = 20) -> str:
        anterior = self.__bateria
        self.__bateria = min(100, self.__bateria + carga)
        ganho = self.__bateria - anterior
        msg = f"🔋 Bateria carregada em +{ganho}%. Nível atual: {self.__bateria}%"
        self.__historico.append(msg)
        return msg

    def fazer_chamada(self, contato: str) -> str:
        if not self.__ligado:
            msg = "📵 Ligue o smartphone antes de fazer uma chamada."
        elif self.__bateria < 5:
            msg = "⚠️ Bateria crítica! Não é possível fazer chamadas."
        else:
            consumo = 5
            self.__bateria = max(0, self.__bateria - consumo)
            msg = f"📞 Chamada para {contato} realizada! Bateria: {self.__bateria}% (-{consumo}%)"
        self.__historico.append(msg)
        return msg

    def info(self) -> dict:
        return {
            "Marca": self.__marca,
            "Modelo": self.__modelo,
            "Preço": f"R$ {self.__preco:,.2f}",
            "Bateria": f"{self.__bateria}%",
            "Status": "Ligado ✅" if self.__ligado else "Desligado 🔴",
        }

    def __str__(self) -> str:
        return f"Smartphone({self.__marca} {self.__modelo}, R${self.__preco:.2f}, {self.__bateria}%)"


# ============================================================
# INTERFACE GRÁFICA — Streamlit
# ============================================================

st.set_page_config(
    page_title="Smartphone — POO com Streamlit",
    page_icon="📱",
    layout="centered",
)

st.title("📱 Modelagem OOP — Smartphone")
st.caption("Atividade: Programação Orientada a Objetos com Streamlit")

# ── Inicializa o objeto na sessão ────────────────────────────
if "smartphone" not in st.session_state:
    st.session_state.smartphone = None
if "resultado" not in st.session_state:
    st.session_state.resultado = ""

# ── Seção 1: Criar o smartphone ──────────────────────────────
st.header("1. Criar Smartphone")

with st.form("form_criar"):
    col1, col2 = st.columns(2)
    with col1:
        marca = st.text_input("Marca", value="Samsung", placeholder="Ex: Apple")
        modelo = st.text_input("Modelo", value="Galaxy S24", placeholder="Ex: iPhone 15")
    with col2:
        preco = st.number_input("Preço (R$)", min_value=0.0, value=2999.99, step=100.0, format="%.2f")
        bateria = st.slider("Bateria inicial (%)", min_value=0, max_value=100, value=80)

    criar = st.form_submit_button("🚀 Criar Smartphone", use_container_width=True)

if criar:
    if not marca or not modelo:
        st.error("Preencha a marca e o modelo.")
    else:
        st.session_state.smartphone = Smartphone(marca, modelo, preco, bateria)
        st.session_state.resultado = ""
        st.success(f"Smartphone **{marca} {modelo}** criado com sucesso!")

# ── Seção 2: Informações e Ações ─────────────────────────────
if st.session_state.smartphone:
    phone: Smartphone = st.session_state.smartphone

    st.header("2. Informações do Smartphone")
    info = phone.info()
    cols = st.columns(len(info))
    for col, (chave, valor) in zip(cols, info.items()):
        col.metric(chave, valor)

    st.progress(phone.get_bateria() / 100, text=f"Bateria: {phone.get_bateria()}%")
    st.divider()

    # ── Seção 3: Editar atributos via setters ─────────────────
    st.header("3. Editar Atributos (Setters)")
    with st.expander("✏️ Alterar dados do smartphone"):
        with st.form("form_editar"):
            nova_marca = st.text_input("Nova Marca", value=phone.get_marca())
            novo_modelo = st.text_input("Novo Modelo", value=phone.get_modelo())
            novo_preco = st.number_input("Novo Preço (R$)", min_value=0.0,
                                         value=phone.get_preco(), step=100.0, format="%.2f")
            salvar = st.form_submit_button("💾 Salvar alterações")
        if salvar:
            phone.set_marca(nova_marca)
            phone.set_modelo(novo_modelo)
            phone.set_preco(novo_preco)
            st.success("Atributos atualizados!")
            st.rerun()

    st.divider()

    # ── Seção 4: Ações / Métodos ──────────────────────────────
    st.header("4. Ações do Smartphone (Métodos)")

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        if st.button("⚡ Ligar", use_container_width=True):
            st.session_state.resultado = phone.ligar()
            st.rerun()
        if st.button("🔴 Desligar", use_container_width=True):
            st.session_state.resultado = phone.desligar()
            st.rerun()

    with col_b:
        carga = st.number_input("Carga (%)", min_value=1, max_value=100, value=20, key="carga")
        if st.button("🔋 Carregar Bateria", use_container_width=True):
            st.session_state.resultado = phone.carregar(carga)
            st.rerun()

    with col_c:
        contato = st.text_input("Contato", value="Mãe", key="contato")
        if st.button("📞 Fazer Chamada", use_container_width=True):
            st.session_state.resultado = phone.fazer_chamada(contato)
            st.rerun()

    if st.session_state.resultado:
        st.info(f"**Resultado:** {st.session_state.resultado}")

    st.divider()

    # ── Seção 5: Histórico ────────────────────────────────────
    st.header("5. Histórico de Ações")
    historico = phone.get_historico()
    if historico:
        for i, item in enumerate(reversed(historico), 1):
            st.write(f"{i}. {item}")
    else:
        st.caption("Nenhuma ação realizada ainda.")

    st.divider()

    # ── Seção 6: Representação textual ───────────────────────
    st.header("6. Representação do Objeto (`__str__`)")
    st.code(str(phone), language="python")

else:
    st.info("👆 Preencha o formulário acima e clique em **Criar Smartphone** para começar.")

# ── Rodapé ───────────────────────────────────────────────────
st.divider()
st.caption("Atividade de POO — Dispositivo Móvel: Smartphone | Streamlit + Python")
