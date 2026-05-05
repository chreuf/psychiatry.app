import json
import urllib.request
import urllib.parse
import re
import streamlit as st

TRANSLATIONS = {
    "العربية": {
        "role": "الصلاحية",
        "system_mgmt": "إدارة النظام:",
        "clinical_work": "العمل العيادي:",
        "recovery_portal": "بوابة التعافي:",
        "logout": "🔴 تسجيل الخروج",
        "menu_admin_specialists": "🏢 إدارة الأخصائيين",
        "menu_admin_stats": "📊 إحصائيات عامة",
        "menu_admin_audit": "🧾 سجل التدقيق",
        "menu_account_settings": "⚙️ إعدادات الحساب",
        "menu_specialist_patients": "👥 إدارة وتفعيل المرضى",
        "menu_specialist_appointments": "📅 جدول المواعيد",
        "menu_specialist_metrics": "📑 المقاييس الـ 12",
        "menu_specialist_inbox": "📩 الواجبات المستلمة",
        "menu_patient_daily_tasks": "🏠 مهامي اليومية",
        "menu_patient_mood_log": "📔 سجل المزاج اليومي",
        "menu_patient_my_appointments": "📅 مواعيدي",
        "menu_patient_homework": "✍️ حل الواجب وإرساله",
        "menu_patient_metrics": "📈 حل المقاييس الـ 12 وإرسالها",
        "new_count": "جديد",
        "account_settings": "⚙️ إعدادات الحساب",
        "language": "🌐 اللغة",
        "choose_language": "اختر لغة الواجهة",
        "save_language": "💾 حفظ اللغة",
        "language_saved": "تم حفظ اللغة بنجاح."
    },
    "Français": {
        "role": "Role",
        "system_mgmt": "Gestion du systeme:",
        "clinical_work": "Espace clinique:",
        "recovery_portal": "Portail de recuperation:",
        "logout": "🔴 Deconnexion",
        "menu_admin_specialists": "🏢 Gestion des specialistes",
        "menu_admin_stats": "📊 Statistiques generales",
        "menu_admin_audit": "🧾 Journal d'audit",
        "menu_account_settings": "⚙️ Parametres du compte",
        "menu_specialist_patients": "👥 Gestion et activation des patients",
        "menu_specialist_appointments": "📅 Agenda des rendez-vous",
        "menu_specialist_metrics": "📑 Les 12 echelles",
        "menu_specialist_inbox": "📩 Devoirs recus",
        "menu_patient_daily_tasks": "🏠 Mes taches quotidiennes",
        "menu_patient_mood_log": "📔 Journal d'humeur quotidien",
        "menu_patient_my_appointments": "📅 Mes rendez-vous",
        "menu_patient_homework": "✍️ Repondre et envoyer le devoir",
        "menu_patient_metrics": "📈 Repondre aux 12 echelles",
        "new_count": "nouveau",
        "account_settings": "⚙️ Parametres du compte",
        "language": "🌐 Langue",
        "choose_language": "Choisissez la langue de l'interface",
        "save_language": "💾 Enregistrer la langue",
        "language_saved": "Langue enregistree avec succes."
    },
    "English": {
        "role": "Role",
        "system_mgmt": "System Management:",
        "clinical_work": "Clinical Workspace:",
        "recovery_portal": "Recovery Portal:",
        "logout": "🔴 Logout",
        "menu_admin_specialists": "🏢 Specialists Management",
        "menu_admin_stats": "📊 General Statistics",
        "menu_admin_audit": "🧾 Audit Log",
        "menu_account_settings": "⚙️ Account Settings",
        "menu_specialist_patients": "👥 Patients Management & Activation",
        "menu_specialist_appointments": "📅 Appointments Schedule",
        "menu_specialist_metrics": "📑 12 Clinical Scales",
        "menu_specialist_inbox": "📩 Received Tasks",
        "menu_patient_daily_tasks": "🏠 My Daily Tasks",
        "menu_patient_my_appointments": "📅 My Appointments",
        "menu_patient_homework": "✍️ Solve and Send Homework",
        "menu_patient_metrics": "📈 Solve and Send 12 Scales",
        "new_count": "new",
        "account_settings": "⚙️ Account Settings",
        "language": "🌐 Language",
        "choose_language": "Choose interface language",
        "save_language": "💾 Save language",
        "language_saved": "Language saved successfully."
    }
}

