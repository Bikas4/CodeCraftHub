# CodeCraftHub

CodeCraftHub is a beginner-friendly REST API for tracking programming courses.

The application is built with:

* Python
* Flask
* JSON file storage
* REST API principles
* No database
* No authentication or user accounts

Each course includes a name, description, target completion date, current status, automatically generated ID, and creation timestamp.

This project is designed to help beginners practice:

* HTTP methods
* JSON requests and responses
* CRUD operations
* URL parameters
* HTTP status codes
* Basic error handling

## Features

* Create a new course
* View all courses
* View one course by ID
* Update an existing course
* Delete a course
* Automatically generate course IDs
* Automatically create `courses.json`
* Validate required fields
* Validate date format
* Validate course status values
* Return helpful JSON error messages
* Store data without a database

Valid course statuses are:

* `Not Started`
* `In Progress`
* `Completed`

## Requirements

Before installing CodeCraftHub, make sure you have:

* Python 3.9 or newer
* `pip`
* A terminal or command prompt
* `curl`, Postman, or another API testing tool

Check your Python version:

```bash
python --version
```

On some systems, use:

```bash
python3 --version
```

## Project Structure

A typical project structure looks like this:

```text
codecrafthub/
├── app.py
├── courses.json
├── requirements.txt
└── README.md
```

### File Descriptions

| File | Description |
| :--- | :--- |
| `app.py` | Main Flask application containing the API routes and validation logic |
| `courses.json` | Stores all course data as JSON |
| `requirements.txt` | Lists the Python packages required by the project |
| `README.md` | Project documentation |

The `courses.json` file is created automatically when the application starts if it does not already exist. A new `courses.json` file initially contains:

```json
[]
```

## Installation

### 1. Clone or download the project

If the project is hosted in a Git repository, clone it:

```bash
git clone https://github.com/your-username/codecrafthub.git
```

Move into the project directory:

```bash
cd codecrafthub
```

If you downloaded the project as a ZIP file, extract it and open a terminal inside the extracted folder.

### 2. Create a virtual environment

A virtual environment keeps this project's packages separate from other Python projects.

On macOS or Linux:

```bash
python3 -m venv venv
```

On Windows:

```bash
python -m venv venv
```

### 3. Activate the virtual environment

* **macOS or Linux:**

  ```bash
  source venv/bin/activate
  ```
* **Windows Command Prompt:**

  ```cmd
  venv\Scripts\activate
  ```
* **Windows PowerShell:**

  ```powershell
  venv\Scripts\Activate.ps1
  ```

After activation, your terminal may show `(venv)` at the beginning of the command line.

### 4. Install dependencies

Install Flask using the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

If `pip` is not available, try:

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file should contain:

```text
Flask
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

On some systems, use:

```bash
python3 app.py
```

You should see output similar to:

```text
Using data file: /path/to/codecrafthub/courses.json
 * Running on http://127.0.0.1:5000
```

The API is now available at:

```text
http://127.0.0.1:5000
```

Keep the terminal running while testing the API. To stop the server, press `Ctrl + C`.

## API Overview

* **Base URL:** `http://127.0.0.1:5000`
* **Course collection endpoint:** `/api/courses`

### Available Endpoints

| HTTP Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/courses` | Create a new course |
| `GET` | `/api/courses` | Get all courses |
| `GET` | `/api/courses/<id>` | Get one course |
| `PUT` | `/api/courses/<id>` | Update a course |
| `DELETE` | `/api/courses/<id>` | Delete a course |

The `<id>` value is replaced with a course ID, such as `/api/courses/1`.

## Course Data Format

A course contains the following fields:

```json
{
  "id": 1,
  "name": "REST API Basics",
  "description": "Learn the fundamentals of REST APIs.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-12-17T12:00:00.000000Z"
}
```

### Course Fields

| Field | Required from client? | Description |
| :--- | :--- | :--- |
| `id` | No | Automatically generated numeric ID |
| `name` | Yes | Name of the course |
| `description` | Yes | Description of what the course teaches |
| `target_date` | Yes | Target completion date using `YYYY-MM-DD` |
| `status` | Yes | `Not Started`, `In Progress`, or `Completed` |
| `created_at` | No | Automatically generated creation timestamp |

Do not include `id` or `created_at` when creating or updating a course. The application generates and manages those values.

## API Documentation

The following examples use `curl`. You can also use Postman, Insomnia, or a frontend application to call these endpoints.

### 1. Create a course

**Request:** `POST /api/courses`

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "REST API Basics",
    "description": "Learn HTTP methods, JSON, status codes, and REST API design.",
    "target_date": "2026-04-30",
    "status": "Not Started"
  }'
```

**Successful response:** `201 Created`

```json
{
  "id": 1,
  "name": "REST API Basics",
  "description": "Learn HTTP methods, JSON, status codes, and REST API design.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-12-17T12:00:00.000000Z"
}
```

The `created_at` value will be different each time because it is generated automatically.

### 2. Get all courses

