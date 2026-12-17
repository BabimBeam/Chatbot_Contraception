# -*- coding: utf-8 -*-
"""
เนื้อหาของหน้า Project Memomate  (/ChatbotContraception)
โครงสร้างแบบหน้าโครงการวิชาการ: Title → Abstract → Resources → Team → Workflow
→ Poster → Presentation → Achievements → Footer

แก้ไขเนื้อหาทั้งหมดได้ที่ไฟล์นี้ที่เดียว
- ช่องที่เป็น None จะแสดงเป็นสถานะ "To be added" อย่างเรียบร้อย (ไม่มีลิงก์ปลอม)
- ช่องที่มี  # TODO  คือข้อมูลที่ควรใส่/ตรวจสอบเป็นข้อมูลจริง
- ห้ามใส่รางวัล ผลงาน หรือผลการทดลองที่ยังไม่เกิดขึ้นจริง
"""

MEMOMATE = {
    # ------------------------------------------------------------------
    # Title block
    # ------------------------------------------------------------------
    "brand": "Memomate",
    "project_label": "Project Memomate",
    "title": "Memomate: A Conversational AI Counselor for Contraception and STI Prevention",
    "subtitle": "Accessible, evidence-based reproductive health information through a LINE chatbot "
                "powered by Retrieval-Augmented Generation.",
    "year": "2026",
    "affiliation": "Department of Statistics, Faculty of Science, Khon Kaen University",   # TODO ตรวจสอบชื่อคณะ

    # ปุ่มลิงก์ใต้ชื่อโครงการ  (url = None → แสดงเป็นป้าย "soon" แบบกดไม่ได้)
    # section = ลิงก์ไปยังส่วนในหน้าเดียวกัน
    "links": [
        {"label": "Documentation", "icon": "file-text", "url": None},        # TODO ลิงก์ Google Drive เอกสารโครงการ
        {"label": "AI Assistant", "icon": "message-square", "url": None},     # TODO ลิงก์ LINE OA หรือเว็บแอป
        {"label": "Source code", "icon": "code-xml", "url": None},            # TODO ลิงก์ GitHub
        {"label": "Poster", "icon": "file-image", "section": "poster"},
        {"label": "Presentation", "icon": "circle-play", "section": "presentation"},
    ],

    # เมนูนำทาง (id ต้องตรงกับ section)
    "nav": [
        {"id": "abstract", "label": "Abstract"},
        {"id": "resources", "label": "Resources"},
        {"id": "team", "label": "Team"},
        {"id": "workflow", "label": "Workflow"},
        {"id": "poster", "label": "Poster"},
        {"id": "presentation", "label": "Presentation"},
        {"id": "achievements", "label": "Achievements"},
    ],

    # ------------------------------------------------------------------
    # Abstract (มีทั้งภาษาอังกฤษและภาษาไทย สลับได้บนหน้าเว็บ)
    # ------------------------------------------------------------------
    "abstract": {
        "en": [
            "Reliable information about contraception and sexually transmitted infections (STIs) is often hard to reach "
            "when people need it most, and many hesitate to ask a health worker about such personal topics. "
            "Memomate is a conversational AI platform that aims to close this gap by answering questions about "
            "contraception, reproductive health and STI prevention in plain language, at any time, inside the LINE "
            "messaging app that people already use every day.",
            "The system is built on Retrieval-Augmented Generation (RAG). Clinical guidelines from the World Health "
            "Organization, the U.S. Centers for Disease Control and Prevention and Thai national guidance are extracted, "
            "divided into passages and embedded with the multilingual BGE-M3 model in a vector database. For each "
            "question, an AI agent retrieves the most relevant passages through semantic search, and a large language "
            "model writes an answer grounded in those passages, with its sources cited.",
            "Alongside the chatbot, a web application opened through LINE LIFF lets users record their menstrual cycle and "
            "see estimates of their next period, ovulation and fertile window. This context also allows the assistant to "
            "give more personalized information. The platform will be evaluated for answer accuracy, expert validation, "
            "prediction error (MAE), repeatability (CV) and user experience.",
        ],
        "th": [
            "Memomate เป็นแพลตฟอร์มปัญญาประดิษฐ์เชิงสนทนาที่พัฒนาขึ้นเพื่อให้ความรู้และส่งเสริมการคุมกำเนิด "
            "รวมถึงการลดความเสี่ยงจากโรคติดต่อทางเพศสัมพันธ์ ผู้ใช้สามารถถามคำถามได้ทุกเวลาผ่านแอปพลิเคชัน LINE "
            "ที่ใช้อยู่ในชีวิตประจำวัน โดยไม่ต้องเขินอายที่จะถามเรื่องส่วนตัว",
            "ระบบประยุกต์ใช้เทคโนโลยี Conversational AI และ Retrieval-Augmented Generation (RAG) "
            "โดยนำแนวทางเวชปฏิบัติขององค์การอนามัยโลก (WHO) ศูนย์ควบคุมและป้องกันโรคสหรัฐอเมริกา (CDC) "
            "และแนวทางของประเทศไทย มาสกัดข้อความ แบ่งเป็นช่วง และแปลงเป็นเวกเตอร์ด้วยแบบจำลอง BGE-M3 "
            "เมื่อผู้ใช้ถามคำถาม AI Agent จะค้นหาเนื้อหาที่เกี่ยวข้องด้วย Semantic Search แล้วให้แบบจำลองภาษาขนาดใหญ่ (LLM) "
            "สร้างคำตอบจากเนื้อหาดังกล่าวพร้อมระบุแหล่งอ้างอิง เพื่อให้ผู้ใช้เข้าถึงข้อมูลสุขภาพทางเพศที่ถูกต้องและน่าเชื่อถือ",
            "นอกจากนี้ยังมีเว็บแอปพลิเคชันผ่าน LINE LIFF สำหรับบันทึกข้อมูลประจำเดือน และแสดงการประมาณรอบเดือนถัดไป "
            "วันตกไข่ และช่วงเจริญพันธุ์ ระบบจะได้รับการประเมินด้านความถูกต้องของคำตอบ การตรวจสอบโดยผู้เชี่ยวชาญ "
            "ความคลาดเคลื่อนของการทำนาย (MAE) ความสม่ำเสมอของผลลัพธ์ (CV) และประสบการณ์ผู้ใช้",
        ],
    },
    "keywords": [
        "Conversational AI", "Retrieval-Augmented Generation", "Large Language Model", "BGE-M3",
        "Contraception", "STI Prevention", "Reproductive Health", "LINE Chatbot",
    ],
    "highlights": [
        {"icon": "message-circle-heart", "title": "Contraception counseling", "text": "Answers on choosing and using contraceptive methods."},
        {"icon": "shield-plus", "title": "STI prevention", "text": "Information on sexually transmitted infections and how to prevent them."},
        {"icon": "book-open-text", "title": "Guideline-grounded", "text": "Every answer is built from cited WHO, CDC and Thai guidelines."},
        {"icon": "calendar-heart", "title": "Cycle tracking", "text": "Record periods and see estimated ovulation and fertile window."},
    ],

    # ------------------------------------------------------------------
    # Resources (Main content)
    # ------------------------------------------------------------------
    "resources": [
        {"icon": "file-text", "title": "Project documentation",
         "text": "Full report covering background, system design, knowledge base and evaluation plan.",
         "url": None, "action": "Open document"},                  # TODO
        {"icon": "message-square", "title": "Memomate AI assistant",
         "text": "Chat with Memomate on LINE and open the cycle-tracking web app.",
         "url": None, "action": "Open assistant"},                 # TODO
        {"icon": "code-xml", "title": "Source code",
         "text": "Python backend, RAG pipeline and LIFF web application.",
         "url": None, "action": "View on GitHub"},                 # TODO
    ],

    # ------------------------------------------------------------------
    # Team members
    # initials ใช้แสดงแทนรูป ;  photo = "images/memomate/team/xxx.jpg" ถ้ามีรูป
    # ------------------------------------------------------------------
    "team": [
        {"name": "Woraphon", "role": "Developer", "initials": "W",   # TODO ชื่อ-นามสกุลเต็ม
         "detail": "Department of Statistics, Khon Kaen University", "url": None, "url_label": None, "photo": None},
        # TODO เพิ่มสมาชิกและอาจารย์ที่ปรึกษา เช่น
        # {"name": "...", "role": "Project Advisor", "initials": "..", "detail": "...", "url": "https://...", "url_label": "Lab website", "photo": None},
    ],

    # ------------------------------------------------------------------
    # Workflow figures (แผนภาพวาดเป็น SVG อยู่ใน templates/partials/diagrams/)
    # ------------------------------------------------------------------
    "workflow": [
        {"key": "overview", "tab": "System overview", "template": "partials/diagrams/overview.html",
         "caption": "Figure 1. System overview. Users talk to Memomate in LINE. The Python backend routes each message "
                    "through an AI agent, which uses the RAG pipeline for health questions and the cycle service for "
                    "period data recorded in the LIFF web app."},
        {"key": "rag", "tab": "RAG answer pipeline", "template": "partials/diagrams/rag.html",
         "caption": "Figure 2. Answer generation. The question is rewritten for search, embedded with BGE-M3 and matched "
                    "against guideline passages in the vector database. The top passages and the question are given to "
                    "the LLM, which writes an answer that cites its sources."},
        {"key": "kb", "tab": "Knowledge base", "template": "partials/diagrams/kb.html",
         "caption": "Figure 3. Knowledge base construction. Guideline PDFs are converted to text (with OCR for scanned "
                    "pages), split into passages, embedded and stored with their source and page for citation."},
        {"key": "cycle", "tab": "Cycle tracking", "template": "partials/diagrams/cycle.html",
         "caption": "Figure 4. Cycle tracking web app. Period start dates recorded in LINE LIFF are stored by the backend, "
                    "which estimates the next period, ovulation day and fertile window. Estimates are not a method of "
                    "contraception."},
    ],
    "sources": [
        {"org": "WHO", "title": "Family Planning: A Global Handbook for Providers", "year": "2022"},
        {"org": "WHO", "title": "Medical Eligibility Criteria for Contraceptive Use", "year": "2025"},
        {"org": "WHO", "title": "Selected Practice Recommendations for Contraceptive Use", "year": "2025"},
        {"org": "CDC", "title": "Sexually Transmitted Infections Treatment Guidelines", "year": "2021"},
        {"org": "Thailand", "title": "Thai STI Guidelines", "year": "2024"},   # TODO ใส่ชื่อหน่วยงานผู้จัดทำ
    ],

    # ------------------------------------------------------------------
    # Poster
    # ------------------------------------------------------------------
    "poster": {
        "url": None,          # TODO ลิงก์ไฟล์ PDF โปสเตอร์ (หรือ "pdf/memomate-poster.pdf" ใน static)
        "image": None,        # TODO รูปตัวอย่างโปสเตอร์ใน static เช่น "images/memomate/poster.jpg"
        "event": None,        # TODO ชื่องานที่นำเสนอ
    },

    # ------------------------------------------------------------------
    # Presentation video (YouTube)
    # ------------------------------------------------------------------
    "video": {
        "youtube_id": None,   # TODO ใส่ ID วิดีโอ เช่น ลิงก์ https://youtu.be/abc123XYZ → "abc123XYZ"
        "caption": None,      # TODO คำอธิบายวิดีโอ
    },

    # ------------------------------------------------------------------
    # Activities & Achievements  (ใส่เฉพาะผลงานที่เกิดขึ้นจริง)
    # image = รูปเกียรติบัตรใน static ; url = ลิงก์ไฟล์เต็ม (ถ้ามี)
    # ------------------------------------------------------------------
    "achievements": [
        # {"title": "...", "event": "...", "year": "2026", "image": "images/memomate/awards/xxx.jpg", "url": None},
    ],

    "contact_email": None,    # TODO
}
