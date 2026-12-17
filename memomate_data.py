# -*- coding: utf-8 -*-
"""
เนื้อหาของหน้าโครงงาน MemoMate  (/ChatbotContraception)
ที่มา: Form1 แบบรายงานเค้าโครงโครงงาน V8  (SC 664 774 ปีการศึกษา 2569)

แก้ไขเนื้อหาได้ที่ไฟล์นี้ที่เดียว
- ช่องที่เป็น None จะแสดงเป็นสถานะ "รอเพิ่ม" อย่างเรียบร้อย (ไม่มีลิงก์ปลอม)
- ช่องที่มี  # TODO  คือข้อมูลที่ยังไม่มีในเค้าโครง
"""

MEMOMATE = {
    # ------------------------------------------------------------------
    # Title block
    # ------------------------------------------------------------------
    "brand": "MemoMate",
    "title_th": "แพลตฟอร์มปัญญาประดิษฐ์เชิงสนทนาเพื่อให้ความรู้ ส่งเสริมการคุมกำเนิด และลดการแพร่เชื้อโรคติดต่อทางเพศสัมพันธ์สำหรับวัยรุ่น",
    "title_en": "A Conversational AI Agent for Birth Control Education and Promotion to Reduce the Transmission of "
                "Sexually Transmitted Diseases (STDs) among Teenagers",
    "course": "SC 664 774 โครงงานทางสารสนเทศสถิติและวิทยาการข้อมูล 1",
    "academic_year": "ปีการศึกษา 2569",
    "affiliation": "Khon Kaen University",
    "year": "2026",

    # ปุ่มลิงก์ใต้ชื่อโครงงาน  (url = None → ป้าย "เร็ว ๆ นี้" กดไม่ได้ ; section = ไปยังส่วนในหน้า)
    "nav": [
        {"id": "abstract", "label": "บทคัดย่อ"},
        {"id": "features", "label": "ความสามารถ"},
        {"id": "resources", "label": "เอกสาร"},
        {"id": "workflow", "label": "สถาปัตยกรรม"},
        {"id": "poster", "label": "โปสเตอร์"},
        {"id": "team", "label": "ทีมผู้วิจัย"},
    ],

    # ------------------------------------------------------------------
    # Abstract
    # ------------------------------------------------------------------
    "abstract": {
        "th": [
            "MemoMate เป็นแชตบอตบน LINE Official Account ที่ให้ความรู้ด้านการคุมกำเนิด โรคติดต่อทางเพศสัมพันธ์ "
            "และอนามัยการเจริญพันธุ์สำหรับวัยรุ่น ผู้ใช้เพิ่มเพื่อนแล้วพิมพ์คำถามเป็นภาษาไทยได้ทันทีโดยไม่ต้องติดตั้งแอปเพิ่ม "
            "นอกจากตอบคำถาม ระบบยังบันทึกรอบประจำเดือน ทำนายรอบถัดไป และแจ้งเตือนการคุมกำเนิดได้",
            "เมื่อผู้ใช้ส่งข้อความ LINE Messaging API จะส่งข้อความผ่าน Webhook เข้าสู่ระบบหลังบ้านที่จัดการลำดับงานด้วย n8n "
            "ทุกข้อความถูกตรวจหาสัญญาณอันตรายก่อน จากนั้น Retrieval Agent ซึ่งเป็นตัวกลางเพียงตัวเดียว จะดึงประวัติจากหน่วยความจำ "
            "(3 ข้อความล่าสุด และข้อมูลผู้ใช้ เช่น วิธีคุมกำเนิดที่ใช้ และประวัติรอบเดือน) มาวิเคราะห์ว่าผู้ใช้ต้องการอะไร แล้วส่งต่อให้เอเจนต์เฉพาะทาง "
            "คำถามความรู้ส่งให้ Knowledge Agent ซึ่งแปลงคำถามเป็นเวกเตอร์ด้วย BGE-M3 แล้วค้นหาเนื้อหาที่ใกล้เคียงที่สุดจากฐานความรู้ 14 แหล่ง "
            "ของ WHO, CDC, NHS และกรมควบคุมโรค ที่เก็บใน Supabase (pgvector) การแจ้งวันมีประจำเดือนส่งให้ Menstruation Agent "
            "บันทึกและทำนายรอบถัดไปด้วยโมเดล Random Forest และการตั้งเวลาเตือนกินยาส่งให้ Pills Reminder Agent",
            "ผลลัพธ์จากเอเจนต์จะกลับมาที่ Retrieval Agent แล้วโมเดลภาษา Qwen3.6-27B เรียบเรียงเป็นคำตอบภาษาไทยที่เข้าใจง่าย "
            "พร้อมระบุชื่อเอกสารอ้างอิง ก่อนส่งกลับไปยังผู้ใช้ใน LINE โมเดลภาษาทำงานบนเครื่องของผู้วิจัยผ่าน Ollama "
            "บทสนทนาด้านสุขภาพทางเพศจึงไม่ถูกส่งไปยังผู้ให้บริการภายนอก หากไม่พบข้อมูลในฐานความรู้ ระบบจะไม่เดาคำตอบ "
            "แต่แนะนำให้ปรึกษาบุคลากรทางการแพทย์ ส่วนข้อมูลรอบประจำเดือนและการแจ้งเตือนดูย้อนหลังได้ในหน้าปฏิทินจากเมนูบน LINE",
        ],
        "en": [
            "MemoMate is a chatbot on a LINE Official Account that teaches teenagers about contraception, sexually transmitted "
            "diseases and reproductive health. Users add it as a friend and type questions in Thai straight away, with no extra app "
            "to install. Besides answering questions, it records menstrual cycles, predicts the next period and sends contraception reminders.",
            "When a user sends a message, the LINE Messaging API forwards it by webhook to a back end whose workflows run in n8n. "
            "Every message is first checked for danger signs. A single Retrieval Agent then loads the conversation memory (the last "
            "3 messages plus stored user data such as the contraceptive method in use and past cycles), works out what the user "
            "wants and routes the message to a specialist agent. Knowledge questions go to the Knowledge Agent, which embeds the "
            "question with BGE-M3 and searches 14 WHO, CDC, NHS and Thai Department of Disease Control sources stored in Supabase "
            "(pgvector). Period dates go to the Menstruation Agent, which records them and predicts the next cycle with a Random "
            "Forest model. Pill-reminder requests go to the Pills Reminder Agent.",
            "Results return to the Retrieval Agent, and the Qwen3.6-27B language model writes a plain Thai answer that names its "
            "sources before it is sent back in LINE. The language model runs on the researchers' own machine through Ollama, so "
            "sexual-health conversations are not sent to outside providers. When the knowledge base has nothing relevant, the "
            "chatbot does not guess; it suggests seeing a health professional. Cycle history and reminders can be viewed in a "
            "calendar page opened from the LINE menu.",
        ],
    },
    # ------------------------------------------------------------------
    # Capabilities (5)
    # ------------------------------------------------------------------
    "capabilities": [
        {"icon": "message-circle-heart", "title": "ตอบคำถามความรู้", "tag": "RAG",
         "text": "ค้นหาเนื้อหาที่ใกล้เคียงที่สุด k อันดับจากฐานความรู้ แล้วให้ LLM ตอบเป็นภาษาไทยพร้อมระบุชื่อเอกสารอ้างอิง หากไม่พบข้อมูลจะไม่เดาคำตอบ แต่แนะนำให้ปรึกษาบุคลากรทางการแพทย์"},
        {"icon": "calendar-heart", "title": "บันทึกและทำนายรอบประจำเดือน", "tag": "Menstruation Agent",
         "text": "บันทึกวันเริ่มและวันสุดท้ายของประจำเดือนผ่านแชตหรือเมนู LINE แล้วทำนายรอบถัดไปพร้อมช่วงที่เป็นไปได้และระดับความเชื่อมั่น ดูย้อนหลังได้ในหน้าปฏิทิน"},
        {"icon": "clock-3", "title": "แจ้งเตือนการคุมกำเนิด", "tag": "Pills Reminder Agent",
         "text": "เตือนกินยาเม็ดคุมกำเนิดรายวัน วันเปลี่ยนแผ่นแปะหรือนัดฉีดยา และช่วงเจริญพันธุ์ มีปุ่มยืนยันการกินยา เตือนซ้ำถ้าไม่ยืนยันใน 15 นาที และแจ้งเมื่อยาใกล้หมดแผง"},
        {"icon": "brain-circuit", "title": "จดจำบริบทการสนทนา", "tag": "Memory",
         "text": "หน่วยความจำระยะสั้นดึง 3 ข้อความล่าสุด และหน่วยความจำระยะยาวดึงข้อมูลผู้ใช้ เช่น อายุ วิธีคุมกำเนิดที่ใช้ และประวัติรอบเดือน จึงไม่ต้องถามข้อมูลเดิมซ้ำ"},
        {"icon": "shield-plus", "title": "ตรวจจับภาวะฉุกเฉินและส่งต่อ", "tag": "Safety",
         "text": "ทุกข้อความถูกตรวจหาสัญญาณอันตราย เช่น เลือดออกมากผิดปกติ ปวดท้องน้อยรุนแรง หรือความคิดทำร้ายตนเอง หากพบจะแนะนำให้พบแพทย์ทันที พร้อมสายด่วน 1669, 1663, 1300 และ 1323"},
    ],

    # ------------------------------------------------------------------
    # Workflow figures (SVG ใน templates/partials/diagrams/ หรือรูปใน static)
    # ------------------------------------------------------------------
    "workflow": [
        {"key": "agents", "tab": "Multi-Agent", "template": "partials/diagrams/agents.html",
         "caption": "ภาพที่ 1 สถาปัตยกรรมหลายเอเจนต์ ข้อความจาก LINE ผ่านการตรวจสัญญาณอันตรายก่อน แล้ว Retrieval Agent ซึ่งเป็นตัวกลางเพียงตัวเดียว "
                    "ดึงประวัติจากหน่วยความจำและส่งต่อให้เอเจนต์เฉพาะทาง เอเจนต์เฉพาะทางไม่สื่อสารกันเอง ผลลัพธ์กลับมาที่ตัวกลางให้ LLM เรียบเรียงเป็นคำตอบภาษาไทย"},
        {"key": "figure3", "tab": "ภาพจากเค้าโครง", "image": "images/memomate/figures/system-architecture.png",
         "caption": "ภาพที่ 2 สถาปัตยกรรมของระบบ (ภาพที่ 3 ในเค้าโครงโครงงาน) แบ่งเป็นส่วน Passive สำหรับตอบคำถามจากฐานความรู้ และส่วน Active สำหรับบันทึกรอบเดือนและแจ้งเตือน"},
        {"key": "rag", "tab": "RAG", "template": "partials/diagrams/rag.html",
         "caption": "ภาพที่ 3 การตอบคำถามความรู้ด้วย RAG คำถามแปลงเป็นเวกเตอร์ด้วย BGE-M3 ค้นหาด้วยค่าความคล้ายคลึงโคไซน์ใน Supabase (pgvector) "
                    "แล้วส่งเนื้อหา k อันดับแรก คำสั่งระบบ และประวัติสนทนาให้ Qwen3.6-27B สร้างคำตอบพร้อมแหล่งอ้างอิง"},
        {"key": "kb", "tab": "ฐานความรู้", "template": "partials/diagrams/kb.html",
         "caption": "ภาพที่ 4 การสร้างฐานความรู้ เอกสาร PDF ถอดความด้วย pdf2docx และ pdfplumber หรือ Tesseract OCR สำหรับเอกสารสแกน "
                    "หน้าเว็บ NHS และ WHO คัดลอกเนื้อหาโดยตรง จากนั้นแบ่งเป็นส่วนย่อย แปลงเป็นเวกเตอร์ และจัดเก็บพร้อมแหล่งที่มา"},
        {"key": "cycle", "tab": "โมเดลรอบเดือน", "template": "partials/diagrams/cycle.html",
         "caption": "ภาพที่ 5 การพัฒนาโมเดลทำนายรอบประจำเดือนตามแนวทาง TRIPOD+AI ทำความสะอาดข้อมูล FedCycle สร้างตัวแปรนำเข้า 15 ตัวจากรอบก่อนหน้าเท่านั้น "
                    "ปรับพารามิเตอร์ด้วย Grid Search 120 ชุดบน GroupKFold แล้วเปรียบเทียบกับการนับ 28 วัน"},
        {"key": "crispdm", "tab": "CRISP-DM", "template": "partials/diagrams/crispdm.html",
         "caption": "ภาพที่ 6 ขั้นตอนการดำเนินการวิจัยตามกระบวนการมาตรฐาน CRISP-DM 6 ขั้นตอน (Shearer, 2000)"},
    ],
    "tech": [
        {"group": "AI models", "icon": "sparkles", "items": [
            {"name": "Qwen3.6-27B", "note": "LLM แบบ open-weight ติดตั้งบนเครื่องผ่าน Ollama"},
            {"name": "BGE-M3", "note": "Embedding 1,024 มิติ รองรับ 100+ ภาษา"},
            {"name": "Random Forest", "note": "ทำนายวันเริ่มต้นรอบประจำเดือนถัดไป"}]},
        {"group": "Data & workflow", "icon": "database", "items": [
            {"name": "Supabase + pgvector", "note": "ฐานข้อมูลเวกเตอร์และข้อมูลผู้ใช้"},
            {"name": "n8n", "note": "จัดการลำดับงานและแจ้งเตือนอัตโนมัติ"}]},
        {"group": "Integration", "icon": "plug-zap", "items": [
            {"name": "LINE Messaging API", "note": "รับส่งข้อความผ่าน Webhook"},
            {"name": "LINE Developers", "note": "บัญชีทางการและ Chat Interface"}]},
        {"group": "Development", "icon": "code-xml", "items": [
            {"name": "Python", "note": "พัฒนา RAG, Agent และโมเดล"},
            {"name": "Google Colab", "note": "ถอดความเอกสารและฝึกโมเดล"},
            {"name": "VS Code, Figma", "note": "เขียนโค้ดและออกแบบ UI"}]},
    ],

    # ------------------------------------------------------------------
    # Knowledge base (ตารางที่ 6)
    # ------------------------------------------------------------------
    "sources": [
        {"no": 1, "title": "Family Planning: A Global Handbook for Providers (2022)", "org": "WHO", "domain": "contraception", "format": "PDF"},
        {"no": 2, "title": "Medical Eligibility Criteria for Contraceptive Use, 6th ed. (2025)", "org": "WHO", "domain": "contraception", "format": "PDF"},
        {"no": 3, "title": "Selected Practice Recommendations for Contraceptive Use, 4th ed. (2025)", "org": "WHO", "domain": "contraception", "format": "PDF"},
        {"no": 4, "title": "Sexually Transmitted Infections Treatment Guidelines (2021)", "org": "CDC", "domain": "std", "format": "PDF"},
        {"no": 5, "title": "แนวทางการดูแลรักษาโรคติดต่อทางเพศสัมพันธ์ (2567)", "org": "กรมควบคุมโรค", "domain": "std", "format": "PDF"},
        {"no": 6, "title": "Polycystic ovary syndrome", "org": "WHO", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 7, "title": "Period problems", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 8, "title": "Irregular periods", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 9, "title": "Heavy periods", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 10, "title": "Missed or late periods", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 11, "title": "Period pain", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 12, "title": "PMS (premenstrual syndrome)", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 13, "title": "Endometriosis", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
        {"no": 14, "title": "Ovulation pain", "org": "NHS", "domain": "cycle", "format": "เว็บไซต์"},
    ],

    # ------------------------------------------------------------------
    # Team
    # ------------------------------------------------------------------
    "team": [
        {"name": "วรพล พลตรี", "name_en": "Woraphon Pontri", "role": "ผู้วิจัย", "initials": "ว", "photo": None},
        {"name": "ชญาดา ภาษาเวทย์", "name_en": "Chayda Pasawet", "role": "ผู้วิจัย", "initials": "ช", "photo": None},
    ],
    "advisors": [
        {"name": "รศ.ดร.ธนพงศ์ อินทระ", "name_en": "Assoc. Prof. Dr. Thanapong Intharah", "role": "อาจารย์ที่ปรึกษาหลัก", "initials": "ธ", "photo": None},
        # TODO เพิ่มอาจารย์ที่ปรึกษาร่วม (แพทย์เฉพาะทางสูติศาสตร์และนรีเวชวิทยา) ถ้าต้องการแสดงชื่อ
    ],

    # ------------------------------------------------------------------
    # Resources, poster
    # ------------------------------------------------------------------
    "resources": [
        {"icon": "file-text", "title": "เอกสารเค้าโครงโครงงาน", "text": "Form1 แบบรายงานเค้าโครงโครงงาน ฉบับเต็ม", "url": None, "action": "เปิดเอกสาร"},
        {"icon": "message-square", "title": "MemoMate บน LINE", "text": "เพิ่มเพื่อนและทดลองถามคำถาม", "url": None, "action": "เปิด LINE"},
        {"icon": "code-xml", "title": "Source code", "text": "n8n workflows, RAG และโมเดลทำนายรอบเดือน", "url": None, "action": "ดูบน GitHub"},
    ],
    "poster": {"url": None, "image": None, "event": None},        # TODO
    "hotlines": [["1669", "การแพทย์ฉุกเฉิน"], ["1663", "ปรึกษาเรื่องเอดส์และท้องไม่พร้อม"], ["1300", "ศูนย์ช่วยเหลือสังคม"], ["1323", "สุขภาพจิต"]],
}
