# API, REST APIs, HTTP, HTTP Methods, JSON

## API (Application Programming Interface)

An API is an application programming interface. It is a set of rules that allow programs to talk to each other. The developer creates the API on the server and allows the client to talk to it.

## REST API (Representational State Transfer)

REST determines how the API looks like. It is a set of rules that developers follow when they create their API. One of these rules states that you should be able to get a piece of data (called a resource) when you link to a specific URL.

Each URL is called a request while the data sent back to you is called a response.

### The anatomy of a request

It’s important to know that a request is made up of four things:

1. **The endpoint**

- The endpoint (or route) is the url you request for. It follows this structure: **root-endpoint/?**

- The root-endpoint is the starting point of the API you’re requesting from. The root-endpoint of Github’s API is https://api.github.com while the root-endpoint Twitter’s API is https://api.twitter.com.

2. **The method**

- The method is the type of request you send to the server. These methods provide meaning for the request you’re making. 

- They are used to perform four possible actions: Create, Read, Update and Delete (CRUD). You can choose from these five types: GET, POST, PUT, PATCH, DELETE

3. **The headers**

- Headers are used to provide information to both the client and server. It can be used for many purposes, such as authentication and providing information about the body content. HTTP Headers are property-value pairs that are separated by a colon. 

4. **The data (or body)**

- The data (sometimes called “body” or “message”) contains information you want to be sent to the server. This option is only used with POST, PUT, PATCH or DELETE requests.

## HTTP (Hyper Text Transfer Protocol)

HTTP is a protocol, or a definite set of rules, for accessing resources on the web. Resources could mean anything from HTML files to data from a database, photos, text, and so on.

These resources are made available to us via an API and we make requests to these APIs via HTTP protocol. It is a mechanism that allows the developers to request resources.

1. **HTTP GET Request**

We use GET to read or retrieve a resource. A successful GET returns a response containing the information you requested. In our weather app, we could use a GET to retrieve the current weather for a specific city.

2. **HTTP POST Request**

We use POST to create a new resource. A POST request requires a body in which you define the data of the entity to be created. A successful POST request would be a 200 response code. In our weather app, we could use a POST method to add weather data about a new city.

3. **HTTP PUT Request**

We use PUT to modify a resource. PUT updates the entire resource with data that is passed in the body payload. If there is no resource that matches the request, it will create a new resource. In our weather app, we could use PUT to update all weather data about a specific city.

4. **HTTP PATCH Request**

We use PATCH to modify a part of a resource. With PATCH, you only need to pass in the data that you want to update. In our weather app, we could use PATCH to update the rainfall for a specified day in a specified city.

5. **HTTP DELETE Request**

We use DELETE to delete a resource. In our weather app, we could use DELETE to delete a city we no longer wanted to track for some reason.

### HTTP Status Codes

HTTP status codes are three-digit numbers returned by a server to show the outcome of a client's request. They fall into five main classes based on their first digit. 

1. **1xx (Informational):** Indicates that the request is being processed.
2. **2xx (Success):** Confirms that the request was successful.
3. **3xx (Redirection):** Indicates that further action is required.
4. **4xx (Client Error):** Request contains an error or cannot be fulfilled by the client.
5. **5xx (Server Error):** Server failed to fulfill a valid request.

## JSON (Javascript Object Notation)

It is a text-based data format used for storing and transferring data, especially in web applications. 

Python supports working with JSON through a built-in package called json. To use it, we import the json module in our Python script. JSON data is written as key-value pairs inside curly braces {}, which makes it very similar to Python dictionaries.

### Reading a JSON file

Reading JSON in Python means retrieving JSON data from a file or string and converting it into Python objects like dictionaries or lists. This process is called deserialization. Python offers two main ways to read JSON data:
1. **json.load()**
2. **json.loads()**

### Writing a JSON file

Writing data to a JSON file in Python involves converting Python objects like dictionaries into JSON format and saving them to a file. This process is called serialization. Python offers two main ways to write JSON data:
1. **json.dump()**
2. **json.dumps()**

## Send API Keys in Headers

Sending an API key in HTTP headers is the industry-standard method for authenticating API requests securely without exposing sensitive credentials in the URL.

When an application (a script, mobile app, or tool like Postman) communicates with a server over HTTP, every request has two main parts: the body (the actual data being sent) and the headers (metadata about the request, like content type and authentication).

Instead of attaching your secret API key to the end of the web address (e.g., https://example.com), you tuck it inside the HTTP request headers as a key-value pair. The server inspects these headers before processing your request to verify who you are and what you are allowed to access.

--- 

*Notes | Day 33*