def tr(key, lang="العربية"):
    return TRANSLATIONS.get(lang, TRANSLATIONS["العربية"]).get(key, TRANSLATIONS["العربية"].get(key, key))

PHRASE_TRANSLATIONS = {
    "Français": {
        "اللغة": "Langue",
        "الإعدادات": "Parametres",
        "إعدادات الحساب": "Parametres du compte",
        "اختر لغة الواجهة": "Choisissez la langue de l'interface",
        "تم حفظ اللغة بنجاح.": "Langue enregistree avec succes.",
        "تسجيل الدخول": "Connexion",
        "كود المستخدم": "Code utilisateur",
        "كلمة المرور": "Mot de passe",
        "كلمة مرور جديدة": "Nouveau mot de passe",
        "تأكيد كلمة المرور الجديدة": "Confirmer le nouveau mot de passe",
        "تسجيل الخروج": "Deconnexion",
        "الحساب": "Compte",
        "غير مفعل": "Desactive",
        "مفعل": "Active",
        "المريض": "Patient",
        "الأخصائي": "Specialiste",
        "المدير": "Administrateur",
        "المواعيد": "Rendez-vous",
        "لا توجد مواعيد حالياً.": "Aucun rendez-vous pour le moment.",
        "تم الحجز بنجاح.": "Reservation confirmee.",
        "تم الإرسال بنجاح.": "Envoi reussi.",
        "تم حفظ التقدم.": "Progression enregistree.",
        "تم حفظ التحديثات": "Mise a jour enregistree",
        "تم التحديث": "Mise a jour effectuee",
        "تم حفظ الأسئلة بنجاح.": "Questions enregistrees avec succes.",
        "يرجى إكمال البيانات.": "Veuillez completer les informations.",
        "يرجى كتابة الإجابة.": "Veuillez ecrire votre reponse.",
        "لا توجد إجابات بعد.": "Aucune reponse pour le moment.",
        "إجابات المرضى المستلمة": "Reponses des patients recues",
        "الواجبات المستلمة": "Devoirs recus",
        "حل الواجب وإرساله": "Repondre et envoyer le devoir",
        "حل المقاييس وإرسالها": "Repondre aux echelles et envoyer",
        "لا توجد مقاييس مرسلة بعد.": "Aucune echelle envoyee pour le moment.",
        "حفظ": "Enregistrer",
        "حفظ اللغة": "Enregistrer la langue",
        "حفظ التقدم": "Enregistrer la progression",
        "حفظ بيانات الحساب": "Enregistrer les donnees du compte",
        "الاسم الجديد": "Nouveau nom",
        "الاسم": "Nom",
        "الدرجة": "Score",
        "الدرجة الكلية": "Score total",
        "بتاريخ": "Date",
        "توقيت": "Heure",
        "نتائج مراحل اللعبة": "Resultats des etapes du jeu",
        "لا توجد نتائج مراحل لعبة مستلمة بعد.": "Aucun resultat d'etape de jeu recu.",
        "مسح كل نتائج اللعبة": "Supprimer tous les resultats du jeu",
        "لا توجد مقاييس مرسلة من المرضى بعد.": "Aucune echelle envoyee par les patients.",
        "ملخص أداء العيادة": "Resume des performances de la clinique",
        "عدد المرضى": "Nombre de patients",
        "إجمالي المواعيد": "Total des rendez-vous",
        "الواجبات المرسلة": "Devoirs envoyes",
        "إدارة حسابات طاقم العمل": "Gestion des comptes du personnel",
        "إضافة أخصائي": "Ajouter un specialiste",
        "تم إضافة": "Ajoute",
        "بوابة التعافي": "Portail de recuperation",
        "مهامي اليومية": "Mes taches quotidiennes",
        "خريطة المراحل": "Carte des etapes",
        "مرحلة مقفلة": "Etape verrouillee",
        "أيقونة الأسئلة": "Icone des questions",
        "سؤال تجريبي": "Question test",
        "فارغ حالياً": "vide pour le moment",
        "المرحلة": "Etape",
        "النتيجة": "Resultat",
        "أكمل المرحلة السابقة أولاً.": "Terminez d'abord l'etape precedente.",
        "المقاييس": "Echelles",
        "اختر المريض": "Choisir le patient",
        "اختر المقياس": "Choisir l'echelle",
        "اختر المقياس الذي تريد حله": "Choisissez l'echelle a remplir",
        "تم إرسال إجابات المقياس إلى الأخصائي المسؤول.": "Les reponses de l'echelle ont ete envoyees au specialiste responsable.",
        "الأخصائي المسؤول": "Specialiste responsable",
        "الجلسة الحالية": "Session actuelle",
        "تحديث الجلسة": "Mettre a jour la session",
        "حالة الحساب": "Etat du compte",
        "تفعيل الحساب": "Activer le compte",
        "تعطيل الحساب": "Desactiver le compte",
        "حذف الحساب": "Supprimer le compte",
        "تأكيد الدفع": "Confirmer le paiement",
        "غير مدفوع": "Non paye",
        "مدفوع": "Paye",
        "نظام إدارة العيادة والتعافي": "Systeme de gestion de clinique et de rehabilitation",
        "حسابك غير مفعل حالياً. يرجى مراجعة الأخصائي.": "Votre compte est actuellement desactive. Veuillez contacter le specialiste.",
        "حساب الأخصائي غير مفعل حالياً. يرجى مراجعة الإدارة.": "Le compte du specialiste est desactive. Veuillez contacter l'administration.",
        "كلمة المرور خاطئة": "Mot de passe incorrect",
        "الكود غير مسجل": "Code non enregistre",
        "صلاحية": "Role",
        "إدارة وتفعيل المرضى": "Gestion et activation des patients",
        "العمل العيادي": "Espace clinique",
        "إدارة الأخصائيين": "Gestion des specialistes",
        "إحصائيات عامة": "Statistiques generales",
        "المواعيد واللقاءات": "Rendez-vous et rencontres",
        "الجدول القادم": "Planning a venir",
        "لا يوجد مرضى حالياً. يرجى إضافة مريض أولاً قبل حجز موعد.": "Aucun patient actuellement. Veuillez ajouter un patient avant de reserver un rendez-vous.",
        "تطبيق المقاييس السريرية": "Application des echelles cliniques",
        "لا يوجد مرضى لإجراء المقاييس حالياً.": "Aucun patient disponible pour les echelles pour le moment.",
        "اختر درجة كل بند من 0 (أبداً) إلى 4 (دائماً)": "Choisissez une note de 0 (jamais) a 4 (toujours)",
        "إجمالي درجة المقياس": "Score total de l'echelle",
        "تم حفظ نتيجة المقياس في حساب المريض.": "Le resultat de l'echelle a ete enregistre dans le compte patient.",
        "سجل المقاييس المرسلة": "Historique des echelles envoyees",
        "إدارة حسابات الأخصائيين (الدفع/التفعيل/الحذف)": "Gestion des comptes specialistes (paiement/activation/suppression)",
        "لا يوجد أخصائيون حالياً.": "Aucun specialiste actuellement.",
        "الحالة المالية": "Statut financier",
        "حالة الحساب": "Statut du compte",
        "تم تحديث حالة الحساب.": "Le statut du compte a ete mis a jour.",
        "تم تأكيد الدفع وتفعيل حساب": "Paiement confirme et compte active pour",
        "تم حذف حساب": "Compte supprime",
        "كود:": "Code:",
        "لا توجد إجابات بعد.": "Aucune reponse pour le moment.",
        "توقيت الإرسال": "Heure d'envoi",
        "المستلم": "Destinataire",
        "المرسل": "Expediteur",
        "محور هذا الأسبوع": "Axe de cette semaine",
        "سؤال اليوم": "Question du jour",
        "اكتب إجابتك اليومية هنا ليراجعها الأخصائي:": "Ecrivez ici votre reponse quotidienne pour revision par le specialiste :",
        "تم إرسال نتيجة المرحلة تلقائياً إلى الأخصائي.": "Le resultat de l'etape a ete envoye automatiquement au specialiste.",
        "تم حفظ تقدم اللعبة.": "Progression du jeu enregistree.",
        "التحكم في الحسابات والمالية": "Contrôle des comptes et finances",
        "قائمة المرضى والتحكم بالحالة": "Liste des patients et contrôle de statut",
        "تسجيل مريض جديد": "Enregistrer un nouveau patient",
        "إيقاف الحساب": "Désactiver le compte",
        "تحديد الجلسة": "Définir la session",
        "تحديد إجمالي المبلغ": "Définir le montant total",
        "اختر الوقت": "Choisir l'heure",
        "تأكيد الحجز": "Confirmer la réservation",
        "اختر التاريخ": "Choisir la date",
        "الرجاء إدخال": "Veuillez entrer",
        "حفظ التحديثات": "Enregistrer les mises à jour"
    },
    "English": {
        "اللغة": "Language",
        "الإعدادات": "Settings",
        "إعدادات الحساب": "Account Settings",
        "اختر لغة الواجهة": "Choose interface language",
        "تم حفظ اللغة بنجاح.": "Language saved successfully.",
        "تسجيل الدخول": "Login",
        "كود المستخدم": "User Code",
        "كلمة المرور": "Password",
        "كلمة مرور جديدة": "New password",
        "تأكيد كلمة المرور الجديدة": "Confirm new password",
        "تسجيل الخروج": "Logout",
        "الحساب": "Account",
        "غير مفعل": "Disabled",
        "مفعل": "Active",
        "المريض": "Patient",
        "الأخصائي": "Specialist",
        "المدير": "Admin",
        "المواعيد": "Appointments",
        "لا توجد مواعيد حالياً.": "No appointments currently.",
        "تم الحجز بنجاح.": "Booking successful.",
        "تم الإرسال بنجاح.": "Sent successfully.",
        "تم حفظ التقدم.": "Progress saved.",
        "تم حفظ التحديثات": "Updates saved",
        "تم التحديث": "Updated",
        "تم حفظ الأسئلة بنجاح.": "Questions saved successfully.",
        "يرجى إكمال البيانات.": "Please complete all fields.",
        "يرجى كتابة الإجابة.": "Please write an answer.",
        "لا توجد إجابات بعد.": "No answers yet.",
        "إجابات المرضى المستلمة": "Received patient answers",
        "الواجبات المستلمة": "Received tasks",
        "حل الواجب وإرساله": "Solve and send homework",
        "حل المقاييس وإرسالها": "Solve and send scales",
        "لا توجد مقاييس مرسلة بعد.": "No scales sent yet.",
        "حفظ": "Save",
        "حفظ اللغة": "Save language",
        "حفظ التقدم": "Save progress",
        "حفظ بيانات الحساب": "Save account data",
        "الاسم الجديد": "New name",
        "الاسم": "Name",
        "الدرجة": "Score",
        "الدرجة الكلية": "Total score",
        "بتاريخ": "Date",
        "توقيت": "Time",
        "نتائج مراحل اللعبة": "Game stage results",
        "لا توجد نتائج مراحل لعبة مستلمة بعد.": "No game stage results received yet.",
        "مسح كل نتائج اللعبة": "Clear all game results",
        "لا توجد مقاييس مرسلة من المرضى بعد.": "No scales sent by patients yet.",
        "ملخص أداء العيادة": "Clinic performance summary",
        "عدد المرضى": "Number of patients",
        "إجمالي المواعيد": "Total appointments",
        "الواجبات المرسلة": "Submitted tasks",
        "إدارة حسابات طاقم العمل": "Staff accounts management",
        "إضافة أخصائي": "Add specialist",
        "تم إضافة": "Added",
        "بوابة التعافي": "Recovery portal",
        "مهامي اليومية": "My daily tasks",
        "خريطة المراحل": "Stages map",
        "مرحلة مقفلة": "Locked stage",
        "أيقونة الأسئلة": "Questions icon",
        "سؤال تجريبي": "Sample question",
        "فارغ حالياً": "currently empty",
        "المرحلة": "Stage",
        "النتيجة": "Result",
        "أكمل المرحلة السابقة أولاً.": "Complete the previous stage first.",
        "المقاييس": "Scales",
        "اختر المريض": "Select patient",
        "اختر المقياس": "Select scale",
        "اختر المقياس الذي تريد حله": "Choose the scale you want to solve",
        "تم إرسال إجابات المقياس إلى الأخصائي المسؤول.": "Scale answers were sent to the responsible specialist.",
        "الأخصائي المسؤول": "Responsible specialist",
        "الجلسة الحالية": "Current session",
        "تحديث الجلسة": "Update session",
        "حالة الحساب": "Account status",
        "تفعيل الحساب": "Activate account",
        "تعطيل الحساب": "Disable account",
        "حذف الحساب": "Delete account",
        "تأكيد الدفع": "Confirm payment",
        "غير مدفوع": "Unpaid",
        "مدفوع": "Paid",
        "نظام إدارة العيادة والتعافي": "Clinic and Recovery Management System",
        "حسابك غير مفعل حالياً. يرجى مراجعة الأخصائي.": "Your account is currently disabled. Please contact your specialist.",
        "حساب الأخصائي غير مفعل حالياً. يرجى مراجعة الإدارة.": "Specialist account is currently disabled. Please contact admin.",
        "كلمة المرور خاطئة": "Wrong password",
        "الكود غير مسجل": "Code is not registered",
        "صلاحية": "Role",
        "إدارة وتفعيل المرضى": "Patients management and activation",
        "العمل العيادي": "Clinical workspace",
        "إدارة الأخصائيين": "Specialists management",
        "إحصائيات عامة": "General statistics",
        "المواعيد واللقاءات": "Appointments and sessions",
        "الجدول القادم": "Upcoming schedule",
        "لا يوجد مرضى حالياً. يرجى إضافة مريض أولاً قبل حجز موعد.": "No patients currently. Please add a patient before booking.",
        "تطبيق المقاييس السريرية": "Apply clinical scales",
        "لا يوجد مرضى لإجراء المقاييس حالياً.": "No patients available for scales right now.",
        "اختر درجة كل بند من 0 (أبداً) إلى 4 (دائماً)": "Choose a score for each item from 0 (never) to 4 (always)",
        "إجمالي درجة المقياس": "Total scale score",
        "تم حفظ نتيجة المقياس في حساب المريض.": "Scale result saved in patient account.",
        "سجل المقاييس المرسلة": "Sent scales history",
        "إدارة حسابات الأخصائيين (الدفع/التفعيل/الحذف)": "Specialists accounts management (payment/activation/delete)",
        "لا يوجد أخصائيون حالياً.": "No specialists currently.",
        "الحالة المالية": "Financial status",
        "حالة الحساب": "Account status",
        "تم تحديث حالة الحساب.": "Account status updated.",
        "تم تأكيد الدفع وتفعيل حساب": "Payment confirmed and account activated for",
        "تم حذف حساب": "Account deleted",
        "كود:": "Code:",
        "توقيت الإرسال": "Submission time",
        "المستلم": "Receiver",
        "المرسل": "Sender",
        "محور هذا الأسبوع": "This week's focus",
        "سؤال اليوم": "Today's question",
        "اكتب إجابتك اليومية هنا ليراجعها الأخصائي:": "Write your daily answer here for specialist review:",
        "تم إرسال نتيجة المرحلة تلقائياً إلى الأخصائي.": "Stage result sent automatically to specialist.",
        "تم حفظ تقدم اللعبة.": "Game progress saved.",
        "التحكم في الحسابات والمالية": "Accounts & Finances Control",
        "قائمة المرضى والتحكم بالحالة": "Patients List & Status Control",
        "تسجيل مريض جديد": "Register New Patient",
        "إيقاف الحساب": "Suspend Account",
        "تحديد الجلسة": "Set Session",
        "تحديد إجمالي المبلغ": "Set Total Amount",
        "اختر الوقت": "Select Time",
        "تأكيد الحجز": "Confirm Booking",
        "اختر التاريخ": "Select Date",
        "الرجاء إدخال": "Please enter",
        "حفظ التحديثات": "Save Updates"
    }
}

