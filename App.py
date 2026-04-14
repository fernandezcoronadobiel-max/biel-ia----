import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import time
import re

st.set_page_config(page_title="BielIA", page_icon="🤖")

PREMIUM_CODE = "090313"

# -----------------------------
# CONEIXEMENT BÀSIC (mini-Wikipedia)
# -----------------------------
coneixement = {

    # CIÈNCIA
    "sol": "El Sol és una estrella formada sobretot d’hidrogen i heli. És la font principal de llum i calor de la Terra.",
    "planeta": "Un planeta és un cos celeste que gira al voltant d’una estrella i té forma gairebé esfèrica.",
    "llum": "La llum és una forma d’energia que viatja molt ràpid i ens permet veure el món.",
    "gravetat": "La gravetat és la força que fa que els objectes s’atreuen entre ells.",
    "volcà": "Un volcà és una obertura de la Terra per on surt magma, gasos i cendres.",
    "cicle de l’aigua": "L’aigua s’evapora, forma núvols i cau en forma de pluja en un cicle continu.",

    # NATURA
    "ecosistema": "Un ecosistema és un conjunt d’éssers vius que conviuen amb el seu entorn.",
    "animal": "Un animal és un ésser viu que pot moure’s, respirar i alimentar-se.",
    "planta": "Les plantes fan la fotosíntesi i produeixen oxigen.",
    "oceà": "Els oceans cobreixen la major part de la Terra i contenen molta vida.",

    # HISTÒRIA
    "antic egipte": "L’antic Egipte era una civilització famosa per les piràmides i els faraons.",
    "roma antiga": "Roma va ser una civilització molt important que va crear carreteres, lleis i un gran imperi.",
    "edat mitjana": "Període històric amb castells, cavallers i societats agrícoles.",
    "grans invents": "La roda, la brúixola, la impremta i l’electricitat han canviat la història.",

    # GEOGRAFIA
    "continent": "Un continent és una gran extensió de terra com Àsia, Europa o Àfrica.",
    "oceans": "Els oceans principals són el Pacífic, Atlàntic, Índic, Àrtic i Antàrtic.",
    "clima": "El clima és el conjunt de condicions atmosfèriques d’un lloc.",
    "espanya": "Espanya és un país d’Europa amb diverses cultures i llengües.",

    # TECNOLOGIA
    "ordinador": "Un ordinador és una màquina que processa informació i executa programes.",
    "internet": "Internet és una xarxa mundial que connecta milions de dispositius.",
    "servidor": "Un servidor guarda informació i la envia a altres dispositius.",
    "aplicació": "Una aplicació és un programa que serveix per fer una tasca concreta.",

    # ESPORT
    "futbol": "El futbol és un esport d’equip on dos equips intenten marcar gols amb els peus.",
    "baloncesto": "El bàsquet és un esport on s’intenta encistellar una pilota en una cistella elevada.",
    "tenis": "El tennis és un esport on dos jugadors colpegen una pilota amb una raqueta per sobre d’una xarxa.",
    "atletismo": "L’atletisme inclou córrer, saltar i llançar.",
    "natación": "La natació és un esport on s’avança per l’aigua amb diferents estils.",
    "ciclismo": "El ciclisme és un esport amb bicicleta en carretera, muntanya o pista.",
    "portero": "El porter és el jugador de futbol que defensa la porteria.",
    "mundial": "El Mundial de Futbol és un torneig internacional que es juga cada quatre anys.",
    "olimpiadas": "Els Jocs Olímpics són un esdeveniment esportiu mundial amb moltes disciplines.",
    "balonmano": "L’handbol és un esport d’equip jugat amb les mans.",
    "rugby": "El rugbi és un esport intens on es pot córrer amb la pilota a les mans.",
    "hockey": "L’hoquei es juga amb un pal per colpejar una pilota o pastilla.",
    "motogp": "La MotoGP és la categoria més alta de competicions de motociclisme.",
    "formula 1": "La Fórmula 1 és una competició de cotxes molt ràpids en circuits.",
    "judo": "El judo és un art marcial i esport olímpic japonès basat en desequilibrar i controlar l’adversari amb respecte.",

    # MATEMÀTIQUES
    "suma": "La suma és una operació per ajuntar quantitats.",
    "resta": "La resta és una operació per treure una quantitat d’una altra.",
    "multiplicacion": "La multiplicació és una suma repetida del mateix número.",
    "division": "La divisió serveix per repartir una quantitat en parts iguals.",
    "fraccion": "Una fracció representa una part d’un tot.",
    "numero primo": "Un número primer només es pot dividir per ell mateix i per 1.",
    "geometria": "La geometria estudia formes i figures.",
    "triangulo": "Un triangle és una figura amb tres costats.",
    "circulo": "Un cercle és una figura rodona amb tots els punts a la mateixa distància del centre.",
    "area": "L’àrea és la mesura de la superfície d’una figura.",
    "perimetro": "El perímetre és la suma dels costats d’una figura.",
    "algebra": "L’àlgebra utilitza lletres per representar números desconeguts.",
    "ecuacion": "Una equació és una igualtat amb una incògnita.",
    "porcentaje": "Un percentatge és una part d’un total com si fos 100.",
    "probabilidad": "La probabilitat és la possibilitat que passi un esdeveniment."
}

