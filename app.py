import streamlit as st
import random
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="APL Cricket Strategy Simulator",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&family=Share+Tech+Mono&display=swap');

/* ── Root variables ── */
:root {
    --bg-primary:    #090e1a;
    --bg-card:       #0f1829;
    --bg-card2:      #111e35;
    --accent-gold:   #f5c518;
    --accent-cyan:   #00d4ff;
    --accent-red:    #ff4757;
    --accent-green:  #2ed573;
    --text-primary:  #e8f4fd;
    --text-muted:    #7a9cbf;
    --border:        rgba(0,212,255,0.18);
    --glow-cyan:     0 0 18px rgba(0,212,255,0.35);
    --glow-gold:     0 0 18px rgba(245,197,24,0.35);
}

/* ── Global ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: 'Rajdhani', sans-serif !important;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1120 0%, #0d1830 100%) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text-primary) !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ── Header banner ── */
.apl-header {
    background: linear-gradient(135deg, #090e1a 0%, #0f1f3d 50%, #091428 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 22px 32px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
    box-shadow: var(--glow-cyan), inset 0 1px 0 rgba(255,255,255,0.06);
}
.apl-header::before {
    content: '';
    position: absolute;
    top: -40%; left: -10%;
    width: 420px; height: 420px;
    background: radial-gradient(circle, rgba(0,212,255,0.08) 0%, transparent 70%);
    pointer-events: none;
}
.apl-logo {
    font-family: 'Orbitron', sans-serif;
    font-size: 2rem;
    font-weight: 900;
    background: linear-gradient(90deg, var(--accent-gold), var(--accent-cyan));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    line-height: 1.1;
}
.apl-sub {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    color: var(--text-muted);
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-top: 2px;
}
.apl-badge {
    display: inline-block;
    background: linear-gradient(90deg, var(--accent-gold), #e6a000);
    color: #000;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 20px;
    letter-spacing: 1px;
    margin-top: 6px;
}
.live-dot {
    display: inline-block;
    width: 10px; height: 10px;
    background: var(--accent-red);
    border-radius: 50%;
    margin-right: 6px;
    animation: pulse-red 1.2s infinite;
    vertical-align: middle;
}
@keyframes pulse-red {
    0%,100% { box-shadow: 0 0 0 0 rgba(255,71,87,0.7); }
    50%      { box-shadow: 0 0 0 7px rgba(255,71,87,0); }
}

/* ── Cards ── */
.card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 20px;
    margin-bottom: 18px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.4);
}
.card-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--accent-cyan);
    margin-bottom: 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(0,212,255,0.15);
}

/* ── Score display ── */
.score-board {
    background: linear-gradient(135deg, #0d1f3c, #091428);
    border: 1px solid rgba(245,197,24,0.3);
    border-radius: 14px;
    padding: 18px 22px;
    text-align: center;
    box-shadow: var(--glow-gold);
}
.score-main {
    font-family: 'Orbitron', sans-serif;
    font-size: 2.8rem;
    font-weight: 900;
    color: var(--accent-gold);
    line-height: 1;
}
.score-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1rem;
    color: var(--text-muted);
    margin-top: 4px;
}
.over-badge {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.1rem;
    color: var(--accent-cyan);
    background: rgba(0,212,255,0.08);
    border: 1px solid rgba(0,212,255,0.25);
    border-radius: 8px;
    padding: 6px 14px;
    display: inline-block;
}

/* ── Choice buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #0f1e38, #152840) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    padding: 10px 16px !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #162a4a, #1e3c66) !important;
    border-color: var(--accent-cyan) !important;
    box-shadow: var(--glow-cyan) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Submit button special ── */
