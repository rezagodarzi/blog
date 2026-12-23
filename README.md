\# 🐍 Django Blog



A full-featured blog built with \*\*Django\*\* and \*\*PostgreSQL\*\* — featuring

user profiles, comments, categories, image uploads, and PostgreSQL

trigram search.



!\[Django](https://img.shields.io/badge/Django-5.2-green)

!\[Python](https://img.shields.io/badge/Python-3.12-blue)

!\[PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)



\## ✨ Features



\- 📝 Create, edit, delete posts (with multiple image uploads)

\- 👤 User profiles with bio, job, birth date \& avatar

\- 💬 Comments on posts

\- 🏷️ Post categories

\- 🔍 Fast full-text search powered by PostgreSQL Trigram

\- 🎫 Ticket / contact form

\- 🔐 Authentication: register, login/logout, password change \& reset

\- 📄 Pagination for post lists



\## 🛠️ Tech Stack



| Layer | Technology |

|---|---|

| Backend | Python 3.12, Django 5.2 |

| Database | PostgreSQL 16 |

| Frontend | Django Templates, HTML/CSS |

| Images | Pillow, django-imagekit |



\## 🚀 Getting Started



\### Prerequisites



\- Python 3.12+

\- PostgreSQL 16+



\### Installation

```bash

\# 1. Clone the repository

git clone https://github.com/rezagodarzi/blog.git

cd blog



\# 2. Create and activate a virtual environment

python -m venv .venv

.venv\\Scripts\\activate        # Windows

\# source .venv/bin/activate   # Linux/macOS



\# 3. Install dependencies

pip install -r requirements.txt



\# 4. Configure environment variables

cp .env.example .env          # then edit .env with your DB credentials



\# 5. Create the database and run migrations

python manage.py migrate



\# 6. Run the server

python manage.py runserver



