import axios from "axios";

const API_BASE_URL = "http://localhost:8000";
const AI_REQUEST_TIMEOUT_MS = 180000;

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});

export const apiService = {
  // Check if API is running
  async checkHealth() {
    try {
      const response = await api.get("/api/status");
      return response.data;
    } catch (error) {
      throw new Error(`Health check failed: ${error.message}`);
    }
  },

  // Generate a new interview question
  async generateQuestion(difficulty = "intermediate", domain = "general") {
    try {
      const response = await api.post("/api/generate-question", {
        difficulty,
        domain,
      });
      return response.data;
    } catch (error) {
      throw new Error(`Failed to generate question: ${error.message}`);
    }
  },

  // Get AI evaluation of the response
  async evaluateResponse(question, response, diagram_description = "") {
    try {
      const response_data = await api.post(
        "/api/evaluate",
        {
          question,
          response,
          diagram_description,
        },
        {
          timeout: AI_REQUEST_TIMEOUT_MS,
        },
      );
      return response_data.data;
    } catch (error) {
      const details = error.response?.data?.detail;
      throw new Error(
        `Failed to evaluate response: ${details || error.message}`,
      );
    }
  },

  // Get follow-up questions
  async getFollowUpQuestions(question, response, diagram_description = "") {
    try {
      const response_data = await api.post(
        "/api/follow-up",
        {
          question,
          response,
          diagram_description,
        },
        {
          timeout: AI_REQUEST_TIMEOUT_MS,
        },
      );
      return response_data.data;
    } catch (error) {
      const details = error.response?.data?.detail;
      throw new Error(
        `Failed to get follow-up questions: ${details || error.message}`,
      );
    }
  },

  // Save interview session
  async saveSession(sessionData) {
    try {
      const response = await api.post("/api/sessions", sessionData);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to save session: ${error.message}`);
    }
  },

  // Get all sessions
  async getSessions() {
    try {
      const response = await api.get("/api/sessions");
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get sessions: ${error.message}`);
    }
  },

  // Delete a session
  async deleteSession(sessionId) {
    try {
      const response = await api.delete(`/api/sessions/${sessionId}`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to delete session: ${error.message}`);
    }
  },

  // Get AI status
  async getAIStatus() {
    try {
      const response = await api.get("/api/status");
      return response.data;
    } catch (error) {
      // Return a default status if backend is not available
      return {
        connected: false,
        current_model: null,
        available_models: [],
      };
    }
  },

  // Test AI response
  async testAI() {
    try {
      const response = await api.post("/api/test-ai");
      return response.data;
    } catch (error) {
      throw new Error(`AI test failed: ${error.message}`);
    }
  },
};

export default apiService;
