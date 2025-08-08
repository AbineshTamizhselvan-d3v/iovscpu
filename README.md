# I/O-bound vs CPU-bound Demo

This project is a FastAPI application designed to demonstrate the difference between I/O-bound and CPU-bound tasks. It provides endpoints that simulate these two types of operations.


## Endpoints

The application has the following endpoints:

*   `GET /`: A simple root endpoint that returns a welcome message.
*   `GET /simulated-io`: Simulates an I/O-bound operation by waiting for 2 seconds. This demonstrates how an application might wait for a database or an external API call to complete.
*   `GET /real-io`: Performs a real I/O-bound operation by making a GET request to `https://jsonplaceholder.typicode.com/posts/1`. This shows a more realistic example of an I/O-bound task.