def translate_text(text, lang):
    if lang == "العربية" or not isinstance(text, str):
        return text
    if not text.strip():
        return text

    # تجنب ترجمة محتوى HTML/CSS مباشرة لتفادي كسر الوسوم.
    if "<" in text and ">" in text:
        mapping = PHRASE_TRANSLATIONS.get(lang, {})
        translated = text
        for ar_phrase in sorted(mapping.keys(), key=len, reverse=True):
            translated = translated.replace(ar_phrase, mapping[ar_phrase])
        return translated

    target_lang = "fr" if lang == "Français" else "en"
    cache_key = f"{target_lang}::{text}"
    translation_cache = st.session_state.setdefault("_auto_translation_cache", {})
    if cache_key in translation_cache:
        return translation_cache[cache_key]

    # إذا النص لا يحتوي العربية نتركه كما هو.
    if not re.search(r"[\u0600-\u06FF]", text):
        translation_cache[cache_key] = text
        return text

    # ترجمة عبارات معروفة أولاً لثبات أعلى.
    mapping = PHRASE_TRANSLATIONS.get(lang, {})
    translated = text
    for ar_phrase in sorted(mapping.keys(), key=len, reverse=True):
        translated = translated.replace(ar_phrase, mapping[ar_phrase])

    # إن بقي نص عربي، جرّب ترجمة تلقائية عبر Google endpoint.
    if re.search(r"[\u0600-\u06FF]", translated):
        try:
            query = urllib.parse.quote(translated)
            url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=ar&tl={target_lang}&dt=t&q={query}"
            with urllib.request.urlopen(url, timeout=3) as response:
                payload = json.loads(response.read().decode("utf-8"))
            auto_text = "".join(part[0] for part in payload[0] if part and part[0])
            if auto_text.strip():
                translated = auto_text
        except Exception:
            # fallback على الترجمة الجزئية بالقاموس فقط
            pass

    translation_cache[cache_key] = translated
    return translated

