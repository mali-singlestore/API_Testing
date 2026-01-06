# API Testing Framework

A comprehensive API testing framework built with Jest, Supertest, and Axios for testing both internal and external REST APIs.

## Features

- ✅ REST API testing with Supertest
- ✅ External API testing with Axios
- ✅ Comprehensive test coverage
- ✅ Sample API server included
- ✅ Jest test runner with coverage reports
- ✅ Example tests for all HTTP methods (GET, POST, PUT, DELETE)
- ✅ Request/Response validation
- ✅ Error handling tests
- ✅ Response time measurement

## Project Structure

```
API_Testing/
├── src/
│   ├── app.js          # Express API application
│   └── server.js       # Server entry point
├── tests/
│   ├── api.test.js     # Internal API tests (using Supertest)
│   └── external-api.test.js  # External API tests (using Axios)
├── jest.config.js      # Jest configuration
├── package.json        # Project dependencies and scripts
└── README.md          # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mali-singlestore/API_Testing.git
cd API_Testing
```

2. Install dependencies:
```bash
npm install
```

## Usage

### Running the Sample API Server

Start the Express server:
```bash
npm start
```

The server will run on `http://localhost:3000` by default.

### Available API Endpoints

#### Health Check
- `GET /health` - Check server health status

#### User Management
- `GET /api/users` - Get all users
- `GET /api/users/:id` - Get a specific user by ID
- `POST /api/users` - Create a new user
- `PUT /api/users/:id` - Update an existing user
- `DELETE /api/users/:id` - Delete a user

### Running Tests

Run all tests:
```bash
npm test
```

Run tests in watch mode:
```bash
npm run test:watch
```

Generate coverage report:
```bash
npm run test:coverage
```

## Test Examples

### Internal API Testing (Supertest)

The `tests/api.test.js` file contains tests for the sample Express API server:

- GET requests - Retrieving users
- POST requests - Creating new users
- PUT requests - Updating existing users
- DELETE requests - Removing users
- Error handling - 404 responses
- Validation - Required fields

### External API Testing (Axios)

The `tests/external-api.test.js` file demonstrates testing external APIs:

- HTTP methods (GET, POST)
- Query parameters
- Custom headers
- Response validation
- Error handling
- Response time measurement

**Note:** External API tests are skipped by default (using `describe.skip`) because they require internet access. To enable them in environments with internet access, remove the `.skip` from `describe.skip` in the test file.

## Writing Your Own Tests

### Example: Testing a GET endpoint

```javascript
const request = require('supertest');
const app = require('../src/app');

describe('GET /api/users', () => {
  it('should return all users', async () => {
    const response = await request(app)
      .get('/api/users')
      .expect('Content-Type', /json/)
      .expect(200);
    
    expect(response.body).toBeInstanceOf(Array);
  });
});
```

### Example: Testing with Axios

```javascript
const axios = require('axios');

describe('External API Test', () => {
  it('should fetch data', async () => {
    const response = await axios.get('https://api.example.com/data');
    
    expect(response.status).toBe(200);
    expect(response.data).toBeDefined();
  });
});
```

## Test Coverage

Run `npm run test:coverage` to generate a detailed coverage report. The report will be available in the `coverage/` directory.

## Configuration

### Jest Configuration (jest.config.js)

The Jest configuration includes:
- Node test environment
- Test file patterns
- Coverage collection
- 10-second test timeout

Modify `jest.config.js` to customize the testing behavior.

## Best Practices

1. **Organize tests by feature or endpoint**
2. **Use descriptive test names**
3. **Test both success and error scenarios**
4. **Validate response structure and data types**
5. **Keep tests independent and isolated**
6. **Use appropriate timeouts for external API calls**
7. **Clean up test data after tests run**

## Technologies Used

- **Node.js** - JavaScript runtime
- **Express** - Web application framework
- **Jest** - Testing framework
- **Supertest** - HTTP assertions for Express
- **Axios** - Promise-based HTTP client

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

ISC