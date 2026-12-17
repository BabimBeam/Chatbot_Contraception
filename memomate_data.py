# -*- coding: utf-8 -*-
"""
ข้อมูลเนื้อหาของหน้า Memomate – AI Contraception Counselor  (/ChatbotContraception)

แก้ไขข้อความ สถานะ หรือรูปภาพของหน้าเว็บได้ที่ไฟล์นี้ที่เดียว
แล้วรีเฟรชหน้าเว็บ (เปิด Flask ด้วย debug=True จะโหลดใหม่อัตโนมัติ)

หลักการสำคัญของหน้านี้
- ห้ามใส่คะแนน/ผลการทดลองที่ยังไม่มีจริง  ให้ใช้สถานะ "Under evaluation"
- เทคโนโลยีที่ยังไม่ได้ใช้งานจริง ให้ใช้สถานะ "In development", "Planned" หรือ "Proposed"
- ช่องที่มี  # TODO  คือข้อมูลที่ควรตรวจสอบ/แก้เป็นข้อมูลจริง
"""

MEMOMATE = {
    # ------------------------------------------------------------------
    # ข้อมูลทั่วไป
    # ------------------------------------------------------------------
    "brand": "Memomate",
    "fullname": "AI Contraception Counselor",
    "tagline": "Your Smart Companion for Reproductive Health",
    "description": (
        "An AI-powered conversational platform designed to provide accessible, "
        "reliable, and evidence-based information about contraception, reproductive "
        "health, and sexually transmitted infection prevention."
    ),
    "closing": "Empowering Better Reproductive Health Through AI.",
    "contact_email": None,   # TODO ใส่อีเมลติดต่อโครงการ เช่น "memomate.project@kkumail.com"  (None = แสดงข้อความ placeholder)

    # เมนูนำทาง  (id ต้องตรงกับ id ของ section ใน template)
    "nav": [
        {"id": "about", "label": "About"},
        {"id": "features", "label": "Features"},
        {"id": "architecture", "label": "Architecture"},
        {"id": "knowledge", "label": "Knowledge base"},
        {"id": "dashboard", "label": "Cycle demo"},
        {"id": "technology", "label": "Technology"},
        {"id": "evaluation", "label": "Evaluation"},
        {"id": "gallery", "label": "Gallery"},
    ],

    # ------------------------------------------------------------------
    # SECTION 2: About
    # ------------------------------------------------------------------
    "about": {
        "title": "Making Reproductive Health Knowledge Accessible",
        "lead": (
            "Memomate เป็นแพลตฟอร์มปัญญาประดิษฐ์เชิงสนทนาที่พัฒนาขึ้นเพื่อให้ความรู้และส่งเสริมการคุมกำเนิด "
            "รวมถึงการลดความเสี่ยงจากโรคติดต่อทางเพศสัมพันธ์"
        ),
        "body": (
            "โดยประยุกต์ใช้เทคโนโลยี Conversational AI และ Retrieval-Augmented Generation (RAG) "
            "เพื่อช่วยให้ผู้ใช้สามารถเข้าถึงข้อมูลสุขภาพทางเพศที่ถูกต้องและมีแหล่งอ้างอิงที่น่าเชื่อถือ"
        ),
        "pillars": [
            {"icon": "message-square", "title": "คุยผ่าน LINE", "text": "ถามได้ในแอปที่ใช้อยู่ทุกวัน ไม่ต้องติดตั้งแอปใหม่"},
            {"icon": "book-open-text", "title": "ตอบจากแนวทางเวชปฏิบัติ", "text": "คำตอบอ้างอิงจากเอกสารของ WHO, CDC และแนวทางของประเทศไทย"},
            {"icon": "lock", "title": "ถามได้โดยไม่ต้องเขินอาย", "text": "เรื่องที่ไม่กล้าถามใคร ถามแชตบอตได้ทุกเวลา"},
        ],
    },

    # ------------------------------------------------------------------
    # SECTION 3: Objectives
    # ------------------------------------------------------------------
    "objectives": [
        {"icon": "book-open-text", "title": "Contraception Education",
         "text": "ให้ความรู้เกี่ยวกับวิธีการคุมกำเนิดที่เหมาะสม"},
        {"icon": "shield-check", "title": "STI Prevention",
         "text": "ส่งเสริมความรู้เกี่ยวกับการป้องกันโรคติดต่อทางเพศสัมพันธ์"},
        {"icon": "globe", "title": "Accessible Healthcare Information",
         "text": "เพิ่มช่องทางการเข้าถึงข้อมูลสุขภาพทางเพศ"},
        {"icon": "bot", "title": "Intelligent AI Assistance",
         "text": "พัฒนาระบบ AI Chatbot เพื่อให้ข้อมูลอย่างเป็นระบบและเหมาะสมกับคำถามของผู้ใช้"},
    ],

    # ------------------------------------------------------------------
    # SECTION 4: Key features
    # ------------------------------------------------------------------
    "features": [
        {"icon": "message-circle-heart", "title": "AI Contraception Counselor", "group": "chat",
         "text": "ระบบสนทนาเพื่อให้ข้อมูลเกี่ยวกับวิธีการคุมกำเนิด"},
        {"icon": "shield-plus", "title": "STI Prevention", "group": "chat",
         "text": "ให้ข้อมูลเกี่ยวกับโรคติดต่อทางเพศสัมพันธ์และการป้องกัน"},
        {"icon": "calendar-heart", "title": "Menstrual Cycle Tracking", "group": "cycle",
         "text": "บันทึกข้อมูลประจำเดือนและติดตามรอบเดือน"},
        {"icon": "egg", "title": "Ovulation Prediction", "group": "cycle",
         "text": "คำนวณวันตกไข่โดยใช้ข้อมูลรอบเดือน"},
        {"icon": "flower-2", "title": "Fertility Window Estimation", "group": "cycle",
         "text": "ประมาณช่วงเวลาที่มีโอกาสตั้งครรภ์"},
        {"icon": "user-round-cog", "title": "Personalized Health Information", "group": "chat",
         "text": "ให้ข้อมูลตามบริบทและข้อมูลที่ผู้ใช้ให้ไว้"},
    ],

    # ------------------------------------------------------------------
    # SECTION 5: System architecture  (ลำดับตาม workflow)
    # ------------------------------------------------------------------
    "pipeline": [
        {"key": "user", "icon": "user", "title": "User",
         "text": "ผู้ใช้พิมพ์คำถามเรื่องการคุมกำเนิด สุขภาพทางเพศ หรือ STI ผ่านห้องแชต LINE",
         "tech": ["LINE app"]},
        {"key": "line", "icon": "message-square", "title": "LINE Chatbot",
         "text": "LINE Messaging API รับข้อความผ่าน Webhook แล้วส่งต่อไปยัง Python backend",
         "tech": ["LINE Messaging API", "Webhook"]},
        {"key": "agent", "icon": "bot", "title": "AI Agent",
         "text": "ตัดสินใจว่าคำถามต้องค้นฐานความรู้ ต้องใช้ข้อมูลรอบเดือนของผู้ใช้ หรือตอบได้ทันที",
         "tech": ["Python backend", "Agent logic"]},
        {"key": "query", "icon": "text-search", "title": "Query Processing",
         "text": "ทำความสะอาดและเรียบเรียงคำถามใหม่ให้เหมาะกับการค้นหา รองรับภาษาไทยและอังกฤษ",
         "tech": ["Query rewriting"]},
        {"key": "semantic", "icon": "scan-search", "title": "Semantic Search",
         "text": "แปลงคำถามเป็นเวกเตอร์ด้วย BGE-M3 แล้วค้นหาข้อความที่มีความหมายใกล้เคียงที่สุด",
         "tech": ["BGE-M3 embedding"]},
        {"key": "vectordb", "icon": "database", "title": "Vector Database",
         "text": "เก็บเวกเตอร์ของข้อความแต่ละช่วง (chunk) พร้อม metadata ของเอกสารต้นทาง",
         "tech": ["Vector database"]},
        {"key": "kb", "icon": "library", "title": "Knowledge Base",
         "text": "ข้อความจากแนวทางเวชปฏิบัติที่คัดเลือกแล้ว ใช้เป็นหลักฐานประกอบคำตอบ",
         "tech": ["WHO", "CDC", "Thai guidelines"]},
        {"key": "llm", "icon": "sparkles", "title": "LLM Generation",
         "text": "LLM สร้างคำตอบจากเนื้อหาที่ค้นได้เท่านั้น (Retrieval-Augmented Generation) พร้อมระบุแหล่งอ้างอิง",
         "tech": ["Large Language Model", "RAG prompt"]},
        {"key": "response", "icon": "message-square-text", "title": "AI Response",
         "text": "ส่งคำตอบที่อ่านง่ายพร้อมแหล่งอ้างอิงกลับไปยังผู้ใช้ในห้องแชต LINE",
         "tech": ["LINE reply message"]},
    ],
    # ส่วน Web Application (ข้อมูลประจำเดือน) ที่เปิดผ่าน LINE LIFF
    "webapp_flow": [
        {"icon": "smartphone", "title": "LINE LIFF web app", "text": "ผู้ใช้เปิดหน้าเว็บภายใน LINE"},
        {"icon": "calendar-heart", "title": "Cycle data input", "text": "บันทึกวันเริ่มประจำเดือนแต่ละรอบ"},
        {"icon": "server", "title": "Python backend", "text": "บันทึกข้อมูลและคำนวณรอบเดือน"},
        {"icon": "chart-line", "title": "Prediction results", "text": "รอบถัดไป วันตกไข่ และช่วงเจริญพันธุ์"},
    ],

    # ------------------------------------------------------------------
    # SECTION 6: Knowledge base
    # ------------------------------------------------------------------
    "kb_steps": [
        {"icon": "graduation-cap", "title": "Academic Sources", "text": "คัดเลือกแนวทางเวชปฏิบัติที่น่าเชื่อถือ"},
        {"icon": "file-text", "title": "PDF Documents", "text": "รวบรวมเอกสารต้นฉบับ"},
        {"icon": "scan-text", "title": "Text Extraction / OCR", "text": "ดึงข้อความ รวมถึงหน้าที่เป็นภาพสแกน"},
        {"icon": "scissors", "title": "Text Chunking", "text": "แบ่งข้อความเป็นช่วงสั้นที่มีความหมายครบ"},
        {"icon": "binary", "title": "BGE-M3 Embedding", "text": "แปลงแต่ละช่วงเป็นเวกเตอร์หลายภาษา"},
        {"icon": "database", "title": "Vector Database", "text": "จัดเก็บเวกเตอร์พร้อมที่มาของเอกสาร"},
        {"icon": "search", "title": "Semantic Search", "text": "ค้นหาตามความหมาย ไม่ใช่แค่คำตรงกัน"},
    ],
    "sources": [
        {"org": "WHO", "orgname": "World Health Organization", "year": "2022",
         "title": "Family Planning: A Global Handbook for Providers", "short": "Family Planning Handbook",
         "topic": "Contraception"},
        {"org": "WHO", "orgname": "World Health Organization", "year": "2025",
         "title": "Medical Eligibility Criteria for Contraceptive Use", "short": "Medical Eligibility Criteria",
         "topic": "Contraception"},
        {"org": "WHO", "orgname": "World Health Organization", "year": "2025",
         "title": "Selected Practice Recommendations for Contraceptive Use", "short": "Selected Practice Recommendations",
         "topic": "Contraception"},
        {"org": "CDC", "orgname": "U.S. Centers for Disease Control and Prevention", "year": "2021",
         "title": "Sexually Transmitted Infections Treatment Guidelines", "short": "STI Treatment Guidelines",
         "topic": "STI"},
        {"org": "TH", "orgname": "Thailand", "year": "2024",   # TODO ใส่ชื่อหน่วยงานผู้จัดทำ เช่น กรมควบคุมโรค
         "title": "Thai STI Guidelines", "short": "Thai STI Guidelines",
         "topic": "STI"},
    ],

    # ------------------------------------------------------------------
    # SECTION 7: Cycle dashboard (Demo data ไม่ใช่ข้อมูลผู้ใช้จริง)
    # ค่าเหล่านี้ JavaScript นำไปวาดปฏิทินสาธิต
    # ------------------------------------------------------------------
    "demo_cycle": {
        "lmp_days_ago": 12,      # วันเริ่มประจำเดือนล่าสุด = วันนี้ - 12 วัน (ให้ปฏิทินดูเป็นปัจจุบันเสมอ)
        "cycle_length": 28,      # ความยาวรอบเดือนเฉลี่ย (วัน)
        "period_length": 5,      # จำนวนวันที่มีประจำเดือน
        "scenarios": [26, 28, 30, 32],
    },
    "dashboard_disclaimer": (
        "Menstrual cycle and ovulation predictions are estimates and should not be used "
        "as a reliable method of contraception."
    ),

    # ------------------------------------------------------------------
    # SECTION 8: Technology stack
    # status:  "In use" | "In development" | "Planned" | "Proposed"
    # TODO ปรับสถานะให้ตรงกับความคืบหน้าจริงของโครงการ
    # ------------------------------------------------------------------
    "tech_groups": [
        {"name": "AI & Machine Learning", "icon": "brain-circuit", "items": [
            {"name": "Large Language Model", "status": "In development"},
            {"name": "Retrieval-Augmented Generation", "status": "In development"},
            {"name": "BGE-M3 Embedding", "status": "In development"},
            {"name": "Semantic Search", "status": "In development"},
        ]},
        {"name": "Backend", "icon": "server", "items": [
            {"name": "Python", "status": "In development"},
            {"name": "Flask", "status": "In development"},
        ]},
        {"name": "Frontend", "icon": "code-xml", "items": [
            {"name": "HTML", "status": "In development"},
            {"name": "CSS", "status": "In development"},
            {"name": "JavaScript", "status": "In development"},
        ]},
        {"name": "Integration", "icon": "plug-zap", "items": [
            {"name": "LINE Messaging API", "status": "In development"},
            {"name": "LINE LIFF", "status": "Planned"},
        ]},
        {"name": "Database", "icon": "hard-drive", "items": [
            {"name": "Vector Database", "status": "In development"},
            {"name": "User Data Storage", "status": "Planned"},
        ]},
    ],

    # ------------------------------------------------------------------
    # SECTION 9: Development process
    # status: None (ไม่แสดง) | "Completed" | "In progress" | "Upcoming"
    # TODO ใส่สถานะจริงของแต่ละขั้น
    # ------------------------------------------------------------------
    "timeline": [
        {"title": "Literature Review", "text": "ศึกษางานวิจัยและแนวทางเวชปฏิบัติ", "icon": "microscope", "status": None},
        {"title": "Knowledge Base Development", "text": "รวบรวมและจัดเตรียมฐานความรู้", "icon": "library", "status": None},
        {"title": "AI Agent Development", "text": "พัฒนา AI Agent และระบบ RAG", "icon": "bot", "status": None},
        {"title": "Web Application Development", "text": "พัฒนาระบบบันทึกและแสดงผลข้อมูลรอบเดือน", "icon": "layout-template", "status": None},
        {"title": "LINE Integration", "text": "เชื่อมต่อระบบผ่าน LINE", "icon": "plug-zap", "status": None},
        {"title": "System Evaluation", "text": "ทดสอบและประเมินคุณภาพระบบ", "icon": "circle-check", "status": None},
    ],

    # ------------------------------------------------------------------
    # SECTION 10: Evaluation framework
    # result: None = แสดง "Under evaluation"   (ห้ามใส่ตัวเลขที่ยังไม่ได้วัดจริง)
    # ------------------------------------------------------------------
    "evaluation": [
        {"key": "accuracy", "icon": "circle-check", "title": "AI Answer Accuracy", "target": "chat",
         "what": "ความถูกต้องของคำตอบเมื่อเทียบกับเนื้อหาในแนวทางเวชปฏิบัติที่ใช้เป็นฐานความรู้",
         "formula": None, "result": None},
        {"key": "expert", "icon": "stethoscope", "title": "Expert Validation", "target": "chat",
         "what": "ผู้เชี่ยวชาญด้านสุขภาพพิจารณาความถูกต้องและความเหมาะสมของคำตอบ",
         "formula": None, "result": None},
        {"key": "mae", "icon": "calendar-range", "title": "Menstrual Prediction Accuracy (MAE)", "target": "cycle",
         "what": "ค่าเฉลี่ยความคลาดเคลื่อน (หน่วยเป็นวัน) ระหว่างวันที่ทำนายกับวันเริ่มประจำเดือนจริง",
         "formula": "MAE = (1/n) Σ |ŷᵢ − yᵢ|", "result": None},
        {"key": "cv", "icon": "repeat-2", "title": "Repeatability (CV)", "target": "chat",
         "what": "ความสม่ำเสมอของผลลัพธ์เมื่อถามคำถามเดิมซ้ำหลายครั้ง วัดด้วยสัมประสิทธิ์การแปรผัน",
         "formula": "CV = (s / x̄) × 100%", "result": None},
        {"key": "ux", "icon": "smile", "title": "User Experience Evaluation", "target": "both",
         "what": "ความพึงพอใจและความง่ายในการใช้งานจากกลุ่มผู้ใช้เป้าหมาย",
         "formula": None, "result": None},
    ],

    # ------------------------------------------------------------------
    # SECTION 11: Gallery
    # วิธีเปลี่ยนรูป: วางไฟล์ภาพจริงใน static/images/memomate/gallery/
    # แล้วแก้ชื่อไฟล์ในช่อง "image" (เช่น "line-chatbot.png")  และตั้ง "placeholder": False
    # ------------------------------------------------------------------
    "gallery": [
        {"image": "line-chatbot.svg", "title": "LINE Chatbot Interface",
         "caption": "หน้าแชต Memomate ใน LINE", "placeholder": True},
        {"image": "conversation.svg", "title": "Chatbot Conversation",
         "caption": "ตัวอย่างบทสนทนาพร้อมแหล่งอ้างอิง", "placeholder": True},
        {"image": "dashboard.svg", "title": "Menstrual Cycle Dashboard",
         "caption": "หน้าบันทึกและติดตามรอบเดือนผ่าน LINE LIFF", "placeholder": True},
        {"image": "architecture.svg", "title": "System Architecture",
         "caption": "ภาพรวมสถาปัตยกรรมระบบ RAG", "placeholder": True},
        {"image": "knowledge-base.svg", "title": "Knowledge Base Workflow",
         "caption": "ขั้นตอนการสร้างฐานความรู้", "placeholder": True},
    ],

    # ------------------------------------------------------------------
    # SECTION 12: Developer (เฉพาะบริบทโครงการ ไม่ใช่ CV)
    # ------------------------------------------------------------------
    "developer": {
        "name": "Woraphon",   # TODO ใส่ชื่อ-นามสกุลเต็ม หรือเปลี่ยนเป็น None ถ้าไม่ต้องการแสดงชื่อ
        "affiliation": "Department of Statistics, Khon Kaen University",
        "facts": [
            {"label": "Project", "value": "Memomate", "icon": "heart-handshake"},
            {"label": "Research area", "value": "Conversational AI", "icon": "message-square-text"},
            {"label": "Application area", "value": "Reproductive Health", "icon": "stethoscope"},
            {"label": "Development focus", "value": "AI, RAG, Data Science", "icon": "brain-circuit"},
        ],
    },
}
