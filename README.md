# 📄 Django Resume Builder

A powerful web-based resume builder built with Django. Easily create, preview, and download professional resumes with multiple templates, customizable colors, and a clean form interface. Supports inline editing of skills, experience, education, projects, achievements, and certifications. Generates PDF downloads using `xhtml2pdf`.

---

## ✨ Features

- **6 Resume Templates** – Classic, Modern, Minimal, Dark, Creative, and Professional Split.
- **Customizable Colors** – Choose from 7 accent colors to match your style.
- **Profile & Signature Images** – Upload a profile photo and a digital signature.
- **Inline Formsets** – Add/remove multiple entries for skills, experiences, education, projects, achievements, and certifications.
- **Live Preview** – View your resume instantly after creation.
- **PDF Export** – Download your resume as a print-ready PDF.
- **Responsive Design** – Works on desktop and mobile devices.

---

## 🛠️ Tech Stack

- **Django** – Backend framework
- **SQLite** – Default database (can be swapped for PostgreSQL/MySQL)
- **xhtml2pdf** – PDF generation from HTML templates
- **Bootstrap (optional)** – Used sparingly; custom CSS for templates
- **Pillow** – Image field support

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/resume-builder.git
   cd resume-builder
