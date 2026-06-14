import streamlit as st

st.set_page_config(
    page_title="مولّد البرومبتات الذكية",
    page_icon="✨",
    layout="wide",
)

# ─── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
  html, body, [class*="css"] { font-family: 'Cairo', sans-serif; }
  .domain-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 12px; padding: 16px 20px; color: white;
    margin-bottom: 8px; cursor: pointer; transition: transform .2s;
  }
  .domain-card:hover { transform: translateY(-2px); }
  .prompt-box {
    background: #f8f9fa; border-left: 4px solid #667eea;
    border-radius: 8px; padding: 16px; margin: 8px 0;
    font-size: 15px; line-height: 1.8; direction: rtl;
  }
  .tag {
    display: inline-block; background: #e9ecef; border-radius: 20px;
    padding: 3px 12px; margin: 3px; font-size: 13px; color: #495057;
  }
  .section-title { color: #495057; font-size: 13px; font-weight: 600;
    text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; }
</style>
""", unsafe_allow_html=True)

# ─── DOMAIN DATA ───────────────────────────────────────────────────────────────
DOMAINS = {
    "💻 برمجة وتقنية": {
        "color": "#4361ee",
        "subcategories": {
            "شرح كود": {
                "fields": {"الكود": "text_area", "اللغة": "text_input"},
                "template": "أنت مبرمج خبير. اشرح الكود التالي المكتوب بلغة {اللغة} بطريقة واضحة وبسيطة، ووضح ماذا يفعل كل جزء:\n\n```{اللغة}\n{الكود}\n```\n\nثم اقترح تحسينات إن وجدت.",
            },
            "توليد كود": {
                "fields": {"المهمة": "text_area", "اللغة": "text_input", "المستوى": "selectbox:مبتدئ|متوسط|متقدم"},
                "template": "اكتب كودًا بلغة {اللغة} يقوم بالمهمة التالية:\n{المهمة}\n\nالمستوى المطلوب: {المستوى}\nاضف تعليقات توضيحية داخل الكود، واشرح الخطوات بإيجاز.",
            },
            "إصلاح بج": {
                "fields": {"الكود": "text_area", "وصف المشكلة": "text_area"},
                "template": "لدي الكود التالي يحتوي على خطأ:\n\n```\n{الكود}\n```\n\nالمشكلة: {وصف المشكلة}\n\nحدد سبب الخطأ بدقة، وقدم الكود المصحح مع شرح التغييرات.",
            },
            "مراجعة كود": {
                "fields": {"الكود": "text_area", "الهدف من الكود": "text_input"},
                "template": "راجع الكود التالي من حيث الجودة والأداء والأمان:\n\n```\n{الكود}\n```\n\nالهدف: {الهدف من الكود}\n\nقيّم: 1) قابلية القراءة 2) الأداء 3) الأمان 4) أفضل الممارسات. وقدم اقتراحات تحسين محددة.",
            },
        },
    },
    "✍️ كتابة وإبداع": {
        "color": "#f72585",
        "subcategories": {
            "قصة قصيرة": {
                "fields": {"الشخصية الرئيسية": "text_input", "الموضوع": "text_input", "النهاية": "selectbox:سعيدة|مفتوحة|مأساوية|مفاجئة"},
                "template": "اكتب قصة قصيرة إبداعية بطلها {الشخصية الرئيسية}. موضوع القصة: {الموضوع}. النهاية يجب أن تكون {النهاية}.\n\nاجعل القصة مشوقة، غنية بالتفاصيل الحسية، وتتضمن حوارًا حيًا بين الشخصيات.",
            },
            "مقال احترافي": {
                "fields": {"الموضوع": "text_input", "الجمهور المستهدف": "text_input", "الطول": "selectbox:قصير (300 كلمة)|متوسط (600 كلمة)|طويل (1000 كلمة)"},
                "template": "اكتب مقالًا احترافيًا عن: {الموضوع}\n\nالجمهور المستهدف: {الجمهور المستهدف}\nالطول المطلوب: {الطول}\n\nالمقال يجب أن يتضمن: مقدمة جذابة، نقاط رئيسية مدعومة بأدلة، وخاتمة تدعو للتفكير.",
            },
            "شعر": {
                "fields": {"الموضوع": "text_input", "النوع": "selectbox:فصحى|عامية|هايكو|حر", "المشاعر": "text_input"},
                "template": "اكتب قصيدة {النوع} عن {الموضوع}، تعبر عن مشاعر {المشاعر}.\n\nاجعل الصور الشعرية حية ومبتكرة، وانتبه للإيقاع والموسيقى الداخلية للقصيدة.",
            },
            "تحسين نص": {
                "fields": {"النص": "text_area", "الغرض": "selectbox:رسمي|إبداعي|تسويقي|أكاديمي"},
                "template": "أنت محرر محترف. حسّن النص التالي ليصبح أكثر جاذبية وإقناعًا للغرض {الغرض}:\n\n{النص}\n\nقدم النص المحسّن، ثم اشرح أهم التغييرات التي أجريتها ولماذا.",
            },
        },
    },
    "📈 تسويق وأعمال": {
        "color": "#f77f00",
        "subcategories": {
            "بوست سوشيال ميديا": {
                "fields": {"المنتج/الخدمة": "text_input", "المنصة": "selectbox:انستغرام|لينكدإن|تويتر|فيسبوك|تيك توك", "الهدف": "selectbox:زيادة المبيعات|بناء الوعي|التفاعل|جذب عملاء"},
                "template": "اكتب {عدد} بوستات لمنصة {المنصة} عن {المنتج/الخدمة}.\n\nالهدف: {الهدف}\n\nلكل بوست: عنوان جذاب، محتوى مقنع، hashtags مناسبة، ودعوة للعمل (CTA) واضحة. استخدم لغة {المنصة} المناسبة.",
                "extra_defaults": {"عدد": "3"},
            },
            "وصف منتج": {
                "fields": {"اسم المنتج": "text_input", "المميزات الرئيسية": "text_area", "الجمهور المستهدف": "text_input"},
                "template": "اكتب وصفًا تسويقيًا مقنعًا لمنتج {اسم المنتج}.\n\nالمميزات: {المميزات الرئيسية}\nالجمهور: {الجمهور المستهدف}\n\nالوصف يجب أن يثير الرغبة، يحل مشكلة العميل، ويدفعه للشراء.",
            },
            "خطة تسويقية": {
                "fields": {"المنتج/الشركة": "text_input", "الميزانية": "selectbox:محدودة|متوسطة|كبيرة", "المدة": "selectbox:شهر|3 أشهر|6 أشهر|سنة"},
                "template": "ضع خطة تسويقية لـ {المنتج/الشركة} لمدة {المدة} بميزانية {الميزانية}.\n\nتضمن الخطة: تحليل السوق، الجمهور المستهدف، القنوات التسويقية، المحتوى المقترح، مؤشرات قياس النجاح (KPIs).",
            },
            "ردود على العملاء": {
                "fields": {"شكوى العميل": "text_area", "نوع العمل": "text_input"},
                "template": "أنت موظف خدمة عملاء محترف في {نوع العمل}. رد على شكوى العميل التالية بأسلوب محترف وودّي:\n\n\"{شكوى العميل}\"\n\nالرد يجب أن يُقرّ بالمشكلة، يعتذر بصدق، ويقدم حلًا عمليًا.",
            },
        },
    },
    "🎓 تعليم وتدريب": {
        "color": "#43aa8b",
        "subcategories": {
            "شرح مفهوم": {
                "fields": {"المفهوم": "text_input", "المستوى": "selectbox:طفل (8 سنوات)|مبتدئ|متوسط|متقدم", "المجال": "text_input"},
                "template": "اشرح مفهوم {المفهوم} في {المجال} لشخص {المستوى}.\n\nاستخدم: أمثلة من الحياة اليومية، تشبيهات بسيطة، وتدرج من العام للخاص. اختم بـ 3 نقاط رئيسية يجب تذكرها.",
            },
            "خطة درس": {
                "fields": {"الموضوع": "text_input", "المرحلة": "selectbox:ابتدائي|إعدادي|ثانوي|جامعي", "مدة الدرس": "selectbox:30 دقيقة|45 دقيقة|60 دقيقة|90 دقيقة"},
                "template": "صمم خطة درس احترافية عن {الموضوع} للمرحلة {المرحلة}، مدتها {مدة الدرس}.\n\nتضمن: الأهداف التعليمية، خطوات الدرس، الأنشطة التفاعلية، أدوات التقييم، والواجب المنزلي.",
            },
            "أسئلة اختبار": {
                "fields": {"الموضوع": "text_input", "نوع الأسئلة": "selectbox:اختيار من متعدد|صح وخطأ|مقالي|مزيج", "عدد الأسئلة": "selectbox:5|10|15|20"},
                "template": "اصنع {عدد الأسئلة} سؤالًا لاختبار {الموضوع}، نوع الأسئلة: {نوع الأسئلة}.\n\nتأكد أن الأسئلة تغطي مستويات تفكير مختلفة (تذكر، فهم، تطبيق، تحليل). اضف الإجابات الصحيحة في النهاية.",
            },
            "ملخص دراسي": {
                "fields": {"النص": "text_area", "عدد النقاط": "selectbox:5|10|15"},
                "template": "لخّص النص التالي في {عدد النقاط} نقاط رئيسية سهلة الحفظ:\n\n{النص}\n\nاجعل كل نقطة موجزة ومباشرة، ورتبها بترتيب منطقي. أضف قسمًا للمصطلحات الرئيسية إن وجدت.",
            },
        },
    },
    "🎨 تصميم وإبداع بصري": {
        "color": "#9b5de5",
        "subcategories": {
            "وصف صورة لـ AI": {
                "fields": {"الموضوع": "text_input", "النمط": "selectbox:فوتوغرافي|رسوم متحركة|ديجيتال آرت|زيتي|رسم بالقلم", "المزاج": "selectbox:دافئ|بارد|درامي|مرح|هادئ"},
                "template": "A {النمط} image of {الموضوع}, {المزاج} mood, highly detailed, professional lighting, 4K quality, masterpiece, trending on artstation.",
            },
            "فكرة تصميم": {
                "fields": {"نوع التصميم": "selectbox:لوغو|بوستر|واجهة تطبيق|موقع ويب|غلاف كتاب", "للـ": "text_input", "الطابع": "selectbox:عصري|كلاسيكي|بسيط|جريء|رقيق"},
                "template": "أنت مصمم جرافيك خبير. اقترح تصميم {نوع التصميم} لـ {للـ}.\n\nالطابع البصري: {الطابع}\n\nقدم: الألوان المقترحة (مع كود hex)، الخطوط المناسبة، التخطيط العام، والعناصر البصرية الرئيسية.",
            },
            "نقد تصميم": {
                "fields": {"وصف التصميم": "text_area", "الغرض": "text_input"},
                "template": "قيّم التصميم التالي من منظور احترافي:\n\n{وصف التصميم}\n\nالغرض من التصميم: {الغرض}\n\nقيّم: التوازن البصري، الألوان، التباين، تجربة المستخدم، وقدم 5 اقتراحات تحسين محددة.",
            },
        },
    },
    "🏥 صحة ورفاهية": {
        "color": "#06d6a0",
        "subcategories": {
            "خطة تمرين": {
                "fields": {"الهدف": "selectbox:خسارة وزن|بناء عضلات|لياقة عامة|مرونة", "المستوى": "selectbox:مبتدئ|متوسط|متقدم", "الوقت المتاح": "selectbox:15 دقيقة|30 دقيقة|45 دقيقة|ساعة"},
                "template": "صمم برنامج تمرين أسبوعي بهدف {الهدف} للمستوى {المستوى}، الوقت المتاح يوميًا: {الوقت المتاح}.\n\nلكل يوم: التمارين، عدد المجموعات والتكرارات، وقت الراحة. أضف نصائح للتغذية المكملة.\n\n⚠️ تنبيه: استشر طبيبك قبل البدء في أي برنامج رياضي.",
            },
            "نظام غذائي": {
                "fields": {"الهدف": "selectbox:خسارة وزن|زيادة وزن|صحة عامة|نظام نباتي", "الحساسية": "text_input", "عدد الوجبات": "selectbox:3|5|6"},
                "template": "ضع خطة غذائية أسبوعية لهدف {الهدف}، عدد الوجبات: {عدد الوجبات} يوميًا.\n\nتجنب: {الحساسية}\n\nلكل يوم: الفطور، الغداء، العشاء، والوجبات الخفيفة. أضف القيم الغذائية التقريبية.\n\n⚠️ استشر أخصائي تغذية قبل اتباع أي نظام غذائي.",
            },
            "تأمل واسترخاء": {
                "fields": {"المشكلة": "selectbox:قلق|توتر|أرق|ضغط عمل|حزن", "الوقت": "selectbox:5 دقائق|10 دقائق|20 دقيقة"},
                "template": "أرشدني لجلسة تأمل مدتها {الوقت} للتخلص من {المشكلة}.\n\nاستخدم تقنيات التنفس العميق، الاسترخاء التدريجي، والتصور الإيجابي. قدم التعليمات خطوة بخطوة بأسلوب هادئ ومطمئن.",
            },
        },
    },
    "💼 مهنة وتطوير ذات": {
        "color": "#118ab2",
        "subcategories": {
            "سيرة ذاتية": {
                "fields": {"المسمى الوظيفي": "text_input", "سنوات الخبرة": "selectbox:حديث التخرج|1-3 سنوات|3-7 سنوات|+7 سنوات", "أبرز الإنجازات": "text_area"},
                "template": "اكتب قسم 'الملخص المهني' في سيرة ذاتية لـ {المسمى الوظيفي} بخبرة {سنوات الخبرة}.\n\nالإنجازات: {أبرز الإنجازات}\n\nاجعل الملخص قويًا، مركزًا على القيمة المضافة، ومناسبًا لسوق العمل الحديث. لا يتجاوز 150 كلمة.",
            },
            "التحضير للمقابلة": {
                "fields": {"الوظيفة": "text_input", "الشركة": "text_input", "نقطة ضعف": "text_input"},
                "template": "ساعدني في التحضير لمقابلة عمل لوظيفة {الوظيفة} في شركة {الشركة}.\n\n1. اقترح 10 أسئلة متوقعة مع إجاباتها النموذجية\n2. كيف أتعامل مع سؤال 'ما نقطة ضعفك؟' وجوابي المقترح: {نقطة ضعف}\n3. أسئلة يجب أن أطرحها على المحاور",
            },
            "تطوير مهارة": {
                "fields": {"المهارة": "text_input", "المستوى الحالي": "selectbox:صفر|مبتدئ|متوسط", "الوقت المتاح": "selectbox:30 دقيقة/يوم|ساعة/يوم|ساعتين/يوم"},
                "template": "ضع خطة تعلم شهرية لإتقان {المهارة} من مستوى {المستوى الحالي} إلى متقدم.\n\nالوقت المتاح: {الوقت المتاح}\n\nالخطة تتضمن: المصادر المجانية والمدفوعة، التمارين العملية، مؤشرات قياس التقدم، والجدول الزمني الأسبوعي.",
            },
        },
    },
    "🍳 طبخ وأكل": {
        "color": "#e63946",
        "subcategories": {
            "وصفة طبخ": {
                "fields": {"الطبق": "text_input", "عدد الأشخاص": "selectbox:1-2|4-6|8+", "القيود": "selectbox:لا يوجد|بدون جلوتين|نباتي|حلال فقط|قليل السعرات"},
                "template": "أعطني وصفة كاملة لعمل {الطبق} لـ {عدد الأشخاص} أشخاص.\n\nالقيود الغذائية: {القيود}\n\nتضمن: قائمة المكونات بالوزن الدقيق، خطوات التحضير مرتبة، وقت الطهي، ودرجة الحرارة. أضف نصائح للطعم المثالي.",
            },
            "بدائل مكونات": {
                "fields": {"المكون": "text_input", "الوصفة": "text_input"},
                "template": "اقترح 5 بدائل لـ {المكون} في وصفة {الوصفة}، مع توضيح:\n- التأثير على الطعم\n- نسبة الاستبدال (مثلًا: 1:1 أو 1:0.5)\n- أي تعديلات في طريقة الطهي",
            },
            "تخطيط وجبات": {
                "fields": {"الميزانية": "selectbox:اقتصادية|متوسطة|مرنة", "عدد الأفراد": "selectbox:1|2-3|4-6", "النظام": "selectbox:عادي|صحي|رياضي|نباتي"},
                "template": "خطط وجبات أسبوع كامل (إفطار + غداء + عشاء) لـ {عدد الأفراد} أفراد.\n\nالميزانية: {الميزانية} | النظام الغذائي: {النظام}\n\nأضف: قائمة تسوق موحدة، وأفكار للتحضير المسبق لتوفير الوقت.",
            },
        },
    },
}


def build_prompt(template: str, values: dict, extra: dict = None) -> str:
    filled = dict(values)
    if extra:
        filled.update(extra)
    for k, v in filled.items():
        template = template.replace("{" + k + "}", v or f"[{k}]")
    return template


def init_state():
    if "history" not in st.session_state:
        st.session_state.history = []
    if "active_domain" not in st.session_state:
        st.session_state.active_domain = list(DOMAINS.keys())[0]
    if "active_sub" not in st.session_state:
        first_domain = list(DOMAINS.keys())[0]
        st.session_state.active_sub = list(DOMAINS[first_domain]["subcategories"].keys())[0]


def main():
    init_state()

    # Header
    st.markdown("""
    <div style='text-align:center; padding: 20px 0 10px;'>
      <h1 style='font-size:2.5rem; margin:0;'>✨ مولّد البرومبتات الذكية</h1>
      <p style='color:#6c757d; font-size:1.1rem;'>اختر المجال، خصّص البرومبت، واستخدمه فورًا</p>
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    # ── Layout ────────────────────────────────────────────────────────────────
    left, right = st.columns([1, 2.5], gap="large")

    # ── LEFT: Domain + Subcategory Selector ───────────────────────────────────
    with left:
        st.markdown("#### 🗂️ اختر المجال")
        for domain_name, domain_data in DOMAINS.items():
            is_active = st.session_state.active_domain == domain_name
            if st.button(
                domain_name,
                key=f"btn_{domain_name}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                st.session_state.active_domain = domain_name
                st.session_state.active_sub = list(domain_data["subcategories"].keys())[0]
                st.rerun()

    # ── RIGHT: Subcategory + Form ─────────────────────────────────────────────
    with right:
        domain = DOMAINS[st.session_state.active_domain]
        subcategories = domain["subcategories"]

        st.markdown(f"#### {st.session_state.active_domain}")

        # Subcategory tabs
        sub_names = list(subcategories.keys())
        tabs = st.tabs(sub_names)

        for tab, sub_name in zip(tabs, sub_names):
            with tab:
                sub_data = subcategories[sub_name]
                fields = sub_data["fields"]
                template = sub_data["template"]
                extra = sub_data.get("extra_defaults", {})

                st.markdown(f"<div class='section-title'>ملأ الحقول لتوليد البرومبت</div>", unsafe_allow_html=True)

                field_values = {}
                with st.form(key=f"form_{sub_name}"):
                    for field_name, field_type in fields.items():
                        label = field_name
                        if field_type == "text_input":
                            field_values[field_name] = st.text_input(label, key=f"{sub_name}_{field_name}")
                        elif field_type == "text_area":
                            field_values[field_name] = st.text_area(label, height=120, key=f"{sub_name}_{field_name}")
                        elif field_type.startswith("selectbox:"):
                            options = field_type.split(":")[1].split("|")
                            field_values[field_name] = st.selectbox(label, options, key=f"{sub_name}_{field_name}")

                    generate = st.form_submit_button("⚡ توليد البرومبت", use_container_width=True, type="primary")

                if generate:
                    prompt = build_prompt(template, field_values, extra)
                    st.session_state.history.insert(0, {
                        "domain": st.session_state.active_domain,
                        "sub": sub_name,
                        "prompt": prompt,
                    })
                    st.success("تم توليد البرومبت بنجاح!")
                    st.markdown("**البرومبت الجاهز:**")
                    st.markdown(f"<div class='prompt-box'>{prompt.replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)
                    st.code(prompt, language=None)
                    st.caption("انسخ البرومبت من المربع أعلاه ✂️")

    # ── History ───────────────────────────────────────────────────────────────
    if st.session_state.history:
        st.divider()
        with st.expander(f"📋 سجل البرومبتات ({len(st.session_state.history)})", expanded=False):
            col_clear, _ = st.columns([1, 5])
            with col_clear:
                if st.button("🗑️ مسح السجل", type="secondary"):
                    st.session_state.history = []
                    st.rerun()

            for i, item in enumerate(st.session_state.history[:10]):
                st.markdown(f"**{i+1}. {item['domain']} ← {item['sub']}**")
                st.code(item["prompt"][:300] + ("..." if len(item["prompt"]) > 300 else ""), language=None)
                st.markdown("---")

    # ── Footer ────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style='text-align:center; color:#adb5bd; font-size:13px; margin-top:40px;'>
      ✨ مولّد البرومبتات الذكية | 8 مجالات | 25+ نوع برومبت
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
