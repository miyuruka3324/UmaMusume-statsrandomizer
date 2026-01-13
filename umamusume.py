import streamlit as st
import random

# --- CONFIGURATION ---
st.set_page_config(page_title="Character Aptitude Generator", page_icon="🏇", layout="centered")

# Custom CSS to match the dark theme and font styling
st.markdown("""
    <style>
    .main { background-color: #1e1e1e; }
    .stat-box {
        background-color: #262730;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #4a4a4a;
        margin-bottom: 20px;
    }
    h2 { color: #ffffff !important; text-align: center; }
    h3 { color: #a0a0a0 !important; font-size: 1.2rem !important; }
    .rank-text { font-weight: bold; font-size: 1.5rem; color: #ffbc00; }
    </style>
    """, unsafe_allow_html=True)

def get_random_stats():
    std_ranks = ['S', 'A', 'B', 'C', 'D', 'E', 'F', 'G']
    std_weights = [2, 10, 25, 25, 15, 10, 8, 5]
    surface_ranks = ['A', 'B', 'F']

    def pick_std():
        return random.choices(std_ranks, weights=std_weights)[0]

    # --- 1. Surface Logic ---
    surf_keys = ["Turf", "Dirt"]
    surface = {k: random.choice(surface_ranks) for k in surf_keys}
    if 'A' not in surface.values():
        surface[random.choice(surf_keys)] = 'A'

    # --- 2. Distance Logic ---
    dist_keys = ["Short", "Mile", "Medium", "Long"]
    distance = {k: pick_std() for k in dist_keys}
    if 'A' not in distance.values():
        distance[random.choice(dist_keys)] = 'A'

    # --- 3. Strategy Logic ---
    strat_keys = ["Front", "Pace", "Late", "End"]
    strategy = {k: pick_std() for k in strat_keys}
    if 'A' not in strategy.values():
        strategy[random.choice(strat_keys)] = 'A'

    return {"Surface": surface, "Distance": distance, "Strategy": strategy}

# --- APP UI ---
st.title("Aptitude Generator")

# Button to trigger randomization
if st.button("🎲 Generate Random Aptitude", use_container_width=True):
    data = get_random_stats()
    
    # --- SURFACE SECTION ---
    st.markdown("### Surface")
    with st.container():
        col1, col2 = st.columns(2)
        col1.metric("Turf", data['Surface']['Turf'])
        col2.metric("Dirt", data['Surface']['Dirt'])
    
    st.divider()

    # --- DISTANCE SECTION ---
    st.markdown("### Distance")
    d_col1, d_col2, d_col3, d_col4 = st.columns(4)
    d_col1.metric("Short", data['Distance']['Short'])
    d_col2.metric("Mile", data['Distance']['Mile'])
    d_col3.metric("Medium", data['Distance']['Medium'])
    d_col4.metric("Long", data['Distance']['Long'])

    st.divider()

    # --- STRATEGY SECTION ---
    st.markdown("### Strategy")
    s_col1, s_col2, s_col3, s_col4 = st.columns(4)
    s_col1.metric("Front", data['Strategy']['Front'])
    s_col2.metric("Pace", data['Strategy']['Pace'])
    s_col3.metric("Late", data['Strategy']['Late'])
    s_col4.metric("End", data['Strategy']['End'])
else:
    st.info("Click the button above to generate character stats.")

# Footer
st.caption("Weighted Logic: S is rare, A is guaranteed in each category.")