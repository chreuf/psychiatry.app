# =================================================================
# نظام الأنماط والتصميم (CSS/Styling System)
# =================================================================

import streamlit as st
from config import (
    THEME_COLORS,
    UI_CONFIG,
    FONTS,
    SHADOWS,
    TRANSITIONS,
    EXTERNAL_RESOURCES,
)


def inject_rtl_styles():
    """
    حقن أنماط RTL آمنة للعربية
    - تجنب التعارضات
    - أولويات واضحة
    - فصل LTR عن RTL
    """
    st.markdown(
        """
    <meta name="google" content="notranslate">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">
    
    <style>
    /* ========================= RTL Configuration ========================= */
    /* للغة العربية: فرض RTL من اليمين لليسار */
    /* للغة العربية: فرض RTL من اليمين لليسار مع تكبير الخط الأساسي */
    .main, .stApp, .block-container {
        direction: RTL !important;
        text-align: right !important;
    }
    
    /* فرض اتجاه النص على كل العناصر الفرعية */
    p, span, div, h1, h2, h3, h4, h5, h6, label, button, input, textarea, a, .stMarkdown, .stText {
        direction: RTL !important;
        text-align: right !important;
    }
    
    div[data-baseweb="select"], 
    div[data-baseweb="input"],
    [data-testid="stSelectbox"],
    [data-testid="stMultiSelect"] {
        direction: RTL !important;
        text-align: right !important;
    }
    
    /* إخفاء العناصر الزائدة التي قد تسبب تداخل */
    span[data-testid="stHeaderActionElements"],
    .st-emotion-cache-1vt4y6f {
        display: none !important;
    }
    
    /* ========================= Theme Colors ========================= */
    :root {
        --warm-cream: #FBF7F0;
        --warm-sand: #F4EBDC;
        --warm-beige: #EADDC7;
        --warm-ivory: #FDFAF4;
        --sage-deep: #5C7A6B;
        --sage-medium: #88A693;
        --sage-light: #C5D4C8;
        --sage-mist: #E8F0EA;
        --terracotta: #C97B5C;
        --terracotta-light: #E8B89E;
        --terracotta-mist: #F8E8DD;
        --warm-brown-dark: #3E2F23;
        --warm-brown: #5C4A3A;
        --warm-brown-soft: #8B7558;
        --warm-taupe: #A8927A;
        --success-warm: #6B8E5A;
        --warning-warm: #D4A574;
        --danger-warm: #B85450;
        --info-warm: #7C9CAD;
        --shadow-soft: 0 2px 8px rgba(92, 74, 58, 0.08);
        --shadow-medium: 0 4px 16px rgba(92, 74, 58, 0.12);
        --shadow-large: 0 8px 24px rgba(92, 74, 58, 0.15);
        --shadow-glow-sage: 0 6px 20px rgba(136, 166, 147, 0.25);
        --shadow-glow-terracotta: 0 6px 20px rgba(201, 123, 92, 0.25);
        --transition-smooth: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    /* ========================= Base Application Styles ========================= */
    .stApp {
        background:
            radial-gradient(circle at 20% 10%, rgba(232, 240, 234, 0.6) 0%, transparent 40%),
            radial-gradient(circle at 80% 90%, rgba(248, 232, 221, 0.5) 0%, transparent 40%),
            linear-gradient(135deg, var(--warm-cream) 0%, var(--warm-ivory) 50%, var(--warm-sand) 100%) !important;
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
        font-size: 18px !important;
        color: var(--warm-brown);
        -webkit-font-smoothing: antialiased !important;
        -moz-osx-font-smoothing: grayscale !important;
        text-rendering: optimizeLegibility !important;
    }
    
    html, body {
        -webkit-font-smoothing: antialiased !important;
        -moz-osx-font-smoothing: grayscale !important;
    }
    
    .main { background: transparent; }
    .main .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1400px; }
    
    /* ========================= Headers & Typography ========================= */
    h1 {
        color: var(--warm-brown-dark) !important;
        font-family: 'Cairo', sans-serif !important;
        font-weight: 800 !important;
        font-size: 2.5rem !important;
        margin-top: 28px !important;
        margin-bottom: 16px !important;
        border-bottom: 2px solid var(--warm-beige) !important;
        padding-bottom: 12px !important;
        line-height: 1.4 !important;
    }
    
    h2 {
        color: var(--terracotta) !important;
        font-family: 'Cairo', sans-serif !important;
        font-weight: 700 !important;
        font-size: 2rem !important;
        margin-top: 28px !important;
        margin-bottom: 16px !important;
        border-bottom: 2px solid var(--warm-beige) !important;
        padding-bottom: 12px !important;
        line-height: 1.5 !important;
    }
    
    h3 {
        color: var(--sage-deep) !important;
        font-family: 'Cairo', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.6rem !important;
        margin-top: 20px !important;
        margin-bottom: 12px !important;
        line-height: 1.5 !important;
    }
    
    h4, h5, h6 {
        color: var(--warm-brown) !important;
        font-family: 'Cairo', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
        line-height: 1.6 !important;
    }
    
    p, .stMarkdown, .stText, li {
        color: var(--warm-brown-dark) !important;
        line-height: 2 !important;
        font-size: 1.15rem !important; /* تكبير الخط الأساسي بشكل ملحوظ ليكون مريحاً للمريض */
        font-weight: 500 !important;
        font-family: 'Cairo', sans-serif !important;
    }
    
    /* تكبير عناوين حقول الإدخال */
    label, .stCheckbox label span, .stRadio label span {
        font-size: 1.15rem !important;
        font-weight: 700 !important;
        color: var(--warm-brown-dark) !important;
        line-height: 1.6 !important;
        font-family: 'Cairo', sans-serif !important;
    }
    
    /* تكبير النصوص التوضيحية */
    .stCaption {
        font-size: 1rem !important;
        line-height: 1.6 !important;
        color: var(--warm-brown-soft) !important;
        font-family: 'Cairo', sans-serif !important;
    }
    
    /* ========================= Header & Sidebar ========================= */
    [data-testid="stHeader"] {
        background: rgba(253, 250, 244, 0.85) !important;
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        border-bottom: 1px solid rgba(168, 146, 122, 0.2);
        box-shadow: var(--shadow-soft);
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #4A6357 0%, #5C7A6B 30%, #6B8C7B 70%, #7A9B8A 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 4px 0 20px rgba(92, 74, 58, 0.1);
    }
    
    [data-testid="stSidebar"] > div:first-child { padding-top: 1rem; }
    [data-testid="stSidebar"] * { color: #FBF7F0 !important; }
    
    /* ========================= Cards & Metrics ========================= */
    .card {
        background: linear-gradient(135deg, var(--warm-ivory) 0%, var(--warm-cream) 100%);
        padding: 28px;
        border-radius: 20px;
        border: 1px solid rgba(168, 146, 122, 0.15);
        border-right: 5px solid var(--sage-medium);
        box-shadow: var(--shadow-medium);
        margin-bottom: 20px;
        transition: var(--transition-smooth);
        position: relative;
        overflow: hidden;
    }
    
    .card:hover {
        box-shadow: var(--shadow-large);
        transform: translateY(-3px);
        border-right-color: var(--terracotta);
    }
    
    .metric-card {
        background: linear-gradient(135deg, var(--sage-mist) 0%, var(--warm-cream) 100%);
        padding: 22px;
        border-radius: 16px;
        border-right: 4px solid var(--sage-deep);
        margin-bottom: 14px;
        box-shadow: var(--shadow-soft);
        transition: var(--transition-smooth);
    }
    
    .metric-card:hover {
        box-shadow: var(--shadow-glow-sage);
        transform: translateY(-2px);
    }
    
    /* ========================= Buttons ========================= */
    .stButton > button {
        background: linear-gradient(135deg, var(--sage-deep) 0%, var(--sage-medium) 100%) !important;
        color: var(--warm-cream) !important;
        border: none !important;
        border-radius: 14px !important;
        min-height: 3em !important;
        padding: 0.6em 1.5em !important;
        font-weight: 600 !important;
        font-size: 1.15rem !important;
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
        width: 100%;
        box-shadow: var(--shadow-glow-sage) !important;
        transition: var(--transition-smooth);
        letter-spacing: 0.3px;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(92, 122, 107, 0.35) !important;
        filter: brightness(1.05);
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
    }
    
    /* ========================= Input Fields ========================= */
    .stTextInput > div > div > input,
    .stTextArea textarea,
    .stNumberInput input,
    .stDateInput input {
        background-color: #FFFFFF !important;
        border: 1.5px solid rgba(92, 122, 107, 0.35) !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 6px rgba(92, 122, 107, 0.08) !important;
        font-size: 1.1rem !important;
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
        padding: 10px 14px !important;
        color: #000000 !important;
        transition: all 0.3s ease !important;
    }

    /* Selectbox wrapper styling (without forcing inner layout padding) */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1.5px solid rgba(92, 122, 107, 0.35) !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 6px rgba(92, 122, 107, 0.08) !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input::placeholder, 
    .stTextArea textarea::placeholder {
        color: #888888 !important;
        opacity: 1 !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea textarea:focus,
    .stNumberInput input:focus,
    .stDateInput input:focus {
        border-color: #3659A8 !important;
        box-shadow: 0 0 0 3px rgba(54, 89, 168, 0.15) !important;
        outline: none !important;
        background-color: #FFFFFF !important;
    }
    
    /* إصلاح القوائم المنسدلة (Dropdowns & Selectboxes) لضمان وضوح النص داخلها */
    [data-testid="stSelectbox"] [role="combobox"],
    [data-testid="stMultiSelect"] [role="combobox"],
    [data-testid="stSelectbox"] [data-baseweb="select"] span[data-baseweb="tag"],
    [data-testid="stSelectbox"] [role="combobox"] [data-testid="stMarkdownContainer"],
    [data-testid="stSelectbox"] [role="combobox"] [data-testid="stMarkdownContainer"] *,
    [data-testid="stMultiSelect"] [role="combobox"] [data-testid="stMarkdownContainer"],
    [data-testid="stMultiSelect"] [role="combobox"] [data-testid="stMarkdownContainer"] * {
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        font-size: 1.1rem !important;
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
    }
    
    /* أيقونة السهم داخل القائمة */
    div[data-baseweb="select"] svg,
    [data-testid="stSelectbox"] [role="combobox"] svg,
    [data-testid="stMultiSelect"] [role="combobox"] svg {
        fill: #111827 !important;
        color: #111827 !important;
    }

    /* ألوان القوائم المنسدلة عند الفتح */
    div[data-baseweb="popover"] {
        color: #111827 !important;
    }
    
    div[data-baseweb="menu"],
    div[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 2px solid #2563eb !important;
        border-radius: 10px !important;
        box-shadow: 0 8px 24px rgba(37, 99, 235, 0.15) !important;
    }
    
    div[data-baseweb="menu"] div[role="option"],
    div[role="listbox"] div[role="option"] {
        color: #111827 !important;
        background: transparent !important;
        padding: 10px 12px !important;
        font-size: 1.1rem !important;
        font-family: 'Cairo', sans-serif !important;
    }
    
    div[data-baseweb="menu"] div[role="option"]:hover,
    div[role="listbox"] div[role="option"]:hover {
        background-color: rgba(37, 99, 235, 0.1) !important;
        color: #1d4ed8 !important;
    }
    
    div[data-baseweb="menu"] div[aria-selected="true"],
    div[role="listbox"] div[aria-selected="true"] {
        background-color: rgba(37, 99, 235, 0.2) !important;
        color: #1d4ed8 !important;
        font-weight: 700 !important;
    }
    
    /* ========================= Status Badges ========================= */
    .status-active {
        color: #FFFFFF !important;
        font-weight: 600;
        background: linear-gradient(135deg, var(--success-warm) 0%, #7DA068 100%);
        padding: 8px 18px;
        border-radius: 999px;
        display: inline-block;
        box-shadow: 0 3px 10px rgba(107, 142, 90, 0.3);
        font-size: 0.9rem;
    }
    
    .status-inactive {
        color: #FFFFFF !important;
        font-weight: 600;
        background: linear-gradient(135deg, var(--danger-warm) 0%, #C46863 100%);
        padding: 8px 18px;
        border-radius: 999px;
        display: inline-block;
        box-shadow: 0 3px 10px rgba(184, 84, 80, 0.3);
        font-size: 0.9rem;
    }
    
    /* ========================= Game Stages ========================= */
    .stage-node {
        width: 95px; height: 95px;
        border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 2.4rem;
        margin: 10px auto 14px auto;
        font-weight: bold;
        transition: var(--transition-smooth);
        position: relative;
    }
    
    .stage-unlocked {
        background: linear-gradient(135deg, var(--sage-medium) 0%, var(--success-warm) 100%);
        color: #FFFFFF;
        box-shadow: 0 8px 24px rgba(107, 142, 90, 0.35), inset 0 -4px 8px rgba(0, 0, 0, 0.1);
        cursor: pointer;
    }
    
    .stage-unlocked:hover {
        transform: scale(1.1) rotate(-3deg);
        box-shadow: 0 12px 32px rgba(107, 142, 90, 0.45);
    }
    
    .stage-locked {
        background: linear-gradient(135deg, var(--warm-beige) 0%, var(--warm-sand) 100%);
        color: var(--warm-taupe);
        box-shadow: inset 0 0 0 2px rgba(168, 146, 122, 0.3);
        cursor: not-allowed;
        opacity: 0.7;
    }
    
    /* ========================= Severity Badges ========================= */
    .metric-sev-badge {
        display: inline-block;
        padding: 7px 14px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.85rem;
        margin-top: 6px;
        box-shadow: var(--shadow-soft);
        color: #FFFFFF;
    }
    
    .metric-sev-low { background: linear-gradient(135deg, var(--success-warm) 0%, #7DA068 100%); }
    .metric-sev-medium { background: linear-gradient(135deg, var(--warning-warm) 0%, #E0B585 100%); }
    .metric-sev-high { background: linear-gradient(135deg, var(--danger-warm) 0%, #C46863 100%); }
    
    /* ========================= Tabs & Expanders ========================= */
    .stTabs [data-baseweb="tab-list"] { 
        gap: 6px; 
        background: transparent; 
        border-bottom: 2px solid var(--warm-beige); 
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px 12px 0 0 !important;
        border: 1px solid var(--warm-beige) !important;
        border-bottom: none !important;
        background: linear-gradient(180deg, var(--warm-sand) 0%, var(--warm-cream) 100%) !important;
        color: var(--warm-brown) !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        padding: 12px 22px !important;
        transition: var(--transition-smooth);
    }
    
    /* ========================= Progress & Sliders ========================= */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--sage-medium), var(--sage-deep)) !important;
        border-radius: 999px;
    }
    
    .stProgress > div > div {
        background: var(--warm-beige) !important;
        border-radius: 999px;
    }
    
    .stSlider [data-baseweb="slider"] { padding-top: 1.5rem; }
    .stSlider [role="slider"] {
        background: var(--sage-deep) !important;
        border: 3px solid var(--warm-cream) !important;
        box-shadow: 0 2px 8px rgba(92, 122, 107, 0.4) !important;
    }
    
    /* ========================= Scrollbar ========================= */
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: var(--warm-cream); border-radius: 10px; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, var(--sage-medium), var(--sage-deep));
        border-radius: 10px;
        border: 2px solid var(--warm-cream);
    }
    ::-webkit-scrollbar-thumb:hover { background: var(--sage-deep); }
    
    /* ========================= Animations ========================= */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(15px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .card, .metric-card, [data-testid="stMetric"], .stAlert {
        animation: fadeInUp 0.5s ease-out;
    }
    
    /* ========================= Responsive ========================= */
    @media (max-width: 768px) {
        h1 { font-size: 2rem !important; }
        h2 { font-size: 1.6rem !important; }
        h3 { font-size: 1.2rem !important; }
        .card { padding: 18px; }
        .main .block-container { padding: 1rem; }
        .stage-node { width: 75px; height: 75px; font-size: 1.8rem; }
    }
    </style>
    """,
        unsafe_allow_html=True,
    )