# -----------------------------
# ESTAT
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "premium" not in st.session_state:
    st.session_state.premium = False

if "last_topic" not in st.session_state:
    st.session_state.last_topic = None


# -----------------------------
# IA SUPER INTEL·LIGENT (MODE 2B)
# -----------------------------
def generar_resposta(user_msg: str) -> str:
    msg = user_msg.lower().strip()

    # Guardar últim missatge com a possible tema
    st.session_state.last_topic = msg

    # 1) OPERACIONS MATEMÀTIQUES SIMPLES
    numeros = re.findall(r"\d+", msg)
    if len(numeros) >= 2:
        a = int(numeros[0])
        b = int(numeros[1])

        if "sum" in msg or "suma" in msg or "+" in msg:
            return f"La suma de {a} + {b} és {a + b}."

        if "rest" in msg or "menos" in msg or "-" in msg:
            return f"La resta de {a} - {b} és {a - b}."

        if "multiplica" in msg or "multiplicacion" in msg or " por " in msg or "x" in msg:
            return f"La multiplicació de {a} × {b} és {a * b}."

        if "divide" in msg or "division" in msg or "/" in msg:
            if b == 0:
                return "No es pot dividir entre zero."
            return f"La divisió de {a} ÷ {b} és {a / b}."

    # 2) CONSULTA DE CONEIXEMENT (mini-Wikipedia)
    for clau in coneixement:
        if clau in msg:
            return coneixement[clau]

    # 3) DETECTAR SI VOL RESPOSTA LLARGA (frases naturals)
    vol_llarga = (
        "resposta llarga" in msg or
        "respuesta larga" in msg or
        "explica'm en detall" in msg or
        "explicación larga" in msg or
        "explicació extensa" in msg or
        "explica'm millor" in msg or
        "explicame mejor" in msg or
        "dona'm més detalls" in msg or
        "dame más detalles" in msg or
        "explica-ho bé" in msg or
        "explícamelo bien" in msg or
        "vull entendre-ho bé" in msg or
        "quiero entenderlo bien" in msg
    )

    if vol_llarga:
        # Intentar extreure tema del missatge
        tema = msg
        for t in [
            "resposta llarga", "respuesta larga", "explica'm", "explicame",
            "en detall", "en detalle", "explicació extensa", "explicación extensa",
            "explica-ho", "explícamelo", "millor", "mejor",
            "dona'm més detalls", "dame más detalles", "sobre", "acerca de"
        ]:
            tema = tema.replace(t, "")
        tema = tema.strip()

        # Si no hi ha tema, fem servir l’últim missatge com a tema
        if not tema and st.session_state.last_topic:
            tema = st.session_state.last_topic

        if not tema:
            tema = "això"

        return (
            f"Et dono una explicació clara i completa sobre **{tema}**. "
            f"Primer va bé entendre la idea general del tema. "
            f"Després podem mirar com funciona pas a pas i veure exemples que ho facin més fàcil. "
            f"En aquest cas, {tema} es pot entendre pensant en situacions quotidianes i comparacions senzilles. "
            f"També és important saber que hi ha diversos factors que hi influeixen i que tot està relacionat. "
            f"Això fa que {tema} sigui interessant, perquè no és només una cosa simple, sinó un conjunt d’elements que treballen junts. "
            f"Quan ho mires amb calma, la lògica que hi ha al darrere es veu molt més clara. "
            f"Amb aquesta manera de pensar, {tema} deixa de ser una cosa complicada i es converteix en alguna cosa que pots entendre pas a pas. "
            f"Espero que aquesta explicació t’hagi ajudat a veure **{tema}** d’una manera més clara i completa."
        )

    # 4) RESPOSTES NORMALS (curtes)
    if msg == "hola":
        return "Hola! Com estàs? Què vols preguntar."

    if "com estàs" in msg or "que tal" in msg:
        return "Estic bé! Preparat per ajudar-te. Digues."

    if "qui ets" in msg or "quien eres" in msg:
        return "Sóc BielIA, una IA creada per tu amb Python i Streamlit."

    if "què pots fer" in msg or "que puedes hacer" in msg:
        return "Puc parlar amb tu, respondre preguntes, fer càlculs simples i donar-te explicacions llargues quan tu les demanis."

    # 5) MODE PREMIUM / NORMAL
    if st.session_state.premium:
        return f"He entès el teu missatge: «{user_msg}». Si vols una explicació llarga, només demana-m'ho amb les teves paraules."
    else:
        time.sleep(1)
        return f"He rebut el teu missatge: «{user_msg}». Si vols explicacions llargues i funcions extra, activa el mode Premium."


