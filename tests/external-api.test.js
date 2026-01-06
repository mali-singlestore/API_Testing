const axios = require('axios');

// NOTE: These tests require internet access to external APIs.
// Skip them in environments without internet access by using describe.skip
// To run these tests: npm test -- external-api.test.js --testNamePattern="External API"

describe.skip('External API Testing Examples', () => {
  
  // Example: Testing JSONPlaceholder API (public test API)
  describe('JSONPlaceholder API Tests', () => {
    const baseURL = 'https://jsonplaceholder.typicode.com';
    
    it('should fetch posts from JSONPlaceholder', async () => {
      const response = await axios.get(`${baseURL}/posts`);
      
      expect(response.status).toBe(200);
      expect(Array.isArray(response.data)).toBe(true);
      expect(response.data.length).toBeGreaterThan(0);
    });

    it('should fetch a single post by ID', async () => {
      const response = await axios.get(`${baseURL}/posts/1`);
      
      expect(response.status).toBe(200);
      expect(response.data).toHaveProperty('userId');
      expect(response.data).toHaveProperty('id', 1);
      expect(response.data).toHaveProperty('title');
      expect(response.data).toHaveProperty('body');
    });

    it('should create a new post', async () => {
      const newPost = {
        title: 'Test Post',
        body: 'This is a test post',
        userId: 1
      };

      const response = await axios.post(`${baseURL}/posts`, newPost);
      
      expect(response.status).toBe(201);
      expect(response.data).toHaveProperty('id');
      expect(response.data.title).toBe(newPost.title);
    });

    it('should handle errors for invalid endpoints', async () => {
      try {
        await axios.get(`${baseURL}/invalid-endpoint`);
      } catch (error) {
        expect(error.response.status).toBe(404);
      }
    });

    it('should verify response headers', async () => {
      const response = await axios.get(`${baseURL}/posts/1`);
      
      expect(response.headers).toHaveProperty('content-type');
      expect(response.headers['content-type']).toMatch(/application\/json/);
    });

    it('should measure response time', async () => {
      const startTime = Date.now();
      await axios.get(`${baseURL}/posts`);
      const endTime = Date.now();
      const responseTime = endTime - startTime;
      
      // Response should be under 5 seconds
      expect(responseTime).toBeLessThan(5000);
    });
  });

  // Example: Testing with query parameters
  describe('Query Parameters Tests', () => {
    const baseURL = 'https://jsonplaceholder.typicode.com';

    it('should filter posts by userId', async () => {
      const response = await axios.get(`${baseURL}/posts`, {
        params: { userId: 1 }
      });
      
      expect(response.status).toBe(200);
      expect(Array.isArray(response.data)).toBe(true);
      response.data.forEach(post => {
        expect(post.userId).toBe(1);
      });
    });
  });

  // Example: Testing with custom headers
  describe('Custom Headers Tests', () => {
    const baseURL = 'https://jsonplaceholder.typicode.com';

    it('should send custom headers with request', async () => {
      const response = await axios.get(`${baseURL}/posts/1`, {
        headers: {
          'Custom-Header': 'test-value',
          'Accept': 'application/json'
        }
      });
      
      expect(response.status).toBe(200);
    });
  });
});
