import React from "react";
import { Card } from "react-bootstrap";

function InterviewTips() {
  const tips = [
    "Start with clarifying questions to understand requirements",
    "Begin with a high-level architecture overview",
    "Consider scalability, reliability, and performance",
    "Discuss trade-offs between different approaches",
    "Think about data storage and retrieval patterns",
    "Address security and privacy considerations",
    "Plan for monitoring and observability",
    "Consider cost optimization strategies",
  ];

  return (
    <Card className="tips-card">
      <Card.Header>
        <h4 className="mb-0">💡 Interview Tips</h4>
      </Card.Header>
      <Card.Body>
        <ul className="tips-list">
          {tips.map((tip, index) => (
            <li key={index}>💡 {tip}</li>
          ))}
        </ul>

        <div className="mt-3 p-3 bg-light rounded">
          <h6>🎯 Pro Tips:</h6>
          <ul className="mb-0">
            <li>Think out loud - explain your reasoning</li>
            <li>Ask clarifying questions early</li>
            <li>Start simple, then add complexity</li>
            <li>Consider real-world constraints</li>
          </ul>
        </div>
      </Card.Body>
    </Card>
  );
}

export default InterviewTips;