# -----------------------------
# GENERADOR D'IMATGE AMB EMOJI GEGANT
# -----------------------------
def crear_imatge_des_de_prompt(prompt: str):
    emojis = {
        "gato": "🐱", "gatito": "🐱", "gat": "🐱",
        "perro": "🐶", "gos": "🐶",
        "pajaro": "🐦", "ocell": "🐦",
        "vaca": "🐮", "cerdo": "🐷",
        "mono": "🐵", "pez": "🐟",
        "videojuego": "🎮", "juego": "🎮", "gaming": "🎮",
        "futbol": "⚽", "baloncesto": "🏀", "tenis": "🎾",
        "feliz": "😄", "triste": "😢", "enfadado": "😡",
        "coche": "🚗", "libro": "📘", "fuego": "🔥",
        "ordenador": "💻", "telefono": "📱",
        "comida": "🍔", "pizza": "🍕", "helado": "🍦",
        "españa": "🇪🇸", "espanya": "🇪🇸",
        "francia": "🇫🇷", "mexico": "🇲🇽",
        "argentina": "🇦🇷", "brasil": "🇧🇷",
        "japon": "🇯🇵", "usa": "🇺🇸",
        "alemania": "🇩🇪", "italia": "🇮🇹",
        "catalunya": "🏴"
    }

    emoji = "✨"
    lower_prompt = prompt.lower()
    for palabra, emo in emojis.items():
        if palabra in lower_prompt:
            emoji = emo
            break

    img = Image.new("RGB", (800, 800), color=(255, 245, 230))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 250)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), emoji, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]

    x = (800 - w) // 2
    y = (800 - h) // 2

    draw.text((x, y), emoji, font=font, fill=(0, 0, 0))

    return img


# -----------------------------
# LECTOR D'ARXIUS (PREMIUM)
# -----------------------------
def llegir_arxiu(uploaded_file):
    if uploaded_file.type == "text/plain":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "application/json":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "text/csv":
        return uploaded_file.read().decode("utf-8")

    if uploaded_file.type == "application/pdf":
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
        except:
            return "No he pogut llegir el PDF."

    return "Format no suportat."


# -----------------------------
# INTERFÍCIE
# -----------------------------
st.title("🤖 BielIA")

with st.expander("🔐 BielIA Premium"):
    code_input = st.text_input("Codi premium:", type="password")
    if st.button("Activar premium"):
        if code_input == PREMIUM_CODE:
            st.session_state.premium = True
            st.success("🎉 Premium activat!")
        else:
            st.error("❌ Codi incorrecte.")


# CHAT
def enviar_missatge():
    msg = st.session_state.chat_input.strip()
    if msg:
        st.session_state.messages.append(("Usuari", msg))
        resposta = generar_resposta(msg)
        st.session_state.messages.append(("BielIA", resposta))
        st.session_state.chat_input = ""


st.subheader("💬 Xat BielIA")

for role, msg in st.session_state.messages:
    st.markdown(f"**{role}:** {msg}")

st.text_input(
    "Escriu un missatge:",
    key="chat_input",
    on_change=enviar_missatge
)

# FUNCIONS PREMIUM
st.markdown("---")
st.subheader("⭐ Funcions Premium")

if st.session_state.premium:
    img_prompt = st.text_input("Prompt per crear imatge (emoji gegant):")

    if st.button("Crear imatge"):
        if img_prompt.strip():
            img = crear_imatge_des_de_prompt(img_prompt)
            st.image(img, caption=f"Imatge generada per: {img_prompt}")

    uploaded_file = st.file_uploader("Puja un arxiu:", type=["txt", "pdf", "csv", "json"])
    if uploaded_file:
        st.markdown("### 📄 Contingut de l'arxiu:")
        st.write(llegir_arxiu(uploaded_file))
else:
    st.info("Activa el mode Premium per crear imatges i llegir arxius.")

# NETEJAR XAT
st.markdown("---")
if st.button("🧹 Netejar conversa"):
    st.session_state.messages = []