div[data-testid="stButton"]:last-of-type > button {
    background: linear-gradient(135deg, #c9a800, var(--accent-gold)) !important;
    color: #000 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 2px !important;
    border: none !important;
    box-shadow: var(--glow-gold) !important;
}

/* ── Result panel ── */
.result-good {
    background: linear-gradient(135deg, rgba(46,213,115,0.12), rgba(46,213,115,0.04));
    border: 1px solid rgba(46,213,115,0.4);
    border-radius: 12px;
    padding: 16px 20px;
    color: var(--accent-green);
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
}
.result-bad {
    background: linear-gradient(135deg, rgba(255,71,87,0.12), rgba(255,71,87,0.04));
    border: 1px solid rgba(255,71,87,0.4);
    border-radius: 12px;
    padding: 16px 20px;
    color: var(--accent-red);
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
}
.result-mid {
    background: linear-gradient(135deg, rgba(245,197,24,0.10), rgba(245,197,24,0.03));
    border: 1px solid rgba(245,197,24,0.35);
    border-radius: 12px;
    padding: 16px 20px;
    color: var(--accent-gold);
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
}

/* ── Situation tag ── */
.situation-tag {
    display: inline-block;
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.3);
    color: var(--accent-cyan);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.85rem;
    font-family: 'Share Tech Mono', monospace;
    letter-spacing: 1px;
}

/* ── Leaderboard table ── */
.lb-row {
    display: flex;
    align-items: center;
    padding: 10px 14px;
    margin-bottom: 6px;
    border-radius: 10px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    transition: background 0.2s;
}
.lb-rank {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    width: 32px;
    flex-shrink: 0;
}
.rank-1 { color: var(--accent-gold); }
.rank-2 { color: #c0c0c0; }
.rank-3 { color: #cd7f32; }
.rank-other { color: var(--text-muted); }
.lb-name { flex: 1; padding: 0 12px; font-weight: 600; }
.lb-score {
    font-family: 'Share Tech Mono', monospace;
    color: var(--accent-cyan);
    font-size: 0.95rem;
}

/* ── Selected state highlight ── */
.selected-label {
    background: rgba(0,212,255,0.12);
    border: 1px solid var(--accent-cyan);
    border-radius: 8px;
    padding: 6px 14px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.9rem;
    color: var(--accent-cyan);
    display: inline-block;
    margin-top: 4px;
}

/* ── Metric boxes ── */
.metric-box {
    background: var(--bg-card2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    text-align: center;
}
.metric-val {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--accent-gold);
}
.metric-lbl {
    font-size: 0.78rem;
    color: var(--text-muted);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 2px;
}

/* ── Insight box ── */
.insight-box {
    background: linear-gradient(135deg, #0c1a2e, #0f2040);
    border-left: 3px solid var(--accent-gold);
    border-radius: 0 10px 10px 0;
    padding: 14px 18px;
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.02rem;
    line-height: 1.55;
    color: #c8dff0;
}

/* ── Responsive tweaks ── */
@media (max-width: 768px) {
    .apl-logo { font-size: 1.3rem; }
    .score-main { font-size: 2rem; }
}

/* ── Divider ── */
.fancy-divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--accent-cyan), transparent);
    margin: 20px 0;
    opacity: 0.4;
}

