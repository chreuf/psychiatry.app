# =================================================================
# إعدادات التطبيق والألوان والتكوينات
# =================================================================

# ألوان الموضوع (Theme Colors)
THEME_COLORS = {
    "warm_cream": "#FBF7F0",
    "warm_sand": "#F4EBDC",
    "warm_beige": "#EADDC7",
    "warm_ivory": "#FDFAF4",
    "sage_deep": "#5C7A6B",
    "sage_medium": "#88A693",
    "sage_light": "#C5D4C8",
    "sage_mist": "#E8F0EA",
    "terracotta": "#C97B5C",
    "terracotta_light": "#E8B89E",
    "terracotta_mist": "#F8E8DD",
    "warm_brown_dark": "#3E2F23",
    "warm_brown": "#5C4A3A",
    "warm_brown_soft": "#8B7558",
    "warm_taupe": "#A8927A",
    "success_warm": "#6B8E5A",
    "warning_warm": "#D4A574",
    "danger_warm": "#B85450",
    "info_warm": "#7C9CAD",
}

# إعدادات UI
UI_CONFIG = {
    "primary_blue": "#2563eb",
    "primary_blue_dark": "#1d4ed8",
    "primary_blue_light": "#3b82f6",
    "bg_soft": "#f7f8fc",
    "card_bg": "#ffffff",
    "border_color": "#d9e2f2",
    "text_main": "#1f2a44",
    "text_muted": "#4a5c83",
}

# الخطوط المستخدمة
FONTS = {
    "ar_primary": "'Tajawal'",
    "ar_serif": "'Amiri'",
    "en_primary": "'Inter'",
    "fallback": "sans-serif",
}

# الظلال
SHADOWS = {
    "soft": "0 2px 8px rgba(92, 74, 58, 0.08)",
    "medium": "0 4px 16px rgba(92, 74, 58, 0.12)",
    "large": "0 8px 24px rgba(92, 74, 58, 0.15)",
    "glow_sage": "0 6px 20px rgba(136, 166, 147, 0.25)",
    "glow_terracotta": "0 6px 20px rgba(201, 123, 92, 0.25)",
}

# الانتقالات
TRANSITIONS = {
    "smooth": "all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",
    "fast": "all 0.2s ease",
}

# إعدادات RTL للعربية
RTL_CONFIG = {
    "direction": "RTL",
    "text_align": "right",
    "enabled_for": ["العربية"],
}

# المكتبات والموارد الخارجية
EXTERNAL_RESOURCES = {
    "google_fonts": "https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&family=Amiri:wght@400;700&family=Inter:wght@400;500;600;700&display=swap",
    "preconnect_fonts": "https://fonts.googleapis.com",
    "preconnect_gstatic": "https://fonts.gstatic.com",
}

# صفحات التطبيق
APP_PAGES = {
    "admin": "Admin Dashboard",
    "specialist": "Specialist Workspace",
    "patient": "Patient Portal",
}

# أدوار المستخدمين
USER_ROLES = {
    "admin": "مدير",
    "specialist": "أخصائي",
    "patient": "مريض",
}
