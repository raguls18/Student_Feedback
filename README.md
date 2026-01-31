# College Feedback System

A comprehensive web application designed to streamline the process of collecting and managing student feedback for college courses and departments. Built with Flask and MySQL.

## 🚀 Features

- **Role-Based Authentication**: Secure login system for Admins and Students.
- **Student Dashboard**: 
  - User-friendly interface to submit feedback.
  - capturing details like Registration Number, Department, Year, Staff, and Course.
- **Admin Dashboard**: 
  - View all student feedbacks in a structured table.
  - **Filter Capability**: Filter feedback by Department (CSE, AIDS, etc.) and Year.
  - **User Management**: Add new students or admins to the system.
  - **Feedback Management**: Delete outdated or irrelevant feedback.
- **Modern UI/UX**: 
  - Responsive design with a clean, professional aesthetic.
  - Built with custom CSS variables and a glassmorphism-inspired look.
  - Interactive grid layouts and card components.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Database**: MySQL (via SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3, JavaScript
- **Tools**: Flask-Migrate for database migrations

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/college-feedback-system.git
   cd college-feedback-system
   ```

2. **Set up a Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Configuration**
   - Ensure you have MySQL installed and running.
   - Update the database URI in `app.py`:
     ```python
     app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:root@localhost/college_feedback"
     ```
   - Initialize the database:
     ```bash
     flask db init
     flask db migrate
     flask db upgrade
     ```

5. **Run the Application**
   ```bash
   python app.py
   ```
   Access the app at `http://127.0.0.1:5000`.

## 📖 Usage

- **Default Admin Credentials**: (You may need to create the first admin user via the database or a separate script if not pre-seeded).
- **Student Login**: Students can log in with their credentials to submit feedback.
- **Admin Login**: Admins can log in to view the dashboard, filter data, and manage users.

## 📷 Screenshots

*(Add screenshots of the Login page, Admin Dashboard, and Feedback Form here)*

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit a pull request for any enhancements.

## 📄 License

This project is licensed under the MIT License.
