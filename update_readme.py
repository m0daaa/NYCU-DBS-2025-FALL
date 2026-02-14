import os

content = """# Jane Can Eat (珍會吃)

**Jane Can Eat** is a web-based restaurant discovery and management system designed specifically for the Hsinchu area. It addresses the issue of fragmented dining information by providing a centralized database with granular filtering capabilities (Landmarks, Budget, and Tags).

## Project Overview

* **Goal**: To solve the "food desert" problem in Hsinchu by allowing users to cross-reference specific commercial districts (e.g., Near NYCU, Hsinchu HSR) with precise budget constraints.
* **Core Functionality**: Advanced multi-condition search, restaurant data management (CRUD), and review aggregation.
* **Role**: Database Systems Final Project (Team 26).

## Tech Stack

* **Backend Framework**: Python (Flask)
* **Database**: PostgreSQL
* **Driver**: pg8000
* **Frontend**: HTML5, Jinja2 Templates, Bootstrap 5
* **Version Control**: Git

## System Architecture & Database Design

The system is built upon a relational database designed to **BCNF** standards to ensure data integrity, with strategic denormalization for performance optimization.

### Key Entity Relations
* **Restaurant**: The central entity containing denormalized fields (`avg_price`, `rating_avg`) to optimize read-heavy search queries on the homepage.
* **Location**: Normalized to separate administrative districts from colloquial "Landmarks" (e.g., "City God Temple Area" vs. "North District").
* **Dish**: Linked to restaurants via 1:N relationship.
* **Tags**: Implemented via a Junction Table (`restaurant_tag`) to support M:N relationships for flexible categorization (e.g., #LateNight, #DateSpot).

### Schema Overview
The database initialization script (`init_db_dump.sql`) handles:
1.  **Schema Definition**: Creation of tables with strict Foreign Key constraints and `ON DELETE CASCADE` rules.
2.  **Data Seeding**: Automated insertion of initial datasets (100+ restaurants, menus, and reviews) covering major Hsinchu commercial districts.
3.  **Data Patching**: Includes historical patch logic for data consistency.

## Features

### 1. Advanced Search (Read)
* **Multi-Criteria Filtering**: Users can filter simultaneously by Location (Landmark), Tag, and Price Range.
* **Dynamic SQL Generation**: The backend constructs SQL queries dynamically based on user input to handle optional filters efficiently.

### 2. Data Management (Write/Update/Delete)
* **Tag Management**: Support for M:N tag updates using a "flush and rewrite" strategy.
* **Review System**: Users can add, edit, or delete reviews.
* **Cascade Deletion**: Deleting a restaurant automatically cleans up associated dishes, reviews, and tag associations.

## Project Structure

```text
Jane-Can-Eat/
├── app.py               # Main application entry point & route logic
├── database.py          # Database connection handler (pg8000)
├── init_db_dump.sql     # DDL & DML for initializing the database
├── requirement.txt      # Python dependencies
├── templates/           # Frontend views
│   ├── index.html       # Search interface & results list
│   └── detail.html      # Restaurant details, menu, and reviews
└── README.md            # Project documentation
```

## Installation & Setup

### Clone the repository

```bash
git clone https://github.com/YourUsername/Jane-Can-Eat.git
cd Jane-Can-Eat
```

### Install dependencies

```bash
pip install -r requirement.txt
```

### Configure Environment

Set the database password environment variable (for security):

**Linux/Mac:**
```bash
export DB_PASSWORD='your_password'
```

**Windows:**
```bash
set DB_PASSWORD='your_password'
```

### Initialize Database

Execute the SQL script in your PostgreSQL interface (e.g., pgAdmin or psql) to create tables and seed data:

```sql
\\i init_db_dump.sql
```

### Run the Application

```bash
python app.py
```

Access the app at http://127.0.0.1:5000/.

## Contributors

**National Yang Ming Chiao Tung University (NYCU) - Computer Science**

*   Fang, Jun-Xiang (113550132)
*   Tsai, Bing-Han (113550119)
*   Wan, Zheng-Yue (113550041)
*   Yang, Shi-Yi (113550097)
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(content)
