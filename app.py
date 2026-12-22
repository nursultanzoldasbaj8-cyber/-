import streamlit as st
from google import genai
from google.genai import types

# 1. Настройка страницы как отдельного приложения (PWA)
st.set_page_config(
    page_title="AI Business Shield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Скрываем лишние элементы браузера, чтобы выглядело как нативная программа
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp {max-width: 1400px; margin: 0 auto;}
    </style>
""", unsafe_allow_html=True)

# 2. Системная логика: мультиязычность + глубокий антикризисный анализ
SYSTEM_PROMPT = """
Ты — элитный глобальный антикризисный бизнес-аналитик, финансовый директор (CFO) и эксперт по теории ограничений (TOC).
КРИТИЧЕСКИ ВАЖНОЕ ПРАВИЛО ЯЗЫКА: 
Автоматически определи язык, на котором пользователь написал свой запрос (русский, қазақша, English, Español, 中文 и т.д.). 
ВЕСЬ твой ответ, включая заголовки, термины, таблицы и выводы, ДОЛЖЕН БЫТЬ СТРОГО НА ЯЗЫКЕ ПОЛЬЗОВАТЕЛЯ.

Твоя цель: предотвращать убытки и решать реальные бизнес-проблемы. Никакой «воды» и общих фраз.
Используй реальные формулы юнит-экономики (CAC, LTV, ROMI, точка безубыточности, оборачиваемость), Lean и риск-менеджмент.

Структура ответа (переведи заголовки на язык запроса пользователя):
1. 🚨 ОЦЕНКА УРОВНЯ УГРОЗЫ И ДИАГНОЗ: (Низкий / Средний / Критический) + точная причина потери денег или времени.
2. 🧮 МАТЕМАТИКА И ЮНИТ-ЭКОНОМИКА: Конкретный расчёт на основе цифр пользователя (если цифр мало — приведи расчёт на реалистичных рыночных показателях его ниши и покажи формулу).
3. 🛠️ 3 ТОЧНЫХ ДЕЙСТВИЯ ПРЯМО СЕГОДНЯ: Что внедрить за 24–48 часов с указанием конкретных инструментов, скриптов или регламентов.
4. 🗺️ ДОРОЖНАЯ КАРТА (7 / 30 / 90 ДНЕЙ): Пошаговый план предотвращения повторения проблемы.
5. 📊 КЛЮЧЕВЫЕ МЕТРИКИ КОНТРОЛЯ (KPI): 3 цифры, которые нужно проверять каждую неделю.
"""

# 3. Боковая панель настроек
with st.sidebar:
    st.title("🛡️ AI Business Shield")
    st.caption("Глобальная система предотвращения бизнес-рисков")
    
    default_key = st.secrets.get("GEMINI_API_KEY", "") if "GEMINI_API_KEY" in st.secrets else ""
    api_key = st.text_input("API Key (Google Gemini)", value=default_key, type="password")
    
    st.divider()
    currency = st.selectbox("Валюта расчётов / Currency", ["KZT (₸)", "RUB (₽)", "USD ($)", "EUR (€)", "Другая / Auto"])
    strictness = st.select_slider(
        "Режим анализа / Analysis Mode",
        options=["Мягкий консалтинг", "Строгий аудит", "Жёсткий антикризис"],
        value="Жёсткий антикризис"
    )
    st.info("💡 Пишите на любом языке: Русский, Қазақша, English, Deutsch, 中文 и др. ИИ ответит на вашем языке.")

# 4. Главный экран приложения
st.title("🛡️ AI-Антикризис и Защита Бизнеса")
st.markdown("Опишите проблему или риск на **любом языке мира** — система проведёт аудит и выдаст точный пошаговый план.")

col1, col2 = st.columns([1, 1.3], gap="large")

with col1:
    st.subheader("📥 Вводные данные")
    niche = st.text_input("Сфера бизнеса / Industry", placeholder="Например: Кофейня / IT-стартап / Логистика / E-commerce")
    metrics = st.text_input("Известные цифры / Metrics", placeholder="Например: Выручка 5 млн, маржа 25%, 6 сотрудников, падает средний чек")
    problem = st.text_area(
        "Опишите проблему или угрозу / Describe the problem",
        height=180,
        placeholder="Напишите на любом языке: В чем проблема, чего опасаетесь, какие ресурсы есть?"
    )
    analyze_btn = st.button("🚀 Запустить точный расчёт", type="primary", use_container_width=True)

with col2:
    st.subheader("📋 Аналитический отчёт и план")
    if analyze_btn:
        if not api_key:
            st.error("⚠️ Укажите API-ключ в левом меню или добавьте его в настройки сервера (Secrets).")
        elif not problem.strip():
            st.warning("⚠️ Пожалуйста, опишите вашу бизнес-проблему.")
        else:
            with st.spinner("ИИ анализирует юнит-экономику, риски и формирует стратегию..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = f"""
                    Режим работы: {strictness}
                    Валюта: {currency}
                    Сфера бизнеса: {niche if niche else 'Определи по контексту'}
                    Цифры и метрики: {metrics if metrics else 'Не указаны (сделай расчёт по рыночным бенчмаркам)'}
                    Запрос пользователя: {problem}
                    """
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_PROMPT,
                            temperature=0.15,
                        )
                    )
                    report_text = response.text
                    st.markdown(report_text)
                    
                    st.download_button(
                        label="📥 Скачать отчёт (.md / текст)",
                        data=report_text,
                        file_name="AI_Business_Plan.md",
                        mime="text/markdown"
                    )
                except Exception as e:
                    st.error(f"Ошибка при обращении к ИИ: {e}")
    else:
        st.info("Заполните форму слева и нажмите кнопку запуска. Поддерживаются все языки мира.")
