# CodeOrbit Tech AI Internship — Task 4: Simple Recommendation System

## Project Description

This project is a simple, console-based **Course Recommendation System** built with Python for **CodeOrbit Tech AI Internship (Task 4)**. It allows users to view all available courses in a structured catalog, select a preferred learning category, and receive tailored course recommendations complete with difficulty level, duration, and a short description.

The system is intentionally designed using beginner-friendly Python fundamentals without relying on external libraries or paid APIs, making it easy to understand, run, and extend.

---

## Features

- **Full Catalog Preview**: Displays all available courses grouped by category at startup.
- **Four Core Categories**:
  - `Programming`
  - `Data Analytics`
  - `AI`
  - `Web Development`
- **Flexible Selection**: Users can select a category either by entering its menu number (e.g., `1`–`4`) or by typing the category name (case-insensitive, e.g., `AI` or `web development`).
- **Detailed Recommendations**: Displays the matching course title, difficulty level, duration, and description.
- **Robust Input Validation**: Handles empty inputs, out-of-range numbers, unknown category names, and keyboard interrupts gracefully without crashing.
- **Interactive Loop**: Lets users explore multiple categories in one session or exit cleanly at any time.

---

## Technologies Used

- **Python 3** (Standard Library only — no external packages or APIs required)
- Core Python concepts:
  - Dictionaries (`COURSE_CATALOG` and course records)
  - Lists (ordered collections of courses and categories)
  - Functions (`display_header`, `display_available_items`, `display_category_menu`, `resolve_category`, `get_recommendations`, `display_recommendations`, `ask_to_continue`, `main`)
  - Loops (`while`, `for`)
  - Conditionals (`if`/`elif`/`else`)
  - User input & exception handling (`input()`, `try`/`except`)

---

## Project Structure

```text
Task4_Recommendation_System/
├── recommendation_system.py   # Main Python script containing the catalog, logic, and CLI loop
└── README.md                  # Project documentation
```

---

## How to Run

1. Make sure **Python 3** is installed on your system.
2. Open a terminal or command prompt and navigate to the project folder:

   ```bash
   cd Task4_Recommendation_System
   ```

3. Run the Python script:

   ```bash
   python recommendation_system.py
   ```

   *(On some systems, use `python3 recommendation_system.py`.)*

---

## How the Recommendation System Works

1. **Data Storage**: Courses are organized in a dictionary called `COURSE_CATALOG`, where each key is a category name (`Programming`, `Data Analytics`, `AI`, `Web Development`) and each value is a list of course dictionaries (`title`, `level`, `duration`, `description`).
2. **Catalog Display**: When the program starts, `display_available_items()` prints all categories and their available courses so the user can inspect the options.
3. **Category Selection & Validation**: `display_category_menu()` presents a numbered menu. The user's input is passed to `resolve_category()`, which checks whether the input is a valid option number or a matching category name (ignoring letter case and surrounding whitespace). Invalid entries trigger a clear error message and re-prompt the user.
4. **Recommendation Lookup**: Once a valid category is chosen, `get_recommendations()` retrieves the corresponding list of courses from `COURSE_CATALOG`, and `display_recommendations()` prints them in a structured format.
5. **Continue or Exit**: After viewing recommendations, `ask_to_continue()` asks whether the user would like to explore another category or exit the program.

---

## Sample Input and Output

```text
==============================================================
   CodeOrbit Tech AI Internship - Course Recommendation System
==============================================================

Available Courses in Our Catalog:
--------------------------------------------------------------

[Programming]
  1. Python Programming Fundamentals (Beginner, 4 Weeks)
  2. Object-Oriented Programming with Python (Intermediate, 3 Weeks)
  3. Data Structures and Algorithms Essentials (Intermediate, 6 Weeks)

[Data Analytics]
  1. Excel & SQL for Data Analysis (Beginner, 4 Weeks)
  2. Data Visualization with Python (Beginner, 3 Weeks)
  3. Exploratory Data Analysis & Statistics (Intermediate, 5 Weeks)

[AI]
  1. Introduction to Artificial Intelligence (Beginner, 3 Weeks)
  2. Machine Learning Foundations (Intermediate, 6 Weeks)
  3. Natural Language Processing Basics (Intermediate, 4 Weeks)

[Web Development]
  1. HTML, CSS & Responsive Design (Beginner, 4 Weeks)
  2. JavaScript Essentials for the Web (Beginner, 5 Weeks)
  3. Backend Web Development with Python (Intermediate, 5 Weeks)
--------------------------------------------------------------

Please select a preferred category:
  1. Programming
  2. Data Analytics
  3. AI
  4. Web Development
  0. Exit

Enter category number or name (or '0' to exit): invalid_topic

Invalid selection! Please enter a number between 1 and 4, a valid category name, or '0' to exit.

Please select a preferred category:
  1. Programming
  2. Data Analytics
  3. AI
  4. Web Development
  0. Exit

Enter category number or name (or '0' to exit): 3

==============================================================
Recommended Courses for 'AI':
==============================================================

1. Introduction to Artificial Intelligence
   Level      : Beginner
   Duration   : 3 Weeks
   Description: Understand core AI concepts, search algorithms, and real-world use cases.

2. Machine Learning Foundations
   Level      : Intermediate
   Duration   : 6 Weeks
   Description: Build supervised and unsupervised models such as regression and clustering.

3. Natural Language Processing Basics
   Level      : Intermediate
   Duration   : 4 Weeks
   Description: Explore text preprocessing, sentiment analysis, and chatbot fundamentals.

==============================================================

Would you like recommendations for another category? (yes/no): no

Thank you for using the CodeOrbit Tech Recommendation System. Goodbye!
```
