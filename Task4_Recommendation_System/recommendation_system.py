"""
CodeOrbit Tech AI Internship - Task 4: Simple Recommendation System
-----------------------------------------------------------------
A beginner-friendly, console-based course recommendation system built with
core Python data structures (dictionaries and lists), functions, loops,
conditionals, and input validation.
"""

# Dictionary storing course recommendations grouped by category.
# Each category maps to a list of course dictionaries containing details.
COURSE_CATALOG = {
    "Programming": [
        {
            "title": "Python Programming Fundamentals",
            "level": "Beginner",
            "duration": "4 Weeks",
            "description": "Learn variables, loops, functions, and data structures in Python.",
        },
        {
            "title": "Object-Oriented Programming with Python",
            "level": "Intermediate",
            "duration": "3 Weeks",
            "description": "Master classes, inheritance, polymorphism, and clean modular design.",
        },
        {
            "title": "Data Structures and Algorithms Essentials",
            "level": "Intermediate",
            "duration": "6 Weeks",
            "description": "Practice arrays, linked lists, trees, sorting, and problem-solving.",
        },
    ],
    "Data Analytics": [
        {
            "title": "Excel & SQL for Data Analysis",
            "level": "Beginner",
            "duration": "4 Weeks",
            "description": "Clean, query, and summarize business datasets using spreadsheets and SQL.",
        },
        {
            "title": "Data Visualization with Python",
            "level": "Beginner",
            "duration": "3 Weeks",
            "description": "Create clear charts and visual reports from real-world datasets.",
        },
        {
            "title": "Exploratory Data Analysis & Statistics",
            "level": "Intermediate",
            "duration": "5 Weeks",
            "description": "Apply descriptive statistics, probability, and trend analysis to data.",
        },
    ],
    "AI": [
        {
            "title": "Introduction to Artificial Intelligence",
            "level": "Beginner",
            "duration": "3 Weeks",
            "description": "Understand core AI concepts, search algorithms, and real-world use cases.",
        },
        {
            "title": "Machine Learning Foundations",
            "level": "Intermediate",
            "duration": "6 Weeks",
            "description": "Build supervised and unsupervised models such as regression and clustering.",
        },
        {
            "title": "Natural Language Processing Basics",
            "level": "Intermediate",
            "duration": "4 Weeks",
            "description": "Explore text preprocessing, sentiment analysis, and chatbot fundamentals.",
        },
    ],
    "Web Development": [
        {
            "title": "HTML, CSS & Responsive Design",
            "level": "Beginner",
            "duration": "4 Weeks",
            "description": "Build structured, mobile-friendly web pages from scratch.",
        },
        {
            "title": "JavaScript Essentials for the Web",
            "level": "Beginner",
            "duration": "5 Weeks",
            "description": "Add interactivity, DOM manipulation, and dynamic behavior to websites.",
        },
        {
            "title": "Backend Web Development with Python",
            "level": "Intermediate",
            "duration": "5 Weeks",
            "description": "Create web servers, routes, and database-backed web applications.",
        },
    ],
}


def display_header():
    """Print the application banner."""
    print("=" * 62)
    print("   CodeOrbit Tech AI Internship - Course Recommendation System")
    print("=" * 62)


def display_available_items(catalog):
    """Display all categories and the courses available in each category."""
    print("\nAvailable Courses in Our Catalog:")
    print("-" * 62)
    for category, courses in catalog.items():
        print(f"\n[{category}]")
        for index, course in enumerate(courses, start=1):
            print(f"  {index}. {course['title']} ({course['level']}, {course['duration']})")
    print("-" * 62)


def display_category_menu(categories):
    """Display the numbered list of selectable categories."""
    print("\nPlease select a preferred category:")
    for index, category in enumerate(categories, start=1):
        print(f"  {index}. {category}")
    print("  0. Exit")


def resolve_category(user_choice, categories):
    """
    Match the user's input to a valid category name.
    Accepts either a category number (e.g., '1') or a category name (e.g., 'AI').
    Returns the matching category string, or None if the input is invalid.
    """
    cleaned = user_choice.strip()
    if not cleaned:
        return None

    # Check if the user entered a valid numeric option
    if cleaned.isdigit():
        choice_num = int(cleaned)
        if 1 <= choice_num <= len(categories):
            return categories[choice_num - 1]
        return None

    # Check if the user typed the category name (case-insensitive)
    for category in categories:
        if cleaned.lower() == category.lower():
            return category

    return None


def get_recommendations(catalog, category):
    """Return the list of recommended courses for the given category."""
    return catalog.get(category, [])


def display_recommendations(category, recommendations):
    """Print formatted recommendations for the selected category."""
    print("\n" + "=" * 62)
    print(f"Recommended Courses for '{category}':")
    print("=" * 62)

    if not recommendations:
        print("No courses found for this category.")
        return

    for index, course in enumerate(recommendations, start=1):
        print(f"\n{index}. {course['title']}")
        print(f"   Level      : {course['level']}")
        print(f"   Duration   : {course['duration']}")
        print(f"   Description: {course['description']}")

    print("\n" + "=" * 62)


def ask_to_continue():
    """Ask the user whether they want to check another category."""
    while True:
        answer = input("\nWould you like recommendations for another category? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n", "exit", "quit"):
            return False
        print("Invalid input. Please enter 'yes' or 'no'.")


def main():
    """Main program loop for running the recommendation system."""
    categories = list(COURSE_CATALOG.keys())

    display_header()
    # Show all available items so the user can see what is in the system
    display_available_items(COURSE_CATALOG)

    while True:
        display_category_menu(categories)

        try:
            user_choice = input("\nEnter category number or name (or '0' to exit): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting the recommendation system. Goodbye!")
            break

        # Handle exit commands before category matching
        if user_choice.lower() in ("0", "exit", "quit", "q"):
            print("\nThank you for using the CodeOrbit Tech Recommendation System. Goodbye!")
            break

        # Validate and resolve the selected category
        selected_category = resolve_category(user_choice, categories)
        if selected_category is None:
            print(
                "\nInvalid selection! Please enter a number between 1 and "
                f"{len(categories)}, a valid category name, or '0' to exit."
            )
            continue

        # Fetch and display matching recommendations
        recommendations = get_recommendations(COURSE_CATALOG, selected_category)
        display_recommendations(selected_category, recommendations)

        # Check if the user wants to explore another category
        try:
            if not ask_to_continue():
                print("\nThank you for using the CodeOrbit Tech Recommendation System. Goodbye!")
                break
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting the recommendation system. Goodbye!")
            break


if __name__ == "__main__":
    main()
