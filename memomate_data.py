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

    "nav": [
        {"id": "abstract", "label": "About"},
        {"id": "features", "label": "Features"},
        {"id": "workflow", "label": "Workflow"},
        {"id": "resources", "label": "Content"},
        {"id": "poster", "label": "Poster"},
        {"id": "team", "label": "Members"},
    ],

    # ------------------------------------------------------------------
    # How it works (แทนบทคัดย่อ)
    # ------------------------------------------------------------------
    "how_it_works": {
        "intro": "MemoMate เป็นแชตบอตบน LINE Official Account ที่ให้ความรู้ด้านการคุมกำเนิด โรคติดต่อทางเพศสัมพันธ์ และอนามัยการเจริญพันธุ์สำหรับวัยรุ่น พร้อมบันทึกรอบประจำเดือนและแจ้งเตือนการคุมกำเนิด ทุกข้อความที่ผู้ใช้ส่งมาจะผ่าน 6 ขั้นตอนนี้",
        "steps": [
            {"icon": "message-square", "title": "ผู้ใช้ส่งข้อความใน LINE",
             "text": "เพิ่มเพื่อนแล้วพิมพ์ถามเป็นภาษาไทยหรือแจ้งข้อมูลได้ทันที ไม่ต้องติดตั้งแอปเพิ่ม LINE Messaging API ส่งข้อความผ่าน Webhook เข้าสู่ระบบหลังบ้านที่จัดการลำดับงานด้วย n8n"},
            {"icon": "shield-plus", "title": "คัดกรองความเสี่ยง",
             "text": "ทุกข้อความถูกตรวจหาสัญญาณอันตราย เช่น เลือดออกมากผิดปกติ ปวดท้องน้อยรุนแรง หรือความคิดทำร้ายตนเอง หากพบ ระบบจะหยุดการสนทนาปกติ แนะนำให้พบแพทย์ทันที พร้อมสายด่วน"},
            {"icon": "bot", "title": "Retrieval Agent วิเคราะห์ความต้องการ",
             "text": "ตัวกลางเพียงตัวเดียวดึงประวัติจากหน่วยความจำ (3 ข้อความล่าสุด และข้อมูลผู้ใช้ เช่น วิธีคุมกำเนิดที่ใช้ และประวัติรอบเดือน) แล้วตัดสินใจว่าจะส่งงานให้เอเจนต์ใด"},
            {"icon": "layers", "title": "เอเจนต์เฉพาะทางทำงาน",
             "text": "คำถามความรู้: Knowledge Agent แปลงคำถามเป็นเวกเตอร์ด้วย BGE-M3 แล้วค้นเนื้อหาที่ใกล้เคียงที่สุดจากฐานความรู้ 14 แหล่งใน Supabase (pgvector) แจ้งวันมีประจำเดือน: Menstruation Agent บันทึกและทำนายรอบถัดไป ตั้งเวลาเตือนกินยา: Pills Reminder Agent บันทึกตารางและให้ n8n ส่งแจ้งเตือน"},
            {"icon": "sparkles", "title": "เรียบเรียงคำตอบพร้อมแหล่งอ้างอิง",
             "text": "Qwen3.6-27B ซึ่งทำงานบนเครื่องของผู้วิจัยผ่าน Ollama เรียบเรียงผลลัพธ์เป็นภาษาไทยที่เข้าใจง่ายพร้อมชื่อเอกสารอ้างอิง บทสนทนาจึงไม่ถูกส่งออกไปภายนอก หากไม่พบข้อมูลในฐานความรู้ ระบบจะไม่เดาคำตอบ แต่แนะนำให้ปรึกษาบุคลากรทางการแพทย์"},
            {"icon": "calendar-heart", "title": "ตอบกลับและติดตามผล",
             "text": "คำตอบถูกส่งกลับไปใน LINE และบันทึกบทสนทนาไว้เป็นบริบทในครั้งถัดไป ผู้ใช้ดูประวัติรอบประจำเดือนและการแจ้งเตือนได้ในหน้าปฏิทินจากเมนูบน LINE"},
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
        {"key": "agents", "tab": "System", "template": "partials/diagrams/agents.html",
         "caption": None},   # ไม่แสดงคำบรรยายใต้ภาพ
        {"key": "rag", "tab": "RAG", "template": "partials/diagrams/rag.html",
         "caption": None},   # ไม่แสดงคำบรรยายใต้ภาพ
        {"key": "kb", "tab": "Knowledge Base", "template": "partials/diagrams/kb.html",
         "caption": None},   # ไม่แสดงคำบรรยายใต้ภาพ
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
    # รูปภาพ: วางไฟล์รูปสี่เหลี่ยมจัตุรัส (เช่น 400x400 px) ไว้ที่ static/images/memomate/team/
    # ชื่อไฟล์ woraphon.jpg, chayda.  jpg, thanapong.jpg  (ถ้ายังไม่มีไฟล์ จะแสดงรูป placeholder ให้อัตโนมัติ)
    # CV: ใส่ลิงก์ในช่อง "cv" (เช่น "https://drive.google.com/...") แล้วกดที่รูปจะเปิด CV ในแท็บใหม่
    #     ถ้าเป็น None รูปจะกดไม่ได้
    # ------------------------------------------------------------------
    "team": [
        {"name": "วรพล พลตรี", "name_en": "Woraphon Pontri", "role": "ผู้วิจัย", "initials": "ว", "photo": "images/memomate/team/woraphon.jpg",
         "cv": "https://github.com/woraphonp-038-5"},   # ← ใส่ลิงก์ CV ตรงนี้
        {"name": "ชญาดา ภาษาเวทย์", "name_en": "Chayda Pasawet", "role": "ผู้วิจัย", "initials": "ช", "photo": "images/memomate/team/chayda.jpg",
         "cv": "https://github.com/BabimBeam"},   # ← ใส่ลิงก์ CV ตรงนี้
    ],
    "advisors": [
        {"name": "รศ.ดร.ธนพงศ์ อินทระ", "name_en": "Assoc. Prof. Dr. Thanapong Intharah", "role": "อาจารย์ที่ปรึกษาหลัก", "initials": "ธ", "photo": "images/memomate/team/thanapong.jpg",
         "cv": "https://vi-lab-th.github.io/"},   # ← ใส่ลิงก์ CV ตรงนี้
        # TODO เพิ่มอาจารย์ที่ปรึกษาร่วม (แพทย์เฉพาะทางสูติศาสตร์และนรีเวชวิทยา) ถ้าต้องการแสดงชื่อ
    ],

    # ------------------------------------------------------------------
    # Resources, poster
    # ------------------------------------------------------------------
    # ลิงก์เอกสารและโครงงาน: ใส่ลิงก์ในช่อง "url" แล้วการ์ดจะกดเปิดลิงก์ได้ทันที (เปิดในแท็บใหม่)
    # ถ้ายังเป็น None การ์ดจะแสดงป้าย "รอเพิ่มลิงก์" และกดไม่ได้
    "resources": [
        {"icon": "file-text", "title": "Report", "text": "เอกสารเค้าโครงโครงงาน",
         "url": "https://drive.google.com/file/d/1C3Ut7qs8phb5tJqAWZx1oV3QN35_eGN3/view?usp=sharing",   # ← ใส่ลิงก์ตรงนี้ เช่น "https://drive.google.com/..."
         "action": "เปิดเอกสาร"},
        {"icon": "message-square", "title": "MemoMate บน LINE", "text": "เพิ่มเพื่อนและทดลองถามคำถาม",
         "url": "https://drive.google.com/file/d/13PYVqCTiBaV3WvElgAvmZd_Id7JfoFOx/view?usp=sharing",   # ← ใส่ลิงก์ตรงนี้ เช่น "https://lin.ee/..."
         "action": "เพิ่มเพื่อนใน LINE"},
        {"icon": "code-xml", "title": "Source code", "text": "MemoMate บน GitHub",
         "url": "https://github.com/BabimBeam/Chatbot_Contraception",   # ← ใส่ลิงก์ตรงนี้ เช่น "https://github.com/..."
         "action": "ดูบน GitHub"},
    ],
    # โปสเตอร์: "image" = รูปที่แสดงบนหน้าเว็บ (ใน static/), "url" = ลิงก์ไฟล์เต็มที่เปิดเมื่อกดรูปหรือปุ่ม
    "poster": {"url": "https://drive.google.com/file/d/1th-I2wpULox8nv1w0AjlFavDrtcPX2hL/view?usp=sharing",
               "image": "images/memomate/poster.jpg", "event": None},
    "hotlines": [["1669", "การแพทย์ฉุกเฉิน"], ["1663", "ปรึกษาเรื่องเอดส์และท้องไม่พร้อม"], ["1300", "ศูนย์ช่วยเหลือสังคม"], ["1323", "สุขภาพจิต"]],
}
