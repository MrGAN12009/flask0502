from flask import Flask, render_template

app = Flask(__name__)

# Данные компании
company_info = {
    'name': 'TechSolutions Inc.',
    'tagline': 'Инновационные IT-решения для вашего бизнеса',
    'description': 'Мы специализируемся на разработке программного обеспечения, облачных решений и цифровой трансформации предприятий.',
    'established': '2015',
    'employees': '50+',
    'location': 'Москва, Россия'
}

services = [
    {
        'title': 'Веб-разработка',
        'description': 'Создание современных веб-приложений с использованием передовых технологий',
        'icon': '💻'
    },
    {
        'title': 'Мобильная разработка',
        'description': 'Разработка приложений для iOS и Android',
        'icon': '📱'
    },
    {
        'title': 'Облачные решения',
        'description': 'Миграция и оптимизация инфраструктуры в облаке',
        'icon': '☁️'
    },
    {
        'title': 'Кибербезопасность',
        'description': 'Защита ваших данных и информационных систем',
        'icon': '🔒'
    }
]

team = [
    {'name': 'Александр Иванов', 'role': 'CEO', 'bio': 'Опыт работы в IT 15+ лет'},
    {'name': 'Мария Петрова', 'role': 'Технический директор', 'bio': 'Эксперт по облачным технологиям'},
    {'name': 'Дмитрий Сидоров', 'role': 'Глава отдела разработки', 'bio': 'Full-stack разработчик'}
]

#ourdomain/
@app.route("/")
def index():
    return render_template("index.html", 
                           company_info=company_info,
                           services=services,
                           team=team)

@app.route("/about")
def about():
    return render_template('about.html', company_info=company_info)

@app.route("/services")
def services_page():
    return render_template("services.html", company_info=company_info, services=services)

@app.route("/contact")
def contact():
    return render_template("contact.html", company_info=company_info)


if __name__=='__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
