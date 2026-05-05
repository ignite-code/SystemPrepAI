import React, { useState, useEffect } from "react";
import "bootstrap/dist/css/bootstrap.min.css";
import "./App.css";
import InterviewSetup from "./components/InterviewSetup";
import QuestionSection from "./components/QuestionSection";
import ResponseSection from "./components/ResponseSection";
import TimerSection from "./components/TimerSection";
import AIStatus from "./components/AIStatus";
import FeedbackSection from "./components/FeedbackSection";
import SessionHistory from "./components/SessionHistory";
import InterviewTips from "./components/InterviewTips";
import { apiService } from "./services/apiService";

function App() {
  const [interviewState, setInterviewState] = useState({
    started: false,
    timeStarted: null,
    timeLimit: 30,
    difficulty: "intermediate",
    domain: "general",
  });

  const [questionData, setQuestionData] = useState({
    currentQuestion: "",
    response: "",
    diagramDescription: "",
    evaluation: "",
    followUps: "",
  });

  const [aiStatus, setAiStatus] = useState({
    connected: false,
    model: "",
    availableModels: [],
  });

  const [sessions, setSessions] = useState([]);
  const [loadingStates, setLoadingStates] = useState({
    generating: false,
    evaluating: false,
    followUp: false,
    saving: false,
  });

  useEffect(() => {
    checkAIStatus();
    loadSessions();
  }, []);

  const checkAIStatus = async () => {
    try {
      const status = await apiService.getAIStatus();
      setAiStatus(status);
    } catch (error) {
      console.error("Failed to check AI status:", error);
    }
  };

  const loadSessions = async () => {
    try {
      const response = await apiService.getSessions();
      setSessions(response.sessions || []);
    } catch (error) {
      console.error("Failed to load sessions:", error);
    }
  };

  const startNewInterview = (settings) => {
    setInterviewState({
      started: true,
      timeStarted: null,
      timeLimit: settings.timeLimit,
      difficulty: settings.difficulty,
      domain: settings.domain,
    });

    // Clear previous data
    setQuestionData({
      currentQuestion: "",
      response: "",
      diagramDescription: "",
      evaluation: "",
      followUps: "",
    });
  };

  const generateQuestion = async () => {
    // Prevent multiple simultaneous calls
    if (loadingStates.generating) {
      return;
    }

    setLoadingStates((prev) => ({ ...prev, generating: true }));
    try {
      const response = await apiService.generateQuestion(
        interviewState.difficulty,
        interviewState.domain,
      );

      setQuestionData((prev) => ({
        ...prev,
        currentQuestion: response.question,
        evaluation: "",
        followUps: "",
      }));

      // Start timer when question is generated
      setInterviewState((prev) => ({
        ...prev,
        timeStarted: new Date(),
      }));
    } catch (error) {
      console.error("Failed to generate question:", error);
      alert("Failed to generate question. Please try again.");
    }
    setLoadingStates((prev) => ({ ...prev, generating: false }));
  };

  const getAIFeedback = async () => {
    if (!questionData.response || questionData.response.trim().length < 50) {
      alert("Please provide a more detailed solution (at least 50 characters)");
      return;
    }

    setLoadingStates((prev) => ({ ...prev, evaluating: true }));
    try {
      const response = await apiService.evaluateResponse(
        questionData.currentQuestion,
        questionData.response,
        questionData.diagramDescription,
      );

      setQuestionData((prev) => ({
        ...prev,
        evaluation: response.evaluation,
        followUps: "", // Clear follow-ups when getting fresh feedback
      }));
    } catch (error) {
      console.error("Failed to get AI feedback:", error);
      alert("Failed to get AI feedback. Please try again.");
    }
    setLoadingStates((prev) => ({ ...prev, evaluating: false }));
  };

  const getFollowUpQuestions = async () => {
    if (!questionData.response) {
      alert("Please provide your solution first");
      return;
    }

    setLoadingStates((prev) => ({ ...prev, followUp: true }));
    try {
      const response = await apiService.getFollowUpQuestions(
        questionData.currentQuestion,
        questionData.response,
        questionData.diagramDescription,
      );

      setQuestionData((prev) => ({
        ...prev,
        followUps: response.follow_ups,
      }));
    } catch (error) {
      console.error("Failed to generate follow-up questions:", error);
      alert("Failed to generate follow-up questions. Please try again.");
    }
    setLoadingStates((prev) => ({ ...prev, followUp: false }));
  };

  const saveCurrentSession = async () => {
    if (!questionData.currentQuestion || !questionData.response.trim()) {
      alert("Please complete your response first!");
      return;
    }

    setLoadingStates((prev) => ({ ...prev, saving: true }));
    try {
      const sessionData = {
        session_data: {
          question: questionData.currentQuestion,
          response: questionData.response,
          evaluation: questionData.evaluation,
          follow_ups: questionData.followUps,
          diagram_description: questionData.diagramDescription,
        },
      };

      await apiService.saveSession(sessionData);
      await loadSessions(); // Refresh sessions list
      alert("Session saved successfully!");
    } catch (error) {
      console.error("Failed to save session:", error);
      alert("Failed to save session. Please try again.");
    }
    setLoadingStates((prev) => ({ ...prev, saving: false }));
  };

  const deleteSession = async (sessionId) => {
    try {
      await apiService.deleteSession(sessionId);
      await loadSessions(); // Refresh sessions list
    } catch (error) {
      console.error("Failed to delete session:", error);
      alert("Failed to delete session. Please try again.");
    }
  };

  return (
    <div className="App">
      <div className="container-fluid">
        <div className="row">
          {/* Sidebar */}
          <div className="col-md-3 col-lg-2 sidebar">
            <InterviewSetup
              onStartInterview={startNewInterview}
              interviewStarted={interviewState.started}
            />
            <AIStatus status={aiStatus} onRefresh={checkAIStatus} />
          </div>

          {/* Main Content */}
          <div className="col-md-9 col-lg-10 main-content">
            <div className="row">
              <div className="col-lg-8">
                <div className="header">
                  <h1>🎯 AI System Design Interview Simulator</h1>
                  <p className="lead">
                    <strong>
                      Practice system design interviews with a local AI senior
                      engineer
                    </strong>
                  </p>
                  <ul className="feature-list">
                    <li>🚀 Powered by Ollama (No subscriptions needed!)</li>
                    <li>📊 Get realistic interview questions</li>
                    <li>🎯 Receive detailed feedback on your solutions</li>
                    <li>📈 Learn through progressive follow-ups</li>
                  </ul>
                </div>

                <QuestionSection
                  question={questionData.currentQuestion}
                  onGenerateQuestion={generateQuestion}
                  loading={loadingStates.generating}
                  interviewStarted={interviewState.started}
                />

                {questionData.currentQuestion && (
                  <ResponseSection
                    response={questionData.response}
                    diagramDescription={questionData.diagramDescription}
                    onResponseChange={(value) =>
                      setQuestionData((prev) => ({ ...prev, response: value }))
                    }
                    onDiagramChange={(value) =>
                      setQuestionData((prev) => ({
                        ...prev,
                        diagramDescription: value,
                      }))
                    }
                    onGetFeedback={getAIFeedback}
                    onGetFollowUp={getFollowUpQuestions}
                    onSaveSession={saveCurrentSession}
                    loadingStates={loadingStates}
                  />
                )}

                {(questionData.evaluation || questionData.followUps) && (
                  <FeedbackSection
                    evaluation={questionData.evaluation}
                    followUps={questionData.followUps}
                  />
                )}

                <SessionHistory
                  sessions={sessions}
                  onDeleteSession={deleteSession}
                />
              </div>

              <div className="col-lg-4">
                <TimerSection
                  timeStarted={interviewState.timeStarted}
                  timeLimit={interviewState.timeLimit}
                />
                <InterviewTips />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
