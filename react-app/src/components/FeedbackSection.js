import React from "react";
import { Card } from "react-bootstrap";
import ReactMarkdown from "react-markdown";

function FeedbackSection({ evaluation, followUps }) {
  return (
    <div className="feedback-section">
      {evaluation && (
        <Card className="mb-4">
          <Card.Header>
            <h4 className="mb-0">🎯 AI Senior Engineer Feedback</h4>
          </Card.Header>
          <Card.Body>
            <div className="evaluation-content">
              <ReactMarkdown>{evaluation}</ReactMarkdown>
            </div>
          </Card.Body>
        </Card>
      )}

      {followUps && (
        <Card className="mb-4">
          <Card.Header>
            <h4 className="mb-0">❓ Follow-up Questions</h4>
          </Card.Header>
          <Card.Body>
            <div className="followup-content">
              <ReactMarkdown>{followUps}</ReactMarkdown>
            </div>
          </Card.Body>
        </Card>
      )}
    </div>
  );
}

export default FeedbackSection;
