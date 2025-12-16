# Ecommerce Logistics Backend (Django REST Framework + Celery + Selenium)

This repository contains a **Django REST Framework backend** for an ecommerce logistics system.  
It allows users to create products, place orders, and automatically book shipments via **Elite Logistics** using **Selenium**. Shipment tracking and status updates are handled asynchronously via **Celery** and **Redis**.

The backend exposes **REST APIs** for frontend consumption. The frontend can be developed separately.

---

## Features

- Product management (CRUD) via API
- Order management
- Automated shipment booking using Selenium
- Asynchronous shipment status updates with Celery + Redis
- REST API endpoints for product, order, and shipment management
- Ready for integration with any frontend (React, Vue, Angular, Flutter, etc.)

---

## Technologies Used

- Python 3.11+
- Django 4.x
- Django REST Framework
- Celery
- Redis
- Selenium + WebDriver Manager
- Python-dotenv
- SQLite (default, can be replaced with PostgreSQL/MySQL)

---

