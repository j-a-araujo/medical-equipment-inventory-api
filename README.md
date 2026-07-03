# Medical Equipment Inventory API

This project was developed using Django and Django REST Framework.

The goal of the project is to create a REST API for managing medical equipment in a hospital. It allows users to add, edit, remove and search equipment, while also keeping track of maintenance dates and the department where each device is located.

---

## Features

* Create, update and delete medical equipment
* Organize equipment by department
* JWT authentication
* Search equipment
* Filter by category, status and department
* Order results
* Interactive Swagger documentation
* Django Admin panel

---

## Technologies Used

* Python
* Django
* Django REST Framework
* SQLite
* SimpleJWT
* Swagger/RestAPI

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/MedicalEquipmentInventoryAPI.git
```

Go to the project folder:

```bash
cd MedicalEquipmentInventoryAPI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment and install the dependencies:

```bash
pip install -r requirements.txt
```

Run the migrations:

```bash
python manage.py migrate
```

Create an admin user:

```bash
python manage.py createsuperuser
```

Start the server:

```bash
python manage.py runserver
```

---

## API Endpoints

| Method | Endpoint               |
| ------ | ---------------------- |
| GET    | `/api/equipment/`      |
| POST   | `/api/equipment/`      |
| GET    | `/api/equipment/{id}/` |
| PUT    | `/api/equipment/{id}/` |
| PATCH  | `/api/equipment/{id}/` |
| DELETE | `/api/equipment/{id}/` |

---

## Authentication

This project uses JWT authentication.

Get a token:

```text
POST /api/token/
```

Refresh a token:

```text
POST /api/token/refresh/
```

---

## Future Improvements

Some ideas for future versions:

* Add manufacturers
* Maintenance history
* QR code support
* PostgreSQL
* Docker
* Automated tests
* Role-based permissions

---

## Author

Jorge Araújo

