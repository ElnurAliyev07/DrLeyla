# Professional Portfolio & Business Website

A modern, multilingual Django web application designed for professionals and businesses to showcase their services, portfolio, and expertise online.

## Features

- **Multilingual Support** - Available in Azerbaijani, English, and Russian
- **Portfolio Management** - Showcase your work and projects
- **Service Listings** - Display your professional services
- **Blog System** - Share insights and updates
- **Contact Forms** - Easy client communication
- **Gallery** - Visual content management
- **SEO Optimized** - Built-in SEO features and sitemap
- **Admin Dashboard** - User-friendly content management with Django Jazzmin
- **Responsive Design** - Mobile-friendly interface

## Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Caching**: Redis
- **Media**: Pillow for image processing
- **Security**: reCAPTCHA integration
- **Deployment**: Gunicorn WSGI server

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Database setup**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://127.0.0.1:8000` to view your website.

## Configuration

Create a `.env` file in the root directory with your settings:

```env
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///db.sqlite3
REDIS_URL=redis://localhost:6379/1
```

## Deployment

This application is production-ready and can be deployed on various platforms:

- **Heroku**: Includes Gunicorn configuration
- **DigitalOcean**: Docker-ready setup
- **AWS/GCP**: Scalable cloud deployment
- **VPS**: Traditional server deployment

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For questions and support, please open an issue in the repository.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.