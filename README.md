The Remote Patient Monitoring System is a web-based healthcare solution designed to bridge the gap between patients and doctors. It allows patients to track their vital signs manually, while doctors can monitor all patients through a centralized dashboard. The system automatically identifies abnormal vitals (Critical, High BP, Fever) and provides visual alerts for immediate attention.

Key Features
Dual Dashboards: Custom interfaces for both Patients and Doctors.

Role-Based Access Control (RBAC): Users choose their role during signup (Patient vs. Doctor).

Health Tracking: Patients can log Heart Rate, Blood Pressure (Systolic/Diastolic), Temperature, and SpO2.

Intelligent Status Flags:

Critical: SpO2 < 90%

High BP: Systolic > 140 or Diastolic > 90

Fever: Temperature > 38°C

Data Visualization: Interactive health trend charts using Chart.js.

Comprehensive Reports: Detailed doctor’s view showing historical trends and patient demographics (Age, Email).

Tech Stack
Backend: Django 5.x (Python)

Frontend: HTML5, CSS3, Bootstrap 5 (Styling)

Database: SQLite (Relational Database)

Charts: Chart.js (via CDN)

Authentication: Django Built-in Auth System


⚙️ Installation & Setup
Install Python & Django: Ensure you have Python installed, then install Django:

Bash

pip install django
Database Migration: Create the database tables based on the models:

Bash

python manage.py makemigrations accounts monitoring
python manage.py migrate
Create a Doctor Account (Superuser):

Bash

python manage.py createsuperuser
Note: After creating, log into /admin and ensure the 'role' field is set to 'DR' (Doctor).

Run the Application:

Bash

python manage.py runserver
Visit http://127.0.0.1:8000 in your browser.

📊 Medical Thresholds (Logic)
The system uses the following logic to determine health status:

SpO2 < 90: Critical (Immediate attention required)

Temperature > 38.0°C: Fever

BP Systolic > 140 OR Diastolic > 90: High Blood Pressure

Otherwise: Normal