# ☕ Cafe Management & Reservation System  
A complete Django-based web application that allows users to browse menu items, learn about the café, view services, make reservations, and manage authentication (login & registration).

This project also includes a basic CRUD model example (Books) for demonstration/testing.

---

## 🚀 Features

### 🌐 Public Pages
- Home Page  
- About Page  
- Menu Page  
- Contact Page  
- Services Page  
- Testimonials Page  
- Reservation Page  

### 🔐 User Authentication
- User Registration  
- User Login (Email or username)  
- User Logout  
- Authentication via Django’s User model  
- Error & success message alerts using Django Messages Framework  

### 📦 Backend (Django)
- Django Views for rendering templates  
- Login with username or email  
- Create user accounts safely  
- Secure password authentication  
- Example model CRUD: Books

---

## 🛠 Technologies Used
- Python (Django Framework)
- HTML5, CSS3, JavaScript
- Bootstrap UI Components
- SQLite database
- Git & GitHub for Version Control

---

## 📂 Project Structure

ocproject/
│── ocproject/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│
│── myapp/
│ ├── views.py
│ ├── models.py
│ ├── urls.py
│ ├── templates/
│ ├── static/
│
│── db.sqlite3
│── manage.py


## ⚙ Installation & Setup

### ⿡ Clone the Repository
```bash
git clone https://github.com/Rashmimayeedas/Cafe-Management-and-Reservation-System.git
cd Cafe-Management-and-Reservation-System

2️⃣ Create & Activate Virtual Environment
python -m venv env
env\Scripts\activate  # for Windows
source env/bin/activate  # for Linux/Mac

3️⃣ Install Dependencies
pip install -r requirements.txt


If requirements.txt doesn't exist yet, generate it:

pip freeze > requirements.txt

4️⃣ Run Migrations
python manage.py migrate

5️⃣ Start Development Server
python manage.py runserver

▶ Usage Guide
🔐 Login

Use an existing account OR register a new one.

Login supports both Email and Username as input.

📘 Books Model (Example CRUD)

Add a book using POST request (form).

View all books on the user page.

🧑‍💻 Important Django Views (Summary)
User Registration

Handled in:

register_view(request)

User Login

Accepts both email & username:

login_view(request)

User Logout
logout_view(request)

Page Rendering Views
homepage, aboutpage, menupage, contactpage, reservationpage, servicepage, testimonialpage

💡 Future Improvements

Add Admin Dashboard

Add Reservation History

Add Email Notifications

Add Payment Integration

Improve UI with animations

Add REST API using Django Rest Framework

🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first to discuss your ideas.

📝 License

This project is open-source and available under the MIT License.

👩‍💻 Author

Rashmi Mayee Das
GitHub: Rashmimayeedas


---
