# 🚀 Pro Finance & Debt Tracker
### *A Senior Project in Python-Based Financial Management*

Welcome to the **Pro Finance & Debt Tracker**, a robust desktop application designed to streamline personal expense tracking and interpersonal debt management. This project demonstrates a clean **Three-Tier Architecture**, a modern **Dark-Mode UI**, and permanent data persistence.

---

## 🏛️ Project Architecture
This application is built using a professional **3-Tier Architecture**, ensuring that the user interface, the business rules, and the data storage are completely separate. This makes the code easier to maintain and upgrade.



| Layer | File | Responsibility |
| :--- | :--- | :--- |
| **Presentation (UI)** | `gui_app_dark.py` | The modern **CustomTkinter** interface. Handles user input and visual output. |
| **Logic (Brain)** | `logic.py` | The `TrackerManager`. Performs calculations, date filtering, and debt balancing. |
| **Data (Memory)** | `database.py` | The `DatabaseManager`. Communicates directly with **SQLite3** to save and load data. |

---

## ✨ Key Features
* **Modern Dark Interface:** Built with `CustomTkinter` for a professional, high-end look with rounded corners and smooth transitions.
* **Expense Management:** Log daily spending with categorized entries and automated date stamping.
* **Interpersonal Debt Tracking:** Specialized system to track money **Lent** to others and money **Borrowed** from others.
* **Repayment System:** Unique debt ID system to record partial or full repayments, automatically updating your net balance.
* **Financial Intelligence:** Generates weekly spending summaries and calculates your **Net Debt Position** (total assets vs. total liabilities).

---

## 🛠️ Installation & Setup

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Install Dependencies
This project uses the modern `customtkinter` library for the UI. Install it via your terminal:
```bash
pip install customtkinter