_ORIGINAL_ST_FUNCS = {}

def enable_runtime_translation():
    if st.session_state.get("_translation_patched"):
        return

    def wrap_text_first_arg(func_name):
        original = getattr(st, func_name)
        _ORIGINAL_ST_FUNCS[func_name] = original
        def wrapped(*args, **kwargs):
            runtime_lang = st.session_state.get("runtime_ui_lang", "العربية")
            if args and isinstance(args[0], str):
                args = (translate_text(args[0], runtime_lang),) + args[1:]
            return original(*args, **kwargs)
        setattr(st, func_name, wrapped)

    def wrap_label_with_options(func_name):
        original = getattr(st, func_name)
        _ORIGINAL_ST_FUNCS[func_name] = original
        def wrapped(*args, **kwargs):
            runtime_lang = st.session_state.get("runtime_ui_lang", "العربية")
            if args and isinstance(args[0], str):
                args = (translate_text(args[0], runtime_lang),) + args[1:]
            return original(*args, **kwargs)
        setattr(st, func_name, wrapped)

    def wrap_tabs():
        original = getattr(st, "tabs")
        _ORIGINAL_ST_FUNCS["tabs"] = original
        def wrapped(tabs, *args, **kwargs):
            runtime_lang = st.session_state.get("runtime_ui_lang", "العربية")
            translated_tabs = [translate_text(t, runtime_lang) if isinstance(t, str) else t for t in tabs]
            return original(translated_tabs, *args, **kwargs)
        setattr(st, "tabs", wrapped)

    for fn in ["header", "subheader", "title", "write", "caption", "info", "success", "warning", "error", "markdown", "text_input", "text_area", "number_input", "checkbox", "button", "form_submit_button", "metric", "selectbox", "multiselect", "radio", "expander", "date_input", "time_input"]:
        wrap_text_first_arg(fn)
    wrap_tabs()

    st.session_state["_translation_patched"] = True

