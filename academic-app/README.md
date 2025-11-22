# academic-app/academic-app/README.md

# Academic Application

This is a minimal academic application built in Python. The application includes classes for managing users, students, lecturers, and courses.

## Project Structure

```
academic-app
├── src
│   ├── __init__.py
│   ├── main.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── student.py
│   │   ├── lecturer.py
│   │   └── course.py
│   ├── tests
│   │   ├── __init__.py
│   │   ├── test_user.py
│   │   ├── test_student.py
│   │   ├── test_lecturer.py
│   │   └── test_course.py
│   └── utils
│       ├── __init__.py
│       └── helpers.py
├── requirements.txt
└── README.md
```

## Classes

- **User**: Base class for all users with properties like `id`, `name`, and `email`.
- **Student**: Inherits from `User` and adds properties such as `student_id` and `major`.
- **Lecturer**: Inherits from `User` and includes properties like `lecturer_id` and `department`.
- **Course**: Represents a course with properties such as `course_id`, `title`, and `credits`.

## Installation

To install the required dependencies, run:

```
pip install -r requirements.txt
```

## Usage

To run the application, execute:

```
python src/main.py
```

## Testing

Unit tests are provided for each class. To run the tests, use:

```
pytest src/tests
```

## License

This project is licensed under the MIT License.