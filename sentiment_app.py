import streamlit as st
from transformers import pipeline
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Türkçe Duygu Analizi",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap');
    * { font-family: 'Space Grotesk', sans-serif; }
    .stApp { background: #0a0a0f; }
    .title-text {
        font-size: 2.5rem; font-weight: 700;
        background: linear-gradient(135deg, #6366f1, #8b5cf6, #a78bfa);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }
    .subtitle-text { color: #6b7280; font-size: 1rem; margin-top: 0.3rem; }
    .stat-card {
        background: #111827; border: 1px solid #1f2937;
        border-radius: 16px; padding: 1.5rem; text-align: center;
    }
    .stat-number { font-size: 2.5rem; font-weight: 700; }
    .stat-label { color: #6b7280; font-size: 0.85rem; margin-top: 0.3rem; }
    .result-card {
        border-radius: 16px; padding: 2rem; text-align: center;
        border: 1px solid; animation: fadeIn 0.5s ease;
    }
    .result-positive { background: rgba(16,185,129,0.1); border-color: rgba(16,185,129,0.3); }
    .result-negative { background: rgba(239,68,68,0.1); border-color: rgba(239,68,68,0.3); }
    .result-notr { background: rgba(245,158,11,0.1); border-color: rgba(245,158,11,0.3); }
    .positive-text { color: #10b981; }
    .negative-text { color: #ef4444; }
    .notr-text { color: #f59e0b; }
    .result-emoji { font-size: 3.5rem; }
    .result-label { font-size: 1.8rem; font-weight: 700; margin: 0.5rem 0; }
    .confidence-text { color: #9ca3af; font-size: 0.9rem; }
    .history-item {
        background: #111827; border: 1px solid #1f2937;
        border-radius: 12px; padding: 0.8rem 1rem;
        margin: 0.4rem 0; display: flex;
        justify-content: space-between; align-items: center;
    }
    .stTextArea textarea {
        background: #111827 !important; border: 1px solid #374151 !important;
        border-radius: 12px !important; color: #f9fafb !important;
        font-size: 1rem !important;
    }
    .stButton button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important; border: none !important;
        border-radius: 12px !important; font-weight: 600 !important;
        width: 100% !important;
    }
    div[data-testid="stDecoration"] { display: none; }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def model_yukle():
    return pipeline(
        "text-classification",
        model="./turkish-sentiment-model-v2",
        tokenizer="./turkish-sentiment-model-v2"
    )

if "gecmis" not in st.session_state:
    st.session_state.gecmis = []

sentiment = model_yukle()

# Başlık
st.markdown('<div class="title-text">🧠 Duygu Analizi Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-text">Türkçe metinlerin duygusunu yapay zeka ile analiz et</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Ana layout
col_sol, col_sag = st.columns([1, 1], gap="large")

with col_sol:
    st.markdown("### ✍️ Metin Analizi")
    metin = st.text_area(
        "Metin",
        height=150,
        placeholder="Türkçe bir metin gir...",
        label_visibility="collapsed"
    )

    if st.button("✨ Analiz Et"):
        if metin.strip():
            with st.spinner("Analiz ediliyor..."):
                sonuc = sentiment(metin)[0]
                etiket = sonuc["label"]
                guven = sonuc["score"] * 100

            emoji_map = {"Positive": "😊", "Negative": "😠", "Notr": "😐"}
            label_map = {"Positive": "Pozitif", "Negative": "Negatif", "Notr": "Nötr"}
            class_map = {"Positive": "positive", "Negative": "negative", "Notr": "notr"}
            renk_map = {"Positive": "#10b981", "Negative": "#ef4444", "Notr": "#f59e0b"}

            st.markdown(f"""
            <div class="result-card result-{class_map[etiket]}">
                <div class="result-emoji">{emoji_map[etiket]}</div>
                <div class="result-label {class_map[etiket]}-text">{label_map[etiket]}</div>
                <div class="confidence-text">%{guven:.1f} güven skoru</div>
            </div>
            """, unsafe_allow_html=True)

            # Güven çubuğu
            fig = go.Figure(go.Bar(
                x=[guven], y=[""],
                orientation="h",
                marker=dict(color=renk_map[etiket], line=dict(width=0)),
                width=0.4
            ))
            fig.update_layout(
                xaxis=dict(range=[0, 100], ticksuffix="%", showgrid=False,
                           tickfont=dict(color="#6b7280")),
                yaxis=dict(showticklabels=False),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                height=70, margin=dict(l=0, r=0, t=0, b=20),
                font=dict(color="#9ca3af")
            )
            st.plotly_chart(fig, use_container_width=True)

            st.session_state.gecmis.append({
                "metin": metin[:40] + "..." if len(metin) > 40 else metin,
                "etiket": etiket,
                "guven": guven,
                "emoji": emoji_map[etiket],
                "renk": renk_map[etiket],
                "zaman": datetime.now().strftime("%H:%M")
            })
        else:
            st.warning("Lütfen bir metin gir.")

    # Geçmiş
  # YENİ
if st.session_state.gecmis:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-label">Son Analizler</div>', unsafe_allow_html=True)

    gecmis_html = ""
    for g in reversed(st.session_state.gecmis[-5:]):
        gecmis_html += f"""
        <div class="history-row">
            <span class="history-text">{g["emoji"]} {g["metin"]}</span>
          <span class="badge badge-{g.get('class', 'notr')}">{g.get("label", g["etiket"])} %{g["guven"]:.0f}</span>
        </div>
        """

    gecmis_html += """
    <div style="margin-top:1rem">
        <button onclick="window.location.reload()"
            style="background:#6366f1; color:white; border:none; border-radius:8px;
                   padding:0.5rem 1.2rem; font-size:0.8rem; font-weight:500;
                   cursor:pointer; letter-spacing:0.3px;">
            Geçmişi Temizle
        </button>
    </div>
    """
    st.markdown(gecmis_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("_temizle_", key="temizle", help="Geçmişi temizle"):
        st.session_state.gecmis = []
        st.rerun()

with col_sag:
    st.markdown("### 📊 İstatistik Dashboard")

    if not st.session_state.gecmis:
        st.markdown("""
        <div style="background:#111827; border:1px solid #1f2937; border-radius:16px;
                    padding:3rem; text-align:center; color:#6b7280;">
            <div style="font-size:3rem">📊</div>
            <div style="margin-top:1rem">Analiz yaptıkça burada istatistikler görünecek</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        pos = sum(1 for g in st.session_state.gecmis if g["etiket"] == "Positive")
        neg = sum(1 for g in st.session_state.gecmis if g["etiket"] == "Negative")
        notr = sum(1 for g in st.session_state.gecmis if g["etiket"] == "Notr")
        toplam = len(st.session_state.gecmis)
        ort_guven = sum(g["guven"] for g in st.session_state.gecmis) / toplam

        # Stat kartlar
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f'<div class="stat-card"><div class="stat-number" style="color:#a78bfa">{toplam}</div><div class="stat-label">Toplam</div></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="stat-card"><div class="stat-number" style="color:#10b981">{pos}</div><div class="stat-label">Pozitif</div></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="stat-card"><div class="stat-number" style="color:#ef4444">{neg}</div><div class="stat-label">Negatif</div></div>', unsafe_allow_html=True)
        with c4:
            st.markdown(f'<div class="stat-card"><div class="stat-number" style="color:#f59e0b">{notr}</div><div class="stat-label">Nötr</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Pasta grafik
        fig_pie = go.Figure(go.Pie(
            labels=["Pozitif", "Negatif", "Nötr"],
            values=[pos, neg, notr],
            hole=0.6,
            marker=dict(colors=["#10b981", "#ef4444", "#f59e0b"],
                       line=dict(color="#0a0a0f", width=2)),
            textfont=dict(color="white", size=13)
        ))
        fig_pie.add_annotation(
            text=f"<b>{toplam}</b><br>Analiz",
            x=0.5, y=0.5, font=dict(size=16, color="white"),
            showarrow=False
        )
        fig_pie.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            showlegend=True,
            legend=dict(font=dict(color="#9ca3af")),
            height=280,
            margin=dict(l=0, r=0, t=10, b=0)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

        # Güven skoru trendi
        if len(st.session_state.gecmis) > 1:
            df = pd.DataFrame(st.session_state.gecmis)
            renk_list = [g["renk"] for g in st.session_state.gecmis]

            fig_line = go.Figure()
            fig_line.add_trace(go.Scatter(
                y=df["guven"],
                mode="lines+markers",
                line=dict(color="#6366f1", width=2),
                marker=dict(color=renk_list, size=10, line=dict(color="#0a0a0f", width=2)),
                hovertemplate="<b>%{text}</b><br>Güven: %{y:.1f}%<extra></extra>",
                text=[g["etiket"] for g in st.session_state.gecmis]
            ))
            fig_line.update_layout(
                title=dict(text="Güven Skoru Trendi", font=dict(color="#9ca3af", size=13)),
                xaxis=dict(showgrid=False, tickfont=dict(color="#6b7280"), title="Analiz #"),
                yaxis=dict(range=[0, 100], ticksuffix="%",
                          gridcolor="#1f2937", tickfont=dict(color="#6b7280")),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                height=220,
                margin=dict(l=0, r=0, t=30, b=0),
                font=dict(color="#9ca3af")
            )
            st.plotly_chart(fig_line, use_container_width=True)

        # Ortalama güven
        st.markdown(f"""
        <div class="stat-card" style="margin-top:0.5rem">
            <div class="stat-number" style="color:#6366f1">%{ort_guven:.1f}</div>
            <div class="stat-label">Ortalama Güven Skoru</div>
        </div>
        """, unsafe_allow_html=True)