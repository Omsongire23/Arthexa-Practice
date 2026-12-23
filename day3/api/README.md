# Day 3 - HTTP, APIs and JSON

## Objective

Understand client-server communication, HTTP requests,
REST APIs, JSON parsing and exception handling.

## Technologies Used

- Python 3
- Postman
- Ubuntu Terminal
- curl
- urllib
- JSON

## APIs Used

### 1. GitHub REST API

Endpoint: https://api.github.com/users/octocat

- Fetched public GitHub user information.
- Extracted username, public repositories and creation date.
- Tested valid and invalid usernames.
- Handled HTTP 200 and 404 responses.

### 2. JokeAPI

Endpoint: https://v2.jokeapi.dev/joke/Programming?type=twopart&safe-mode

- Retrieved random programming jokes.
- Extracted category, question and answer.
- Processed dynamic JSON responses.

## Request, Response and API

A request is a message sent by a client to a server
to perform an operation.

A response is the result returned by the server
after processing the request.

An API defines how software applications communicate
and exchange information.

## Challenges Faced

The initial Official Joke API returned HTTP 503
Service Unavailable with an HTML error response.

## Solution

- Inspected the HTTP status and response body using Postman.
- Selected an alternative public API.
- Updated the JSON field names according to its documentation.
- Implemented exception handling for HTTP and network errors.

## How to Run

    python3 api_demo.py
    python3 joke_api.py

## Key Learnings

- HTTP request and response lifecycle
- REST API integration
- JSON parsing
- Positive and negative testing
- Exception handling
- Troubleshooting external API failures