/* ── Selectbox / inputs dark ── */
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextInput > div > div > input {
    background: #0f1829 !important;
    color: var(--text-primary) !important;
    border-color: var(--border) !important;
}
.stExpander {
    background: #0d1829 !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "session_score":       0,
        "decisions_made":      0,
        "tactical_merit_hist": [],
        "last_result":         None,
        "last_insight":        None,
        "field_choice":        None,
        "bowl_choice":         None,
        # Admin overrides
        "admin_over":          random.randint(1, 20),
        "admin_captain_move":  random.choice(["Fast", "Spin", "Medium"]),
        "admin_pitch":         random.choice([
            "Spin Friendly", "Pace Friendly", "Batting Friendly", "Damp/Green"
        ]),
        "admin_score":         f"{random.randint(60,180)}/{random.randint(1,7)}",
        "match_phase":         None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()


# ─────────────────────────────────────────────
# MATCH SITUATION ENGINE
# ─────────────────────────────────────────────
SITUATIONS = [
    ("Powerplay — High Run Rate",        "Powerplay"),
    ("Powerplay — Tight Contest",        "Powerplay"),
    ("Middle Overs — Spin Friendly Pitch","Middle"),
    ("Middle Overs — Consolidation Phase","Middle"),
    ("Death Overs — Wickets Falling",    "Death"),
    ("Death Overs — Batting Explosion",  "Death"),
    ("Middle Overs — Pace Dominating",   "Middle"),
]

def get_situation():
    over = st.session_state.admin_over
    pitch = st.session_state.admin_pitch
    if over <= 6:
        phase = "Powerplay"
        if pitch in ["Pace Friendly", "Damp/Green"]:
            label = "Powerplay — Pace Threat Early On"
        else:
            label = "Powerplay — High Run Rate"
    elif over <= 15:
        phase = "Middle"
        if pitch == "Spin Friendly":
            label = "Middle Overs — Spin Friendly Pitch"
        elif pitch in ["Pace Friendly", "Damp/Green"]:
            label = "Middle Overs — Pace Dominating"
        else:
            label = "Middle Overs — Batting Friendly Track"
    else:
        phase = "Death"
        label = "Death Overs — Wickets Falling"
    return label, phase


# ─────────────────────────────────────────────
# TACTICAL MERIT SCORING
# ─────────────────────────────────────────────
MERIT_TABLE = {
    # (phase, pitch_keyword, bowl_choice) → merit, insight_snippet
    ("Powerplay",  "Pace",    "Fast"):   (88, "Great call! Fast bowlers thrive in the Powerplay on a pace-friendly track, nipping it off the seam."),
    ("Powerplay",  "Spin",    "Spin"):   (52, "Risky choice — spinners rarely dominate the Powerplay. Batsmen look to attack."),
    ("Powerplay",  "Batting", "Spin"):   (48, "Spin in Powerplay on a flat deck is high-risk. Pace is usually preferred here."),
    ("Powerplay",  "Damp",    "Fast"):   (90, "Excellent! A damp pitch + pacers in the Powerplay is the best combo — expect seam movement."),
    ("Middle",     "Spin",    "Spin"):   (92, "Masterclass! Spinners on a turning track in the middle overs is textbook cricket strategy."),
    ("Middle",     "Batting", "Fast"):   (55, "Decent, but on a flat pitch the batsmen can take on pace. Consider mixing it up."),
    ("Middle",     "Pace",    "Fast"):   (80, "Smart — pace on a pace-friendly track in the middle overs keeps scoring in check."),
    ("Middle",     "Pace",    "Spin"):   (45, "Spin on a pace track in the middle overs is a gamble. Batsmen may pounce."),
    ("Death",      "Batting", "Fast"):   (75, "Good instinct — yorker-specialists can restrict even on flat decks in death overs."),
    ("Death",      "Spin",    "Spin"):   (68, "Brave choice. Death-over spinners need accuracy; expect a fight."),
    ("Death",      "Pace",    "Fast"):   (82, "Solid! Pace in the death on a seaming pitch is the natural choice."),
    ("Death",      "Batting", "Spin"):   (44, "Risky — spinners in death overs on a flat pitch can leak runs easily."),
}

FIELD_MERIT = {
    ("Powerplay",  "Attacking"):  10,
    ("Powerplay",  "Defensive"):  -5,
    ("Powerplay",  "Spread"):      5,
    ("Middle",     "Spread"):     10,
    ("Middle",     "Defensive"):   5,
    ("Middle",     "Attacking"):  -5,
    ("Death",      "Defensive"):  10,
    ("Death",      "Spread"):      5,
    ("Death",      "Attacking"): -10,
}

def compute_merit(phase, pitch, bowl_choice, field_choice):
    # Find best partial key match for pitch
    pitch_key = "Batting"
    for k in ["Spin", "Pace", "Damp", "Batting"]:
        if k.lower() in pitch.lower():
            pitch_key = k
            break

    key = (phase, pitch_key, bowl_choice)
    base_merit, insight = MERIT_TABLE.get(key, (60, "Interesting tactical choice — results may vary depending on the bowler available."))
    field_bonus = FIELD_MERIT.get((phase, field_choice), 0)
    merit = min(100, max(0, base_merit + field_bonus))

    # Compose full insight
    full_insight = insight
    if field_bonus > 5:
        full_insight += f" Your {field_choice.lower()} field placement added {field_bonus} bonus points — well read!"
    elif field_bonus < -5:
        full_insight += f" However, an {field_choice.lower()} field in this phase cost you {abs(field_bonus)} points — a defensive setup would've been better."
    return merit, full_insight


# ─────────────────────────────────────────────
# CAPTAIN MOVE GENERATOR
# ─────────────────────────────────────────────
def get_captain_move():
    """Use admin override if set, else random."""
    return st.session_state.admin_captain_move


# ─────────────────────────────────────────────
# GAUGE CHART
# ─────────────────────────────────────────────
def make_gauge(merit_score):
    if merit_score >= 80:
        bar_color = "#2ed573"
    elif merit_score >= 55:
        bar_color = "#f5c518"
    else:
        bar_color = "#ff4757"

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=merit_score,
        number={"font": {"color": bar_color, "size": 38, "family": "Orbitron"}, "suffix": ""},
        gauge={
            "axis": {
                "range": [0, 100],
                "tickcolor": "#7a9cbf",
                "tickwidth": 1,
                "tickfont": {"color": "#7a9cbf", "size": 10},
            },
            "bar": {"color": bar_color, "thickness": 0.28},
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 50],   "color": "rgba(255,71,87,0.12)"},
                {"range": [50, 75],  "color": "rgba(245,197,24,0.10)"},
                {"range": [75, 100], "color": "rgba(46,213,115,0.10)"},
            ],
            "threshold": {
                "line": {"color": "white", "width": 2},
                "thickness": 0.8,
                "value": merit_score,
            },
        },
        title={"text": "TACTICAL MERIT", "font": {"color": "#7a9cbf", "size": 12, "family": "Orbitron"}},
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=20, r=20),
        height=220,
        font=dict(family="Rajdhani"),
    )
    return fig


