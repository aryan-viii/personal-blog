# Personal Blog

A simple Personal Blog web application built with Django. This project allows authenticated users to create, update, and delete blog articles while visitors can browse and read published articles.

## Project URL

https://roadmap.sh/projects/personal-blog

## Features

- User authentication (Login & Logout)
- Create articles
- View all articles
- Read individual articles
- Update articles
- Delete articles
- Personal dashboard
- Success messages after CRUD operations
- Responsive user interface

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite

## Installation

1. Clone the repository

```bash
git clone https://github.com/aryan-viii/personal-blog.git
```

2. Navigate to the project

```bash
cd personal-blog
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

6. Apply migrations

```bash
python manage.py migrate
```

7. Create a superuser

```bash
python manage.py createsuperuser
```

8. Run the development server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

## Project Structure

```
personal-blog/
│
├── blog/
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

## Author

Aryan Samala