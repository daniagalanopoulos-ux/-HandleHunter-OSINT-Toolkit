import streamlit as st
from ip_module import get_ip_info
from username_module import check_username
from email_module import check_email_domain

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HandleHunter OSINT",
    page_icon="🕵️",
    layout="wide"
)

# ── Custom CSS: dark terminal aesthetic ────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Exo+2:wght@300;600;800&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #060b14;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(0,255,180,0.08) 0%, transparent 70%),
        linear-gradient(rgba(0,255,180,0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,255,180,0.04) 1px, transparent 1px);
    background-size: 100% 100%, 40px 40px, 40px 40px;
    font-family: 'Share Tech Mono', monospace;
}

[data-testid="stAppViewContainer"] > .main { padding-top: 0rem; }
[data-testid="stHeader"] { background: transparent; }
section[data-testid="stSidebar"] { display: none; }

.hero {
    text-align: center;
    padding: 3rem 1rem 1.5rem;
}
.hero h1 {
    font-family: 'Exo 2', sans-serif;
    font-weight: 800;
    font-size: clamp(2.2rem, 5vw, 3.8rem);
    color: #ffffff;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin: 0;
    text-shadow: 0 0 30px rgba(0,255,180,0.5), 0 0 60px rgba(0,255,180,0.2);
}
.hero .sub {
    font-family: 'Share Tech Mono', monospace;
    color: #00ffb4;
    font-size: 0.85rem;
    letter-spacing: 0.3em;
    margin-top: 0.5rem;
    opacity: 0.8;
}
.hero .divider {
    width: 120px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00ffb4, transparent);
    margin: 1.2rem auto 0;
}

[data-testid="stTabs"] button {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.15em !important;
    color: #4a7c6f !important;
    border-bottom: 2px solid transparent !important;
    padding: 0.6rem 1.4rem !important;
    transition: all 0.2s ease;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #00ffb4 !important;
    border-bottom: 2px solid #00ffb4 !important;
    background: rgba(0,255,180,0.05) !important;
}
[data-testid="stTabs"] button:hover {
    color: #00ffb4 !important;
    background: rgba(0,255,180,0.04) !important;
}

.module-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(0,255,180,0.15);
    border-radius: 8px;
    padding: 2rem 2.5rem;
    margin: 1.5rem 0;
    box-shadow: 0 0 40px rgba(0,255,180,0.04), inset 0 1px 0 rgba(255,255,255,0.04);
}
.module-title {
    font-family: 'Exo 2', sans-serif;
    font-weight: 600;
    font-size: 1.1rem;
    color: #00ffb4;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}
.module-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(0,255,180,0.3), transparent);
}

[data-testid="stTextInput"] input {
    background: rgba(0,0,0,0.5) !important;
    border: 1px solid rgba(0,255,180,0.25) !important;
    border-radius: 4px !important;
    color: #e0fff5 !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.95rem !important;
    padding: 0.6rem 1rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="stTextInput"] input:focus {
    border-color: #00ffb4 !important;
    box-shadow: 0 0 0 2px rgba(0,255,180,0.15) !important;
}
[data-testid="stTextInput"] label {
    color: #4a7c6f !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.12em !important;
}

[data-testid="stButton"] button {
    background: transparent !important;
    border: 1px solid #00ffb4 !important;
    color: #00ffb4 !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.2em !important;
    padding: 0.55rem 2rem !important;
    border-radius: 3px !important;
    transition: all 0.2s ease !important;
    text-transform: uppercase !important;
}
[data-testid="stButton"] button:hover {
    background: rgba(0,255,180,0.1) !important;
    box-shadow: 0 0 20px rgba(0,255,180,0.2) !important;
}

[data-testid="stSuccess"] {
    background: rgba(0,255,180,0.07) !important;
    border: 1px solid rgba(0,255,180,0.4) !important;
    border-radius: 4px !important;
    color: #a0ffe0 !important;
    font-family: 'Share Tech Mono', monospace !important;
}
[data-testid="stError"] {
    background: rgba(255,60,60,0.06) !important;
    border: 1px solid rgba(255,60,60,0.3) !important;
    border-radius: 4px !important;
    font-family: 'Share Tech Mono', monospace !important;
}
[data-testid="stWarning"] {
    background: rgba(255,200,0,0.06) !important;
    border: 1px solid rgba(255,200,0,0.3) !important;
    border-radius: 4px !important;
    font-family: 'Share Tech Mono', monospace !important;
}
[data-testid="stInfo"] {
    background: rgba(0,180,255,0.06) !important;
    border: 1px solid rgba(0,180,255,0.25) !important;
    border-radius: 4px !important;
    font-family: 'Share Tech Mono', monospace !important;
    color: #a0e8ff !important;
}

