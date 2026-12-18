# myfirstflask – Project Memomate page

Flask application for the AI Prototype course, with the project page for
**Memomate: A Conversational AI Counselor for Contraception and STI Prevention**.

| Route | Page |
|---|---|
| `/` | Hello World |
| `/aiprototype` | AI Prototype heading |
| **`/ChatbotContraception`** | **Project Memomate page** |

## 1. Install and run

Requires Python 3.9 or newer.

```bash
cd myflask
python -m venv venv
venv\Scripts\activate          # Windows   (macOS/Linux: source venv/bin/activate)
pip install flask
python myfirtflask.py
```

Open <http://localhost:5002/ChatbotContraception>

## 2. Page structure

Content follows **Form1 แบบรายงานเค้าโครงโครงงาน V8** (SC 664 774, ปีการศึกษา 2569).

1. **Title block:** English project title with the Thai title below
2. **MemoMate ทำงานอย่างไร:** the whole project explained in 6 steps, beside the sample LINE chat
3. **ความสามารถ 5 ด้าน:** knowledge Q&A (RAG), cycle tracking, reminders, memory, emergency detection with hotlines
4. **สถาปัตยกรรม:** 3 figures in tabs (multi-agent, RAG, knowledge base), the 14 knowledge sources, technology
5. **เอกสารและลิงก์** (square cards; put links in `resources` → `url`)
6. **โปสเตอร์**
7. **ทีมผู้วิจัย** (bottom of the page, centered)

## 3. Files

```
myflask/
├── myfirtflask.py                     route /ChatbotContraception
├── memomate_data.py                   ALL page content: edit here
├── templates/
│   ├── base.html                      shared layout (Jinja2 inheritance)
│   ├── ChatbotContraception.html      the page
│   └── partials/
│       ├── macros.html                icon() and status_badge() macros
│       └── diagrams/                  3 diagrams (inline SVG)
└── static/
    ├── css/style.css                  design tokens, reset, buttons
    ├── css/memomate.css               page styles, grouped by section
    ├── js/memomate.js                 interactions (Vanilla JS)
    └── images/memomate/               logo.svg, icons.svg (Lucide sprite),
                                       figures/ (Figure 3)
```

## 4. Filling in your real information

Everything is in **`memomate_data.py`**. Empty fields (`None`) show a neat "to be added" state, so the page never shows a fake link.

| What | Where in `memomate_data.py` | Example |
|---|---|---|
| Documentation / app / GitHub links | `resources` → `"url"` | `"url": "https://github.com/..."` |
| Researchers, advisors | `team`, `advisors` | add a dict per person |
| Team photos | put square images in `static/images/memomate/team/` | `woraphon.jpg`, `chayda.png`, `thanapong.png` (a placeholder shows until the file exists) |
| Poster | `poster` → `url`, `image`, `event` | `"image": "images/memomate/poster.jpg"` |

Put images (poster, team photos) inside `static/` and use the path after `static/`.

## 5. Interactive features

Sticky navigation with active section, mobile menu, sample chat that plays once on load, "how it works" steps that expand one at a time, ripple and hover animations on everything clickable,
workflow figure tabs (arrow keys work), lightbox for diagrams and the poster (Esc closes),
scroll reveal and back-to-top. Animations are turned off when the system's *Reduce motion* setting is on.
