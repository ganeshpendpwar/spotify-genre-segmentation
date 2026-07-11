import streamlit as st
import requests
import pandas as pd
import time

# Configure clean aesthetic layout configuration with modern minimalist structural attributes
st.set_page_config(
    page_title="NEURAL METRICS // AUDIO MATRIX", 
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- HYPER-DISTINCT HIGH-CONTRAST METALLIC & NEON KINETIC STUDIO STYLING ---
st.markdown("""
    <style>
    /* Import Premium Experimental Editorial & Display Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Clash+Display:wght@400;600;700&family=Cabinet+Grotesk:wght@800&family=IBM+Plex+Mono:wght@300;400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Clash Display', sans-serif;
        color: #ffffff;
    }
    
    .stApp {
        background: transparent !important;
    }

    /* ========================================================================= */
    /* 🎬 HIGH-END KINETIC STUDIO INTRO SPLASH ENGINE */
    /* ========================================================================= */
    .intro-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-color: #000000;
        z-index: 999999;
        display: flex;
        justify-content: center;
        align-items: center;
        animation: fadeOutMain 0.4s cubic-bezier(0.1, 0.8, 0.2, 1) forwards;
        animation-delay: 2.3s;
        pointer-events: none;
    }

    .intro-logo {
        font-family: 'Cabinet Grotesk', sans-serif;
        font-size: 8rem;
        font-weight: 800;
        color: transparent;
        -webkit-text-stroke: 2px #ffffff;
        letter-spacing: -4px;
        transform: scale(0.8);
        opacity: 0;
        animation: kineticReveal 2.0s cubic-bezier(0.25, 1, 0.5, 1) forwards;
    }

    @keyframes kineticReveal {
        0% { opacity: 0; transform: scale(0.7) rotate(-3deg); filter: blur(20px); }
        30% { opacity: 1; color: transparent; -webkit-text-stroke: 2px #ffffff; filter: blur(0px); }
        70% { opacity: 1; color: #ffffff; -webkit-text-stroke: 0px transparent; transform: scale(1.0); }
        100% { opacity: 0; transform: scale(1.4) rotate(2deg); filter: blur(15px); }
    }

    @keyframes fadeOutMain {
        0% { opacity: 1; visibility: visible; }
        100% { opacity: 0; visibility: hidden; }
    }
    /* ========================================================================= */

    /* Ultra-HD Slow Liquid Metallic Stream Background Frame */
    #ai-matrix-bg {
        position: fixed;
        right: 0;
        bottom: 0;
        min-width: 100%;
        min-height: 100%;
        width: auto;
        height: auto;
        z-index: -9999;
        object-fit: cover;
        opacity: 0.35; /* Crisp visibility for the fluid metal distortion */
        mix-blend-mode: color-dodge;
        pointer-events: none;
    }
    
    /* Editorial Layout Canvas Container */
    .main .block-container {
        background: rgba(0, 0, 0, 0.4) !important;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 4rem !important;
        margin-top: 20px;
    }
    
    /* Brutalist Editorial Headers */
    .platform-title {
        font-family: 'Cabinet Grotesk', sans-serif;
        font-weight: 800;
        font-size: 5rem;
        line-height: 0.9;
        letter-spacing: -3px;
        text-transform: uppercase;
        color: #ffffff;
        margin-bottom: 5px;
        margin-top: -30px;
    }
    
    .platform-sub-bar {
        font-family: 'IBM Plex Mono', monospace;
        color: #ff3366; /* Electric Crimson Accent */
        font-size: 0.95rem;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 50px;
    }
    
    /* High-Contrast Architectural Telemetry Elements */
    .hud-card {
        border-top: 4px solid #ffffff;
        background: transparent;
        padding: 1.5rem 0;
        text-align: left;
        margin-bottom: 20px;
    }
    
    .hud-value {
        font-family: 'Cabinet Grotesk', sans-serif;
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: -1px;
        line-height: 1;
        color: #ffffff;
    }
    
    .hud-value-alt {
        font-family: 'Cabinet Grotesk', sans-serif;
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: -1px;
        line-height: 1;
        color: #00ffcc; /* Hyper Cyan Accent */
    }
    
    .hud-label {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 0.75rem;
        color: #a3a3a3;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 6px;
    }
    
    /* High-Contrast Stark Sidebar Integration */
    section[data-testid="stSidebar"] {
        background-color: #000000 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Brutalist Data Table Custom Frame */
    div[data-testid="stDataFrame"] {
        border: 2px solid #ffffff !important;
        border-radius: 0px;
        background: #000000 !important;
    }
    
    /* Solid High-Contrast Neon-Trigger Action Strip */
    .stButton>button {
        background: #ffffff !important;
        color: #000000 !important;
        font-family: 'Cabinet Grotesk', sans-serif !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        border: none !important;
        border-radius: 0px !important; /* Sharp edges */
        padding: 1rem 3rem !important;
        width: 100% !important;
        transition: all 0.2s cubic-bezier(0.165, 0.84, 0.44, 1) !important;
    }
    .stButton>button:hover {
        background: #00ffcc !important; /* Switches to neon green-cyan instantly */
        color: #000000 !important;
        transform: translateY(-2px);
    }
    </style>
""", unsafe_allow_html=True)

# --- INJECTING THE KINETIC INTRO LAYER ---
st.markdown("""
    <div class="intro-overlay">
        <div class="intro-logo">MATRIX.AI</div>
    </div>
""", unsafe_allow_html=True)

# --- CONTINUOUS LIQUID CHROMIUM BACKDROP LOOP ---
st.markdown("""
    <video autoplay loop muted playsinline id="ai-matrix-bg">
        <source src="https://player.vimeo.com/external/494392694.hd.mp4?s=d32488820a4fe00a6e3c9fe34f6ba6e680d29729&profile_id=174&oauth2_token_id=57447761" type="video/mp4">
    </video>
""", unsafe_allow_html=True)

# --- MASTER BRUTALIST DISPLAY PANEL ---
st.markdown('<p class="platform-title">Spatial Vectors</p>', unsafe_allow_html=True)
st.markdown('<p class="platform-sub-bar">// ENGINE NODE: 09 // UNSUPERVISED ACOUSTIC GEOMETRIES</p>', unsafe_allow_html=True)

# --- SIDEBAR CONTROL TRACKS ---
with st.sidebar:
    st.markdown("### [ CONFIGURATION REGISTER ]")
    st.caption("Adjust clustering bounds below:")
    
    track_input = st.text_input(
        "INPUT STR.TRACK_NAME", 
        value="Blinding Lights",
        placeholder="Type target value registry track..."
    )
    
    num_recommendations = st.slider(
        "OUTPUT RESOLUTION RANGE (N)", 
        min_value=3, 
        max_value=15, 
        value=6,
        step=1
    )
    
    st.markdown("---")
    
    with st.expander("[ MATRIX USER LOG ]", expanded=False):
        st.markdown("""
        **[01 / KEY MATRIX INGEST]**  
        Provide exact casing text indices (`MIDDLE OF THE NIGHT` or `Workin' On It`).
        
        **[02 / PARAMETER RESOLUTION]**  
        Scale the target scalar bounding array with the resolution slider block.
        
        **[03 / VECTOR DECODE]**  
        Calculates distance clusters based on acoustic mathematical weights.
        """)
        
    st.markdown("---")
    st.caption("Studio System Engine Layer // Architecture Block Matrix Active Build.")

# --- ROUTING RUNTIME PIPELINES ---
if track_input:
    if st.button("EXECUTE LOGIC ARRAY MAPPING", use_container_width=True):
        with st.spinner("DECODING SPACE CLUSTERS..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/recommend",
                    json={"track_name": track_input, "top_n": num_recommendations}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    df_recs = pd.DataFrame(data)
                    df_recs.columns = [col.replace('_', ' ').upper() for col in df_recs.columns]
                    
                    st.markdown("### [ LOGIC ENGINE TELEMETRY ]")
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.markdown('<div class="hud-card"><div class="hud-value-alt">200</div><div class="hud-label">FastAPI Operational Node</div></div>', unsafe_allow_html=True)
                    with col2:
                        st.markdown(f'<div class="hud-card"><div class="hud-value">{num_recommendations} Units</div><div class="hud-label">Identified Neighbors</div></div>', unsafe_allow_html=True)
                    with col3:
                        st.markdown('<div class="hud-card"><div class="hud-value">K-M5</div><div class="hud-label">Mathematical Core Map</div></div>', unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("### [ MATRIX TOPOLOGY MAP RES ]")
                    
                    st.dataframe(
                        df_recs,
                        use_container_width=True,
                        hide_index=True
                    )
                    
                else:
                    st.error(f"🛰️ CORE MATRIX DECODE FAULT: {response.json().get('detail', 'Track missing from active data registers.')}")
            except requests.exceptions.ConnectionError:
                st.error("🔌 ENGINE DECOUPLE BREAK: Telemetry connection to FastAPI backend port 8000 is offline.")