[data-testid="stCode"] {
    background: rgba(0,0,0,0.6) !important;
    border: 1px solid rgba(0,255,180,0.15) !important;
    border-radius: 4px !important;
    font-family: 'Share Tech Mono', monospace !important;
    color: #00ffb4 !important;
}

[data-testid="stCaptionContainer"] {
    color: #4a7c6f !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.78rem !important;
}

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #060b14; }
::-webkit-scrollbar-thumb { background: rgba(0,255,180,0.2); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Hero Banner ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>⬡ HandleHunter</h1>
    <div class="sub">// OPEN SOURCE INTELLIGENCE TOOLKIT //</div>
    <div class="divider"></div>
</div>
""", unsafe_allow_html=True)

# ── Tabs ───────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["  🌐  IP INVESTIGATOR  ", "  👤  USERNAME HUNTER  ", "  📧  EMAIL PROFILER  "])

# ── TAB 1: IP INVESTIGATOR ────────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    st.markdown('<div class="module-title">🌐 IP & Domain Investigator</div>', unsafe_allow_html=True)
    target_ip = st.text_input("TARGET IP ADDRESS", placeholder="e.g. 8.8.8.8", key="ip_input")
    if st.button("INITIATE TRACE", key="ip_btn"):
        if target_ip:
            with st.spinner("Routing through geolocation nodes..."):
                result = get_ip_info(target_ip)
                if result:
                    st.success("✔  TARGET LOCATED")
                    st.info(f"**COUNTRY :** {result['country']}")
                    st.info(f"**CITY    :** {result['city']}")
                    st.info(f"**ISP     :** {result['isp']}")
                else:
                    st.error("✘  Could not locate information for that IP.")
        else:
            st.warning("⚠  Please enter an IP address.")
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 2: USERNAME HUNTER ────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    st.markdown('<div class="module-title">👤 Username Hunter</div>', unsafe_allow_html=True)
    target_user = st.text_input("TARGET USERNAME", placeholder="e.g. torvalds", key="user_input")
    if st.button("BEGIN HUNT", key="user_btn"):
        if target_user:
            with st.spinner(f"Scanning platforms for '{target_user}'..."):
                results = check_username(target_user)
                for site, data in results.items():
                    if data["status"] == "FOUND":
                        st.success(f"✔  **{site}** — FOUND  →  [View Profile]({data['url']})")
                    elif data["status"] == "NOT FOUND":
                        st.error(f"✘  **{site}** — Not Found")
                    elif data["status"] == "MANUAL CHECK":
                        st.warning(f"⚠  **{site}** — Blocks automated scans. [Check manually]({data['url']})")
                    else:
                        note = data.get("note", "")
                        st.warning(f"⚠  **{site}** — Connection error {f'({note})' if note else ''}")
        else:
            st.warning("⚠  Please enter a username.")
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 3: EMAIL PROFILER ─────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="module-card">', unsafe_allow_html=True)
    st.markdown('<div class="module-title">📧 Email Domain Profiler</div>', unsafe_allow_html=True)
    target_email = st.text_input("TARGET EMAIL ADDRESS", placeholder="e.g. target@protonmail.com", key="email_input")
    if st.button("PROFILE DOMAIN", key="email_btn"):
        if target_email:
            with st.spinner(f"Querying DNS records for {target_email}..."):
                result = check_email_domain(target_email)
                if result["status"] == "SUCCESS":
                    st.success(f"✔  DOMAIN EXTRACTED: **{result['domain']}**")
                    st.markdown("**Mail Exchange (MX) Records:**")
                    for mx in result["mx_records"]:
                        st.code(mx)
                    st.caption("💡 Tip: 'google.com' → Google Workspace  |  'outlook.com' → Microsoft 365  |  'protonmail.ch' → ProtonMail")
                else:
                    st.error(f"✘  {result['message']}")
        else:
            st.warning("⚠  Please enter an email address.")
    st.markdown('</div>', unsafe_allow_html=True)