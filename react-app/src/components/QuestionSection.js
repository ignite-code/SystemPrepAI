import React from "react";
import { Card, Button, Spinner } from "react-bootstrap";

function QuestionSection({
  question,
  onGenerateQuestion,
  loading,
  interviewStarted,
}) {
  return (
    <Card className="interview-card">
      <Card.Body>
        <h3>📋 Interview Question</h3>

        <Button
          variant="primary"
          onClick={onGenerateQuestion}
          disabled={loading}
          className="btn-custom mb-3"
        >
          {loading ? (
            <>
              <Spinner size="sm" className="loading-spinner" />
              Generating...
            </>
          ) : (
            "📝 Generate New Question"
          )}
        </Button>

        {question ? (
          <>
            <h4>🎤 AI Interviewer Says:</h4>
            <div className="question-box">{question}</div>
          </>
        ) : interviewStarted ? (
          <div className="alert alert-info">
            📝 Click 'Generate New Question' to get your interview question!
          </div>
        ) : (
          <div className="alert alert-info">
            🚀 Click 'Start New Interview' in the sidebar to begin!
          </div>
        )}
      </Card.Body>
    </Card>
  );
}

export default QuestionSection;