**Request:** `GET /api/courses`

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses
```

**Successful response:** `200 OK`

```json
[
  {
    "id": 1,
    "name": "REST API Basics",
    "description": "Learn HTTP methods, JSON, status codes, and REST API design.",
    "target_date": "2026-04-30",
    "status": "Not Started",
    "created_at": "2026-12-17T12:00:00.000000Z"
  }
]
```

If there are no courses, the response is:

```json
[]
```

### 3. Get one course

Replace `1` with the ID of the course you want to retrieve.

**Request:** `GET /api/courses/1`

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

**Successful response:** `200 OK`

```json
{
  "id": 1,
  "name": "REST API Basics",
  "description": "Learn HTTP methods, JSON, status codes, and REST API design.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-12-17T12:00:00.000000Z"
}
```

### 4. Update a course

The application uses `PUT` to replace the editable course information. A `PUT` request must include all required fields:

* `name`
* `description`
* `target_date`
* `status`

The course ID and `created_at` timestamp are preserved.

**Request:** `PUT /api/courses/1`

```bash
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "REST API Fundamentals",
    "description": "Learn HTTP methods, JSON, status codes, and REST API design in more detail.",
    "target_date": "2026-05-30",
    "status": "In Progress"
  }'
```

**Successful response:** `200 OK`

```json
{
  "id": 1,
  "name": "REST API Fundamentals",
  "description": "Learn HTTP methods, JSON, status codes, and REST API design in more detail.",
  "target_date": "2026-05-30",
  "status": "In Progress",
  "created_at": "2026-12-17T12:00:00.000000Z"
}
```

### 5. Delete a course

Replace `1` with the ID of the course to delete.

**Request:** `DELETE /api/courses/1`

```bash
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

**Successful response:** `200 OK`

```json
{
  "message": "Course with ID 1 was deleted."
}
```

## HTTP Status Codes

CodeCraftHub uses common HTTP status codes:

| Status | Meaning |
| :--- | :--- |
| `200 OK` | Request completed successfully |
| `201 Created` | A new course was created |
| `400 Bad Request` | Request data is missing or invalid |
| `404 Not Found` | Course or endpoint was not found |
| `405 Method Not Allowed` | HTTP method is not supported for the endpoint |
| `500 Internal Server Error` | A server or file storage error occurred |

## Error Handling Examples

### Missing required fields

This request is missing `name`:

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "description": "This course does not have a name.",
    "target_date": "2026-06-01",
    "status": "Not Started"
  }'
```

Expected response (`400 Bad Request`):

```json
{
  "error": "Missing required fields: name"
}
```

### Invalid status

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Status Course",
    "description": "This course uses an invalid status.",
    "target_date": "2026-06-01",
    "status": "Started"
  }'
```

Expected response (`400 Bad Request`):

```json
{
  "error": "'status' must be one of: Not Started, In Progress, Completed."
}
```

### Invalid date format

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Date Course",
    "description": "This course uses an invalid date format.",
    "target_date": "30-04-2026",
    "status": "Not Started"
  }'
```

Expected response (`400 Bad Request`):

```json
{
  "error": "'target_date' must use the format YYYY-MM-DD."
}
```

### Course not found

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses/9999
```

Expected response (`404 Not Found`):

```json
{
  "error": "Course with ID 9999 was not found."
}
```

### Invalid JSON

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid JSON Course",
    "description": "This request is not valid JSON."
  '
```

Expected response (`400 Bad Request`):

```json
{
  "error": "Request body must contain valid JSON."
}
```

## Testing the API

### Quick manual test sequence

Run the following commands while the Flask application is running.

1. **Create a course**

   ```bash
   curl -i -X POST http://127.0.0.1:5000/api/courses \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Python Fundamentals",
       "description": "Learn Python variables, functions, and classes.",
       "target_date": "2026-06-30",
       "status": "Not Started"
     }'
   ```

   The created course should receive ID `1` if the file was empty.

2. **View all courses**

   ```bash
   curl -i http://127.0.0.1:5000/api/courses
   ```

3. **View course `1`**

   ```bash
   curl -i http://127.0.0.1:5000/api/courses/1
   ```

4. **Update course `1`**

   ```bash
   curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Python Fundamentals",
       "description": "Learn Python variables, functions, classes, and file handling.",
       "target_date": "2026-07-15",
       "status": "In Progress"
     }'
   ```

5. **Delete course `1`**

   ```bash
   curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
   ```

6. **Confirm deletion**

   ```bash
   curl -i http://127.0.0.1:5000/api/courses/1
   ```

   The final request should return a `404 Not Found` response.

### Testing with Postman

You can also test the API with Postman.

1. Open Postman.
2. Select an HTTP method such as `POST`.
3. Enter the request URL: `http://127.0.0.1:5000/api/courses`
4. Select the **Body** tab.
5. Select **raw**.
6. Select **JSON** from the format dropdown.
7. Enter:

   ```json
   {
     "name": "Flask Fundamentals",
     "description": "Learn how to build APIs with Flask.",
     "target_date": "2026-08-01",
     "status": "Not Started"
   }
   ```
