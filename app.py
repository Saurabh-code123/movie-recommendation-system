import streamlit as st

st.set_page_config(
    page_title="ROS Executioners — Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"],
section[data-testid="stMain"] {
    background: #07090e !important;
    color: #e8e0d0;
    font-family: 'DM Sans', sans-serif;
}

#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

.block-container {
    max-width: 700px !important;
    padding: 0 1.5rem 5rem !important;
    margin: 0 auto !important;
}

@keyframes fadeUp  { from { opacity:0; transform:translateY(28px); } to { opacity:1; transform:translateY(0); } }
@keyframes shimmer { from { background-position:-200% center; } to { background-position:200% center; } }
@keyframes pulse   {
    0%,100% { box-shadow: 0 0 16px 2px rgba(220,38,38,.3); }
    50%      { box-shadow: 0 0 32px 6px rgba(220,38,38,.55); }
}

.hero {
    text-align: center;
    padding: 5rem 1rem 2.5rem;
    animation: fadeUp .9s ease both;
}

.film-rule {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    margin-bottom: 1.8rem;
}
.film-rule .dot  { width:6px; height:6px; border-radius:1px; background:#dc2626; display:inline-block; }
.film-rule .dash { width:30px; height:1px; background:linear-gradient(90deg,transparent,#dc2626,transparent); }
.film-rule .lbl  {
    font-size: 10px;
    letter-spacing: .22em;
    text-transform: uppercase;
    color: #dc2626;
    font-weight: 500;
}

.main-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(72px, 14vw, 108px);
    line-height: .9;
    letter-spacing: .04em;
    color: #f0ebe0;
    text-shadow: 0 2px 40px rgba(0,0,0,.9);
}
.main-title .red {
    background: linear-gradient(90deg, #dc2626 0%, #f87171 45%, #dc2626 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 3.5s linear infinite;
}

.tagline {
    margin-top: 1.1rem;
    font-size: 16px;
    font-weight: 300;
    color: #7a7570;
    letter-spacing: .06em;
}

.genre-strip {
    display: flex;
    gap: 7px;
    justify-content: center;
    flex-wrap: wrap;
    margin-top: 1.8rem;
}
.gpill {
    padding: 4px 13px;
    border: 1px solid rgba(220,38,38,.28);
    border-radius: 100px;
    font-size: 10px;
    letter-spacing: .14em;
    text-transform: uppercase;
    color: #7a7570;
    background: rgba(220,38,38,.06);
}

.card {
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 18px;
    padding: 2.4rem 2rem;
    margin-top: 2rem;
    position: relative;
    animation: fadeUp .9s ease .2s both;
}
.card::after {
    content: '';
    position: absolute;
    top: 0; left: 12%; right: 12%;
    height: 1px;
    background: linear-gradient(90deg, transparent, #dc2626, transparent);
}
.card-label {
    font-size: 10px;
    letter-spacing: .2em;
    text-transform: uppercase;
    color: #dc2626;
    margin-bottom: .7rem;
}

[data-testid="stSelectbox"] label { display: none !important; }
[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,.05) !important;
    border: 1px solid rgba(255,255,255,.09) !important;
    border-radius: 10px !important;
    color: #e8e0d0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
}
[data-testid="stSelectbox"] > div > div:hover {
    border-color: rgba(220,38,38,.45) !important;
}

.stButton > button {
    width: 100% !important;
    margin-top: .5rem !important;
    background: #dc2626 !important;
    color: #fff !important;
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 19px !important;
    letter-spacing: .12em !important;
    padding: 14px 0 !important;
    border: none !important;
    border-radius: 10px !important;
    transition: background .2s, transform .15s, box-shadow .2s !important;
    animation: pulse 2.8s ease-in-out infinite !important;
}
.stButton > button:hover {
    background: #b91c1c !important;
    transform: translateY(-2px) !important;
    animation: none !important;
    box-shadow: 0 8px 28px rgba(220,38,38,.4) !important;
}

[data-testid="stAlert"] {
    background: rgba(220,38,38,.07) !important;
    border: 1px solid rgba(220,38,38,.22) !important;
    border-radius: 10px !important;
    color: #c9c2b5 !important;
    font-family: 'DM Sans', sans-serif !important;
    margin-top: .8rem !important;
}

.stats {
    display: flex;
    justify-content: space-around;
    margin-top: 3rem;
    padding-top: 2rem;
    border-top: 1px solid rgba(255,255,255,.05);
    animation: fadeUp .9s ease .4s both;
}
.stat { text-align:center; }
.snum {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 36px;
    letter-spacing:.04em;
    color:#f0ebe0;
    line-height:1;
}
.snum b { color:#dc2626; font-weight:400; }
.sdesc {
    font-size:10px;
    letter-spacing:.15em;
    text-transform:uppercase;
    color:#4a4742;
    margin-top:4px;
}

.site-footer {
    text-align:center;
    margin-top:3.5rem;
    font-size:11px;
    letter-spacing:.1em;
    text-transform:uppercase;
    color:#2e2c28;
    animation: fadeUp .9s ease .6s both;
}
.site-footer span { color:#4a4742; }
</style>
""", unsafe_allow_html=True)


# HERO
st.markdown("""
<div class="hero">
    <div class="film-rule">
        <div class="dot"></div><div class="dot"></div>
        <div class="dash"></div>
        <div class="lbl">AI-Powered Discovery</div>
        <div class="dash"></div>
        <div class="dot"></div><div class="dot"></div>
    </div>
    <div class="main-title">ROS<br><span class="red">Executioners</span></div>
    <p class="tagline">Tell us one film you love — we'll find your next obsession.</p>
    <div class="genre-strip">
        <div class="gpill">Action</div>
        <div class="gpill">Sci-Fi</div>
        <div class="gpill">Drama</div>
        <div class="gpill">Thriller</div>
        <div class="gpill">Horror</div>
        <div class="gpill">Romance</div>
    </div>
</div>
""", unsafe_allow_html=True)


# CARD — open tag + label
st.markdown('<div class="card"><div class="card-label">🎬 Choose your reference film</div>', unsafe_allow_html=True)

movie_list = [
    "Avatar", "Titanic", "The Dark Knight", "Inception",
    "Interstellar", "The Godfather", "Pulp Fiction",
    "The Matrix", "Parasite", "Oppenheimer",
]

selected_movie = st.selectbox("Select a Movie", movie_list, label_visibility="collapsed")

if st.button("▶  FIND SIMILAR MOVIES"):
    st.info(f"🍿  Scanning the cinematic universe for films like **{selected_movie}** — backend integration coming soon.")

# CARD — close tag
st.markdown('</div>', unsafe_allow_html=True)


# STATS
st.markdown("""
<div class="stats">
    <div class="stat"><div class="snum">45<b>K+</b></div><div class="sdesc">Movies Indexed</div></div>
    <div class="stat"><div class="snum">98<b>%</b></div><div class="sdesc">Match Accuracy</div></div>
    <div class="stat"><div class="snum">12<b>+</b></div><div class="sdesc">Genres Covered</div></div>
    <div class="stat"><div class="snum">1<b>M+</b></div><div class="sdesc">Happy Watchers</div></div>
</div>
""", unsafe_allow_html=True)


# FOOTER
st.markdown("""
<div class="site-footer">Crafted with ❤ by <span>Team ROS Executioners</span></div>
""", unsafe_allow_html=True)