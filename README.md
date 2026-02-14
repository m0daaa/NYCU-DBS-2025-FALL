# Jane Can Eat 

**Jane Can Eat** is a web-based restaurant discovery system designed for the Hsinchu area. It addresses the "food desert" problem by allowing users to filter dining options based on specific landmarks, budgets, and tags.

## Project Context

* **Origin**: Database Systems Final Project (National Yang Ming Chiao Tung University, CS Dept.)
* **Team Size**: 4 Members
* **My Role**: Database Architect & Data Engineer

In this collaborative project, **my primary responsibility was the backend database architecture**, while other team members handled the Frontend UI (HTML/CSS), ER modeling, and documentation.

##  My Contributions

I specifically owned the **database implementation, normalization strategy, and data integrity** components:

### 1. Database Architecture & Optimization
* **Schema Implementation**: Built a robust PostgreSQL schema with 10 entity tables based on the system requirements.
* **Relation Optimization**: Refactored the `Dish` entity relationship from M:N to 1:N to align with menu logic and improve query performance.
* **Normalization**: Designed a dedicated `Location` table with Foreign Keys to eliminate address redundancy and enable scalable "Landmark" features.

### 2. Data Integrity & Robustness
* **Cascade Mechanisms**: Configured `ON DELETE CASCADE` constraints to prevent orphan records (ensuring reviews/dishes are removed when a restaurant is deleted).
* **Fault-Tolerant Seeding**: Developed SQL import scripts utilizing `ON CONFLICT` clauses, ensuring the development environment remains stable during repeated initialization.

### 3. Data Strategy
* **Data Governance**: Curated and cleaned a dataset of 100+ authentic Hsinchu restaurants to ensure reliable demo data.

---

## Technical Stack

* **Backend**: Python (Flask)
* **Database**: PostgreSQL
* **Driver**: pg8000
* **Frontend**: HTML5, Bootstrap 5

## Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/m0daaa/Jane-Can-Eat.git
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Initialize Database**
    Run the schema script to create tables and seed data:
    ```sql
    \i init_db_dump.sql
    ```

4.  **Run the Application**
    ```bash
    python app.py
    ```