# ─────────────────────────────────────────────
# LEADERBOARD DATA
# ─────────────────────────────────────────────
LEADERBOARD = [
    ("🥇", "Rohit_Thinks", 2840, "Gujarat"),
    ("🥈", "CricketNerd99", 2610, "Hyderabad"),
    ("🥉", "PitchWizard_07", 2445, "Gujarat"),
    ("4",  "SpinKing_Anil",  2190, "Hyderabad"),
    ("5",  "DeathOver_Dev",  2030, "Gujarat"),
    ("6",  "YourScore",
     st.session_state.session_score, "Fan"),
]


# ─────────────────────────────────────────────
# SIDEBAR — LIVE EVENT ADMIN
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:12px 0 6px;'>
        <span style='font-family:Orbitron;font-size:1.1rem;font-weight:900;
        background:linear-gradient(90deg,#f5c518,#00d4ff);
        -webkit-background-clip:text;-webkit-text-fill-color:transparent;
        background-clip:text;'>⚡ APL ADMIN</span>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("🔒  Live Event Admin Panel", expanded=False):
        st.markdown("<small style='color:#7a9cbf;'>Override with real match data</small>", unsafe_allow_html=True)
        admin_over = st.number_input("Current Over", min_value=1, max_value=20, value=st.session_state.admin_over, step=1)
        admin_score = st.text_input("Current Score (e.g. 145/3)", value=st.session_state.admin_score)
        admin_captain = st.selectbox("Actual Captain's Bowling Change",
                                     ["Fast", "Spin", "Medium"],
                                     index=["Fast", "Spin", "Medium"].index(st.session_state.admin_captain_move))
        admin_pitch = st.selectbox("Pitch Condition",
                                   ["Spin Friendly", "Pace Friendly", "Batting Friendly", "Damp/Green"],
                                   index=["Spin Friendly", "Pace Friendly", "Batting Friendly", "Damp/Green"].index(st.session_state.admin_pitch))
        if st.button("⚡ UPDATE LIVE DATA"):
            st.session_state.admin_over = admin_over
            st.session_state.admin_score = admin_score
            st.session_state.admin_captain_move = admin_captain
            st.session_state.admin_pitch = admin_pitch
            st.success("✅ Live data updated!")
            st.rerun()

    st.markdown("<hr style='border:1px solid rgba(0,212,255,0.12);margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style='font-family:Rajdhani;font-size:0.9rem;color:#7a9cbf;'>
        <div style='margin-bottom:8px;'>
            <span style='color:#00d4ff;font-weight:700;'>MATCH</span> GT vs SRH
        </div>
        <div style='margin-bottom:8px;'>
            <span style='color:#00d4ff;font-weight:700;'>OVER</span> {st.session_state.admin_over}/20
        </div>
        <div style='margin-bottom:8px;'>
            <span style='color:#00d4ff;font-weight:700;'>PITCH</span> {st.session_state.admin_pitch}
        </div>
        <div>
            <span style='color:#f5c518;font-weight:700;'>YOUR SCORE</span> {st.session_state.session_score} pts
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<hr style='border:1px solid rgba(0,212,255,0.12);margin:16px 0;'>", unsafe_allow_html=True)
    if st.button("🔄 Reset My Session"):
        for key in ["session_score","decisions_made","tactical_merit_hist","last_result","last_insight","field_choice","bowl_choice"]:
            st.session_state[key] = 0 if "score" in key or "made" in key else ([] if "hist" in key else None)
        st.rerun()


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="apl-header">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <div>
            <div class="apl-logo">🏏 AGENT PREMIER LEAGUE</div>
            <div class="apl-sub">Cricket Strategy Simulator</div>
            <span class="apl-badge">GT vs SRH · LIVE</span>
        </div>
        <div style="text-align:right;">
            <div style="font-family:'Share Tech Mono';font-size:1.5rem;color:#f5c518;font-weight:700;">
                {st.session_state.admin_score}
            </div>
            <div style="font-family:Rajdhani;color:#7a9cbf;font-size:0.85rem;letter-spacing:2px;">GUJARAT TITANS</div>
            <div style="margin-top:6px;">
                <span class="live-dot"></span>
                <span style="font-family:Rajdhani;color:#ff4757;font-size:0.85rem;font-weight:700;letter-spacing:2px;">LIVE</span>
                &nbsp;&nbsp;
                <span class="over-badge">Over {st.session_state.admin_over}</span>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CURRENT SITUATION
# ─────────────────────────────────────────────
situation_label, match_phase = get_situation()
st.session_state.match_phase = match_phase

col_sit1, col_sit2, col_sit3 = st.columns([2, 1, 1])
with col_sit1:
    st.markdown(f"<span class='situation-tag'>📊 {situation_label}</span>", unsafe_allow_html=True)
with col_sit2:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-val">{st.session_state.session_score}</div>
        <div class="metric-lbl">Your Points</div>
    </div>
    """, unsafe_allow_html=True)
with col_sit3:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-val">{st.session_state.decisions_made}</div>
        <div class="metric-lbl">Decisions</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<hr class='fancy-divider'>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN COLUMNS
# ─────────────────────────────────────────────
left_col, right_col = st.columns([1, 1], gap="large")

# ── LEFT: FAN INPUT ──
with left_col:
    st.markdown("<div class='card-title'>🧠 YOUR TACTICAL DECISION</div>", unsafe_allow_html=True)

    # Field Placement
    st.markdown("<div style='font-family:Rajdhani;font-size:0.85rem;color:#7a9cbf;letter-spacing:2px;text-transform:uppercase;margin-bottom:8px;'>Field Placement</div>", unsafe_allow_html=True)
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        if st.button("⚔️ Attacking"):
            st.session_state.field_choice = "Attacking"
    with fc2:
        if st.button("🛡️ Defensive"):
            st.session_state.field_choice = "Defensive"
    with fc3:
        if st.button("🌐 Spread"):
            st.session_state.field_choice = "Spread"

    if st.session_state.field_choice:
        st.markdown(f"<span class='selected-label'>✓ {st.session_state.field_choice}</span>", unsafe_allow_html=True)
    else:
        st.markdown("<span style='color:#7a9cbf;font-size:0.85rem;font-family:Rajdhani;'>No selection yet</span>", unsafe_allow_html=True)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    # Bowling Change
    st.markdown("<div style='font-family:Rajdhani;font-size:0.85rem;color:#7a9cbf;letter-spacing:2px;text-transform:uppercase;margin-bottom:8px;'>Bowling Change</div>", unsafe_allow_html=True)
    bc1, bc2, bc3 = st.columns(3)
    with bc1:
        if st.button("🔥 Fast"):
            st.session_state.bowl_choice = "Fast"
    with bc2:
        if st.button("🌀 Spin"):
            st.session_state.bowl_choice = "Spin"
    with bc3:
        if st.button("🎯 Medium"):
            st.session_state.bowl_choice = "Medium"

    if st.session_state.bowl_choice:
        st.markdown(f"<span class='selected-label'>✓ {st.session_state.bowl_choice}</span>", unsafe_allow_html=True)
    else:
        st.markdown("<span style='color:#7a9cbf;font-size:0.85rem;font-family:Rajdhani;'>No selection yet</span>", unsafe_allow_html=True)

    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

    # Submit
    submit = st.button("🚀  SUBMIT DECISION")

    if submit:
        if not st.session_state.field_choice or not st.session_state.bowl_choice:
            st.warning("⚠️ Please select both a Field Placement AND a Bowling Change before submitting.")
        else:
            captain_move = get_captain_move()
            merit, insight = compute_merit(
                match_phase,
                st.session_state.admin_pitch,
                st.session_state.bowl_choice,
                st.session_state.field_choice,
            )
            st.session_state.tactical_merit_hist.append(merit)

            # Points: merit scaled + match bonus
            points_earned = int(merit * 0.4)
            if st.session_state.bowl_choice == captain_move:
                points_earned += 30
                captain_match = True
            else:
                captain_match = False

            st.session_state.session_score += points_earned
            st.session_state.decisions_made += 1
            st.session_state.last_insight = insight
            st.session_state.last_result = {
                "merit":         merit,
                "captain_move":  captain_move,
                "your_bowl":     st.session_state.bowl_choice,
                "your_field":    st.session_state.field_choice,
                "captain_match": captain_match,
                "points":        points_earned,
            }
            # Reset choices for next over
            st.session_state.field_choice = None
            st.session_state.bowl_choice  = None
            st.rerun()


# ── RIGHT: LIVE FEED + GAUGE ──
with right_col:
    st.markdown("<div class='card-title'>📡 LIVE MATCH INTEL</div>", unsafe_allow_html=True)

    # Score board
    st.markdown(f"""
    <div class="score-board">
        <div class="score-main">{st.session_state.admin_score}</div>
        <div class="score-sub">Gujarat Titans · Over {st.session_state.admin_over}/20</div>
        <div style="margin-top:10px;">
            <span style="font-family:Rajdhani;color:#7a9cbf;font-size:0.85rem;">
                Pitch: <span style="color:#f5c518;">{st.session_state.admin_pitch}</span>
                &nbsp;|&nbsp;
                Captain's Move: <span style="color:#00d4ff;">{st.session_state.admin_captain_move}</span>
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    # Result of last decision
    if st.session_state.last_result:
        r = st.session_state.last_result
        if r["captain_match"] and r["merit"] >= 75:
            css_class = "result-good"
            icon = "🎯"
            verdict = f"PERFECT! You matched the Captain AND showed great tactical merit. +{r['points']} pts"
        elif r["merit"] >= 70:
            css_class = "result-good"
            icon = "✅"
            verdict = f"Strong tactical call! +{r['points']} pts"
        elif r["merit"] >= 50:
            css_class = "result-mid"
            icon = "🤔"
            verdict = f"Decent thinking, but room to improve. +{r['points']} pts"
        else:
            css_class = "result-bad"
            icon = "❌"
            verdict = f"Risky move — the situation called for something different. +{r['points']} pts"

        st.markdown(f"""
        <div class="{css_class}">
            {icon} {verdict}<br>
            <span style="font-size:0.88rem;opacity:0.8;">
                Your bowl: <b>{r['your_bowl']}</b> | Captain: <b>{r['captain_move']}</b>
                {"&nbsp;✓ Matched!" if r['captain_match'] else ""}
            </span>
        </div>
        """, unsafe_allow_html=True)

    # Gauge
    if st.session_state.tactical_merit_hist:
        latest_merit = st.session_state.tactical_merit_hist[-1]
        st.plotly_chart(make_gauge(latest_merit), use_container_width=True, config={"displayModeBar": False})
    else:
        st.markdown("""
        <div style="text-align:center;padding:40px 20px;color:#7a9cbf;font-family:Rajdhani;font-size:1rem;">
            🎯 Make your first decision to see your Tactical Merit score
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# STRATEGY INSIGHT
# ─────────────────────────────────────────────
if st.session_state.last_insight:
    st.markdown("<hr class='fancy-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>💡 STRATEGY INSIGHT</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='insight-box'>🧠 {st.session_state.last_insight}</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MERIT HISTORY CHART
# ─────────────────────────────────────────────
if len(st.session_state.tactical_merit_hist) > 1:
    st.markdown("<hr class='fancy-divider'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>📈 YOUR TACTICAL MERIT — OVER HISTORY</div>", unsafe_allow_html=True)

    hist = st.session_state.tactical_merit_hist
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(
        x=list(range(1, len(hist) + 1)),
        y=hist,
        mode="lines+markers",
        line=dict(color="#00d4ff", width=2.5),
        marker=dict(color="#f5c518", size=8, line=dict(color="#00d4ff", width=1.5)),
        fill="tozeroy",
        fillcolor="rgba(0,212,255,0.06)",
        name="Merit Score",
    ))
    fig_line.add_hline(y=75, line_dash="dot", line_color="rgba(46,213,115,0.4)",
                       annotation_text="Expert Zone", annotation_font_color="#2ed573")
    fig_line.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani", color="#7a9cbf"),
        margin=dict(t=10, b=30, l=40, r=20),
        height=200,
        xaxis=dict(title="Decision #", gridcolor="rgba(255,255,255,0.05)", zeroline=False),
        yaxis=dict(title="Merit", range=[0, 105], gridcolor="rgba(255,255,255,0.05)", zeroline=False),
        showlegend=False,
    )
    st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})


# ─────────────────────────────────────────────
# LEADERBOARD
# ─────────────────────────────────────────────
st.markdown("<hr class='fancy-divider'>", unsafe_allow_html=True)
st.markdown("<div class='card-title'>🏆 TOP CRICKET MINDS — LEADERBOARD</div>", unsafe_allow_html=True)

# Update leaderboard with current session score
sorted_lb = sorted(
    [
        ("🥇", "Rohit_Thinks", 2840, "Gujarat"),
        ("🥈", "CricketNerd99", 2610, "Hyderabad"),
        ("🥉", "PitchWizard_07", 2445, "Gujarat"),
        ("4",  "SpinKing_Anil",  2190, "Hyderabad"),
        ("5",  "DeathOver_Dev",  2030, "Gujarat"),
        ("—",  "⭐ You",         st.session_state.session_score, "Fan"),
    ],
    key=lambda x: x[2], reverse=True
)

lb_html = ""
for i, (_, name, score, team) in enumerate(sorted_lb):
    rank_icons = ["🥇", "🥈", "🥉"]
    rank_display = rank_icons[i] if i < 3 else str(i + 1)
    rank_class   = ["rank-1", "rank-2", "rank-3"][i] if i < 3 else "rank-other"
    highlight    = "background:rgba(245,197,24,0.06);border-color:rgba(245,197,24,0.2);" if name == "⭐ You" else ""
    team_badge_color = "#00d4ff" if team == "Gujarat" else ("#f5c518" if team == "Hyderabad" else "#2ed573")
    lb_html += f"""
    <div class="lb-row" style="{highlight}">
        <span class="lb-rank {rank_class}">{rank_display}</span>
        <span class="lb-name">{name}
            <span style="font-size:0.75rem;color:{team_badge_color};margin-left:6px;">{team}</span>
        </span>
        <span class="lb-score">{score:,} pts</span>
    </div>
    """
st.markdown(lb_html, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center;padding:28px 0 10px;color:#3a5a7a;font-family:Rajdhani;font-size:0.82rem;letter-spacing:2px;">
    AGENT PREMIER LEAGUE &nbsp;·&nbsp; CRICKET STRATEGY SIMULATOR &nbsp;·&nbsp; GT vs SRH
    <br><span style="font-size:0.7rem;opacity:0.5;">Built for the APL Community · {datetime.now().strftime('%d %b %Y')}</span>
</div>
""", unsafe_allow_html=True)