8. Click **Send**.

For `GET` requests, no request body is needed.

## JSON File Storage

Course data is stored in `courses.json`.

Example file contents:

```json
[
  {
    "id": 1,
    "name": "REST API Basics",
    "description": "Learn HTTP methods and REST API design.",
    "target_date": "2026-04-30",
    "status": "Not Started",
    "created_at": "2026-12-17T12:00:00.000000Z"
  }
]
```

The application:

1. Creates the file if it does not exist.
2. Reads the file when retrieving or changing courses.
3. Writes the updated course list back to the file.
4. Stores all course records as a JSON array.

To reset all course data, stop the application and replace the contents of `courses.json` with:

```json
[]
```

Be careful when editing `courses.json` manually. Invalid JSON can prevent the application from reading the file.

## Troubleshooting

### Flask is not installed

**Problem:** You see an error such as:

```text
ModuleNotFoundError: No module named 'flask'
```

**Solution:** Activate your virtual environment and install the dependencies:

```bash
pip install -r requirements.txt
```

You can also install Flask directly:

```bash
pip install Flask
```

### The `python` command does not work

**Problem:** Your system cannot find the `python` command.\
**Solution:** Try `python3 app.py`. On Windows, try `py app.py`.

### The virtual environment will not activate on PowerShell

**Problem:** PowerShell displays a script execution policy error.\
**Solution:** Open PowerShell as a user and run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate the environment again:

```powershell
venv\Scripts\Activate.ps1
```

### Port 5000 is already in use

**Problem:** Another application is already using port `5000`.\
**Solution:** Stop the other application or change the port in `app.py`:

```python
app.run(debug=True, port=5001)
```

Then use `http://127.0.0.1:5001` for your API requests.

### `curl` cannot connect to the server

**Problem:** You receive an error similar to:

```text
Failed to connect to 127.0.0.1 port 5000
```

**Possible solutions:**

1. Make sure the Flask application is running: `python app.py`
2. Check that you are using the correct port.
3. Check that the URL is exactly `http://127.0.0.1:5000`.
4. Make sure you did not close the terminal running Flask.

### The API returns a `400 Bad Request`

Check that:

* The request body is valid JSON.
* The `Content-Type` header is included.
* All required fields are present.
* `target_date` uses `YYYY-MM-DD`.
* `status` is exactly one of the allowed values (`Not Started`, `In Progress`, `Completed`).
* Text fields are not empty.

### The API returns a `404 Not Found`

Check that:

* The URL is correct.
* The course ID exists.
* You are using the correct route format:
  * **Correct:** `http://127.0.0.1:5000/api/courses/1`
  * **Incorrect:** `http://127.0.0.1:5000/api/course/1`

The course-specific route uses `/courses/<id>`, not `/course/<id>`.

### `courses.json` cannot be read or written

Possible causes include:

* The file does not have the correct permissions.
* The file contains invalid JSON.
* The application does not have permission to access the directory.
* Another process is locking the file.

First, check the file contents. A valid empty file should contain `[]`. If necessary, stop the application, reset the file to `[]`, and restart the application.

### `courses.json` was not created

The application creates `courses.json` when it starts. Check that:

1. You started the application with `python app.py`.
2. You are looking in the same directory as `app.py`.
3. The application has permission to write files in that directory.

### Course IDs do not start at 1

Course IDs start at `1` when `courses.json` is empty. The next ID is generated from the highest existing ID. For example, if the file contains IDs `1` and `2`, the next course receives ID `3`. Deleting a course does not reuse its ID, which prevents IDs from unexpectedly referring to different courses.

## REST API Concepts Demonstrated

### Resources

A course is a resource managed by the API.

* Collection of courses: `/api/courses`
* Specific course: `/api/courses/1`

### HTTP Methods

| Method | Meaning |
| :--- | :--- |
| `POST` | Create a new resource |
| `GET` | Read one or more resources |
| `PUT` | Update an existing resource |
| `DELETE` | Remove a resource |

### JSON

JSON is used for sending and receiving course data. Example JSON object:

```json
{
  "name": "Flask Fundamentals",
  "description": "Learn Flask routing and request handling.",
  "target_date": "2026-08-01",
  "status": "Not Started"
}
```

### HTTP Status Codes

| Code | Meaning |
| :--- | :--- |
| `201 Created` | A course was successfully created |
| `200 OK` | A request succeeded |
| `400 Bad Request` | The submitted data is invalid |
| `404 Not Found` | The requested course does not exist |
| `500 Server Error` | Something went wrong on the server |

## Limitations

This project intentionally uses a JSON file instead of a database to keep the code easy to understand.

For a larger or production application, consider adding:

* A database such as SQLite or PostgreSQL
* Authentication and user accounts
* Multiple users and separate course lists
* Automated tests with `pytest`
* Input rate limiting