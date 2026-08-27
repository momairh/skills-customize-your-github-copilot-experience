# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build a REST API using the FastAPI framework, practicing route creation, path/query parameters, request validation with Pydantic models, and returning JSON responses.

## 📝 Tasks

### 🛠️	Create Your First Endpoint

#### Description
Set up a basic FastAPI application with a root endpoint that returns a welcome message.

#### Requirements
Completed program should:

- Create a FastAPI app instance
- Define a `GET /` route that returns a JSON message
- Run correctly with `uvicorn` and be viewable in a browser or via `/docs`
- Example response:
  ```json
  {"message": "Welcome to the Task API"}
  ```

### 🛠️	Add Path and Query Parameters

#### Description
Write a `GET /items/{item_id}` endpoint that accepts a path parameter and an optional query parameter.

#### Requirements
Completed program should:

- Accept `item_id` as an integer path parameter
- Accept an optional query parameter `q` (string)
- Return a JSON object containing `item_id` and `q` (if provided)
- Example usage:
  `GET /items/5?q=book` returns `{"item_id": 5, "q": "book"}`

### 🛠️	Validate Requests with Pydantic

#### Description
Create a `POST /items` endpoint that accepts a JSON request body defined by a Pydantic model.

#### Requirements
Completed program should:

- Define a Pydantic model `Item` with fields `name` (str) and `price` (float)
- Accept a POST request body matching the `Item` model
- Return the created item back in the response with a `201` status code
- Reject requests with invalid or missing fields with an automatic validation error

### 🛠️	Handle Errors Gracefully (Stretch Goal)

#### Description
Add an endpoint `GET /items/{item_id}/details` that raises a proper error when an item isn't found.

#### Requirements
Completed program should:

- Use an in-memory list or dictionary to store items
- Return a `404` status code with `HTTPException` when the requested `item_id` doesn't exist
- Return the item details with a `200` status code when found
