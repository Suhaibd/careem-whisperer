import streamlit as st
import pandas as pd

# Set Page Config (Using Careem-inspired branding colors)
st.set_page_config(
    page_title="Careem Partner Whisperer",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the sleek Careem aesthetic (Vibrant Green, clean dark text)
st.markdown("""
    <style>
    :root {
        --primary-color: #4CAF50;
    }
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border-left: 5px solid #2ecc71;
        margin-bottom: 15px;
    }
    .metric-card.danger {
        border-left: 5px solid #e74c3c;
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #2c3e50;
    }
    .metric-label {
        font-size: 14px;
        color: #7f8c8d;
    }
    .badge-healthy {
        background-color: #d4edda;
        color: #155724;
        padding: 3px 8px;
        border-radius: 15px;
        font-size: 12px;
        font-weight: bold;
    }
    .badge-risk {
        background-color: #f8d7da;
        color: #721c24;
        padding: 3px 8px;
        border-radius: 15px;
        font-size: 12px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 1. Mock Data Setup
@st.cache_data
def load_merchant_data():
    return [
        {
            "id": "M001", "name": "Shawarma Express", "health": 98, "status": "Healthy",
            "acceptance": "95%", "prep_delay": "3.2m", "rating_trend": "+0.1", "drop": "2%",
            "bottleneck": "None - High Performing Partner.",
            "prompt_subject": "maintaining their excellent performance"
        },
        {
            "id": "M002", "name": "Burger Joint Central", "health": 48, "status": "High Churn Risk",
            "acceptance": "72%", "prep_delay": "12.5m", "rating_trend": "-0.4", "drop": "35%",
            "bottleneck": "Low Order Acceptance (72%) and High Prep Delays (12.5m). This is cascading into customer rating drops.",
            "prompt_subject": "streamlining kitchen handovers and stepping up order acceptance"
        },
        {
            "id": "M003", "name": "Pizza House", "health": 82, "status": "Healthy",
            "acceptance": "88%", "prep_delay": "4.1m", "rating_trend": "0.0", "drop": "5%",
            "bottleneck": "Acceptance rate is slightly below target (88%).",
            "prompt_subject": "optimizing acceptance rates during rush hours"
        },
        {
            "id": "M004", "name": "Falafel Corner", "health": 95, "status": "Healthy",
            "acceptance": "99%", "prep_delay": "1.5m", "rating_trend": "+0.2", "drop": "-8%",
            "bottleneck": "None - Exceptional growth and operations.",
            "prompt_subject": "co-marketing opportunities to scale even further"
        },
        {
            "id": "M005", "name": "Sushi World", "health": 35, "status": "High Churn Risk",
            "acceptance": "65%", "prep_delay": "15.2m", "rating_trend": "-0.6", "drop": "42%",
            "bottleneck": "Severe Prep Delays (15.2m) combined with massive Order Volume Drop (42%). High likelihood of self-churn.",
            "prompt_subject": "simplifying complex menu items during peak hours to save time"
        }
    ]

merchants = load_merchant_data()

# Helper function to generate mock AI responses locally (eliminating need for live API keys during evaluation)
def generate_ai_nudge(merchant):
    name = merchant["name"]
    subject = merchant["prompt_subject"]
    
    if merchant["status"] == "Healthy":
        return f"""**Subject:** Green Light Partners! Let's scale {name} even further 🚀

Hi Team {name},

First off, a massive thank you from the Careem Food team. Your operational scores are fantastic right now (Health Rating: {merchant['health']}/100!). 

Because you are absolutely crushing it, we want to help you scale. We are offering you a **free featured banner credit** on the Careem app next weekend to boost your exposure even further. 

Keen to lock this in? Let's quickly sync!
[👉 Click to Claim Your Banner Credit]"""
    
    else:
        return f"""**Subject:** We've got your back, {name}! Let's make peak hours a breeze 💚

Hi Partner,

We know how incredibly busy running a kitchen gets, especially when food delivery demand spikes. Looking at the data, we noticed that delivery handovers and order acceptance rates have hit a temporary bottleneck recently.

We're in this together. To help you smooth out kitchen workflows, we want to invite you to:
1. **Try Menu Pausing:** A brief 10-minute pause option during peak rushes so your team can catch up on prep.
2. **Dedicated Careem Support:** We'd love to jump on a brief 10-minute operational call to see if we can optimize driver coordinate handovers.

As an incentive, we'll slice **5% off our commission fees** for the next 7 days as soon as we kick off this optimization check-in together.

Can we support you with a quick call?
[👉 Book a 10-Min Session with a Careem Ops Specialist]"""

# --- Dashboard Layout ---

# Sidebar: Merchant Selection List
st.sidebar.markdown("<h2 style='color:#2ecc71;'>🟢 Careem Food</h2>", unsafe_allow_html=True)
st.sidebar.markdown("### Merchant Success Hub")
st.sidebar.write("Select a restaurant partner to inspect:")

# Sidebar Cards
selected_index = 0
for i, m in enumerate(merchants):
    badge = f"<span class='badge-healthy'>Healthy ({m['health']})</span>" if m['status'] == "Healthy" else f"<span class='badge-risk'>Risk ({m['health']})</span>"
    
    # Custom button-style interaction using Streamlit's native buttons
    if st.sidebar.button(f"{m['name']}", key=f"btn_{m['id']}", use_container_width=True):
        selected_index = i

selected_merchant = merchants[selected_index]

# Main Area Header
st.title("💚 The Careem Partner Whisperer")
st.markdown("Predicting churn and prescribing support for Careem Merchant partners.")

st.markdown("---")

# Active Partner Overview Section
col_name, col_status = st.columns([2, 1])
with col_name:
    st.subheader(f"Current Profile: **{selected_merchant['name']}** (`{selected_merchant['id']}`)")
with col_status:
    status_color = "green" if selected_merchant['status'] == "Healthy" else "red"
    st.markdown(f"Status: <b style='color:{status_color}; font-size:20px;'>{selected_merchant['status']}</b> (Score: **{selected_merchant['health']}/100**)", unsafe_allow_html=True)

# Metrics Cards Grid
col1, col2, col3, col4 = st.columns(4)

is_danger = selected_merchant['status'] != "Healthy"

with col1:
    border_class = "danger" if float(selected_merchant['acceptance'].replace('%', '')) < 90 else ""
    st.markdown(f"""
    <div class="metric-card {border_class}">
        <div class="metric-label">Order Acceptance</div>
        <div class="metric-value">{selected_merchant['acceptance']}</div>
        <div style="font-size: 11px; color: #7f8c8d;">Target: > 90%</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    border_class = "danger" if float(selected_merchant['prep_delay'].replace('m', '')) > 8 else ""
    st.markdown(f"""
    <div class="metric-card {border_class}">
        <div class="metric-label">Avg Kitchen Prep</div>
        <div class="metric-value">{selected_merchant['prep_delay']}</div>
        <div style="font-size: 11px; color: #7f8c8d;">Target: < 8 mins</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    rating_val = float(selected_merchant['rating_trend'])
    border_class = "danger" if rating_val < 0 else ""
    st.markdown(f"""
    <div class="metric-card {border_class}">
        <div class="metric-label">Customer Rating Trend</div>
        <div class="metric-value">{selected_merchant['rating_trend']} ⭐</div>
        <div style="font-size: 11px; color: #7f8c8d;">Last 30 Days</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    drop_val = float(selected_merchant['drop'].replace('%', ''))
    border_class = "danger" if drop_val > 10 else ""
    st.markdown(f"""
    <div class="metric-card {border_class}">
        <div class="metric-label">Order Vol. Decline</div>
        <div class="metric-value">{selected_merchant['drop']}</div>
        <div style="font-size: 11px; color: #7f8c8d;">Positive indicates drop</div>
    </div>
    """, unsafe_allow_html=True)

# Bottom Workspace: AI Hub & Bottleneck Analysis
st.markdown("### 🤖 AI Whisperer Hub")
col_bottleneck, col_ai = st.columns([1, 1])

with col_bottleneck:
    st.info(f"**Identified Operational Bottleneck:**\n\n{selected_merchant['bottleneck']}")
    st.write("---")
    st.write("**Account Manager Checklist:**")
    st.checkbox("Flagged on Careem Ops Portal", value=is_danger)
    st.checkbox("Assigned to Partner Relations Specialist", value=is_danger)

with col_ai:
    st.success("✨ Generate Supportive Partner Nudge")
    if st.button("Craft Nudge & Copy to Clipboard", use_container_width=True):
        nudge_content = generate_ai_nudge(selected_merchant)
        st.text_area("Generated Outreach Copy:", value=nudge_content, height=250)
        st.toast("Ready for outbound dispatch!", icon="✉️")
    else:
        st.caption("Click the button above to run the AI Whisperer template for this merchant.")