def inject_blue_ui_theme():
    """
    حقن ثيم الواجهة الأزرق الحديث (Modern Blue Theme)
    """
    st.markdown(
        f"""
    <style>
    /* ========================= Blue Modern Theme ========================= */
    :root {{
        --ui-primary: #2563eb;
        --ui-primary-dark: #1d4ed8;
        --ui-primary-light: #3b82f6;
        --ui-bg-soft: #f7f8fc;
        --ui-card: #ffffff;
        --ui-border: #d9e2f2;
        --ui-text-main: #111827; /* Darker for better contrast */
        --ui-text-muted: #374151;
    }}
    
    /* Cards */
    .card {{
        background: linear-gradient(135deg, #ffffff 0%, #f8fbff 50%, #f0f7ff 100%);
        padding: 24px;
        border-radius: 16px;
        border: 2px solid #e0eeff;
        border-left: 6px solid var(--ui-primary);
        box-shadow: 0 8px 24px rgba(37, 99, 235, 0.12);
        margin-bottom: 18px;
    }}
    
    .card:hover {{
        box-shadow: 0 12px 32px rgba(37, 99, 235, 0.18);
        transform: translateY(-2px);
    }}
    
    /* Alerts & Messages */
    .stSuccess {{
        background-color: #dcfce7 !important;
        border: 2px solid #22c55e !important;
        border-left: 5px solid #16a34a !important;
        border-radius: 10px !important;
    }}
    
    .stError {{
        background-color: #fee2e2 !important;
        border: 2px solid #ef4444 !important;
        border-left: 5px solid #dc2626 !important;
        border-radius: 10px !important;
    }}
    
    .stWarning {{
        background-color: #fef3c7 !important;
        border: 2px solid #f59e0b !important;
        border-left: 5px solid #d97706 !important;
        border-radius: 10px !important;
    }}
    
    .stInfo {{
        background-color: #dbeafe !important;
        border: 2px solid #3b82f6 !important;
        border-left: 5px solid #2563eb !important;
        border-radius: 10px !important;
    }}
    
    /* Center sidebar radio labels (menu titles) */
    [data-testid="stSidebar"] .stRadio > label {{
        text-align: center !important;
        display: block !important;
        font-size: 1.2rem !important;
        font-weight: bold !important;
        color: var(--ui-primary) !important;
        margin-bottom: 15px !important;
    }}
    </style>
    """,
        unsafe_allow_html=True,
    )


def apply_all_styles():
    """تطبيق كل الأنماط مرة واحدة"""
    inject_rtl_styles()
    inject_blue_ui_theme()
