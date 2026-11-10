# 📄 Django Resume Builder

A modern, full-featured web-based resume builder built with Django. Create, customize, live-preview, and export beautiful professional resumes with multiple templates, dynamic formsets, custom accent colors, and print-ready PDF export.

---

## ✨ Key Features & Improvements

- **6 Distinct Resume Templates**:
  - **Classic (t1)** – Elegant serif typography, traditional centered header, dignified corporate style.
  - **Modern (t2)** – Contemporary tech layout, stylish badges, accent borders, clean sans-serif typography.
  - **Minimal (t3)** – Minimalist Scandinavian layout, delicate hairline dividers, airy whitespace.
  - **Dark Executive (t4)** – Sleek dark slate aesthetic with glowing accents and high-contrast typography.
  - **Creative Timeline (t5)** – Left-hand continuous career timeline with visual node markers and colored banner.
  - **Professional Split (t6)** – Modern two-column layout with left navy sidebar (contacts, skills, achievements) and right main body.
- **Dynamic Inline Formsets**:
  - Add and remove unlimited work experience, education, skills, projects, achievements, and certifications using interactive JavaScript "+ Add" and "Remove" controls.
- **Interactive Visual Selectors**:
  - Visual template cards with live preview thumbnails.
  - Color picker with 7 accent color swatches (Navy, Blue, Red, Green, Purple, Orange, Teal).
- **Dual PDF Export**:
  - Direct PDF download powered by `xhtml2pdf` with local image resolution.
  - Browser-native "Print / Save as PDF" button (`@media print` optimized for A4 paper).
- **Resume Management**:
  - Resume list dashboard (`/resumes/`) to manage all resumes.
  - Edit existing resumes (`/edit/<id>/`) without re-typing data.
  - Delete unwanted resumes (`/delete/<id>/`).

---

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, Django
- **Database**: SQLite (default, supports PostgreSQL/MySQL)
- **PDF Generation**: `xhtml2pdf` & ReportLab + CSS `@media print`
- **Image Processing**: Pillow

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/neethusanto/Resume_Builder.git
cd Resume_Builder
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run migrations
```bash
cd ai_resume_builder
python manage.py migrate
```

### 4. Run tests
```bash
python manage.py test
```

### 5. Start the development server
```bash
python manage.py runserver
```

Open your browser and navigate to `http://127.0.0.1:8000/`.
