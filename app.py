from datetime import date
from uuid import uuid4

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from storage import read_courses, write_courses

app = Flask(__name__)
CORS(app)

VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed",
}


def validate_course_data(data, partial=False):
    """Validate incoming course data."""
    allowed_fields = {
        "course_name",
        "description",
        "target_completion_date",
        "status",
    }

    unknown_fields = set(data.keys()) - allowed_fields
    if unknown_fields:
        return f"Unknown fields: {', '.join(unknown_fields)}"

    required_fields = {
        "course_name",
        "description",
        "target_completion_date",
    }

    if not partial:
        missing_fields = required_fields - set(data.keys())
        if missing_fields:
            return f"Missing fields: {', '.join(missing_fields)}"

    if "course_name" in data and not isinstance(data["course_name"], str):
        return "course_name must be a string"

    if "description" in data and not isinstance(data["description"], str):
        return "description must be a string"

    if "target_completion_date" in data:
        try:
            date.fromisoformat(data["target_completion_date"])
        except ValueError:
            return "target_completion_date must use YYYY-MM-DD format"

    if "status" in data and data["status"] not in VALID_STATUSES:
        return f"status must be one of: {', '.join(VALID_STATUSES)}"

    return None


@app.get("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.get("/api/courses")
def get_courses():
    courses = read_courses()
    status = request.args.get("status")

    if status:
        if status not in VALID_STATUSES:
            return jsonify({"error": "Invalid status filter"}), 400
        courses = [course for course in courses if course["status"] == status]

    return jsonify(courses), 200


@app.get("/api/courses/stats")
def get_course_stats():
    courses = read_courses()
    by_status = {
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0,
    }

    for course in courses:
        status = course.get("status")
        if status in by_status:
            by_status[status] += 1

    return (
        jsonify(
            {
                "total_courses": len(courses),
                "by_status": by_status,
            }
        ),
        200,
    )


@app.get("/api/courses/<course_id>")
def get_course(course_id):
    courses = read_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None,
    )

    if course is None:
        return jsonify({"error": "Course not found"}), 404

    return jsonify(course), 200


@app.post("/api/courses")
def create_course():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    error = validate_course_data(data)
    if error:
        return jsonify({"error": error}), 400

    course = {
        "id": str(uuid4()),
        "course_name": data["course_name"],
        "description": data["description"],
        "target_completion_date": data["target_completion_date"],
        "status": data.get("status", "Not Started"),
    }

    courses = read_courses()
    courses.append(course)
    write_courses(courses)

    return jsonify(course), 201


@app.patch("/api/courses/<course_id>")
def update_course(course_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    error = validate_course_data(data, partial=True)
    if error:
        return jsonify({"error": error}), 400

    courses = read_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None,
    )

    if course is None:
        return jsonify({"error": "Course not found"}), 404

    editable_fields = [
        "course_name",
        "description",
        "target_completion_date",
        "status",
    ]
    for field in editable_fields:
        if field in data:
            course[field] = data[field]

    write_courses(courses)

    return jsonify(course), 200


@app.put("/api/courses/<course_id>")
def replace_course(course_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    error = validate_course_data(data)
    if error:
        return jsonify({"error": error}), 400

    courses = read_courses()
    course_index = next(
        (
            index
            for index, course in enumerate(courses)
            if course["id"] == course_id
        ),
        None,
    )

    if course_index is None:
        return jsonify({"error": "Course not found"}), 404

    updated_course = {
        "id": course_id,
        "course_name": data["course_name"],
        "description": data["description"],
        "target_completion_date": data["target_completion_date"],
        "status": data.get("status", "Not Started"),
    }

    courses[course_index] = updated_course
    write_courses(courses)

    return jsonify(updated_course), 200


@app.delete("/api/courses/<course_id>")
def delete_course(course_id):
    courses = read_courses()
    filtered_courses = [
        course for course in courses if course["id"] != course_id
    ]

    if len(filtered_courses) == len(courses):
        return jsonify({"error": "Course not found"}), 404

    write_courses(filtered_courses)

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
