import React, { useState } from "react";
import { Card, Button, Collapse, Badge } from "react-bootstrap";
import ReactMarkdown from "react-markdown";

function SessionHistory({ sessions, onDeleteSession }) {
  const [openSessions, setOpenSessions] = useState({});

  const toggleSession = (sessionId) => {
    setOpenSessions((prev) => ({
      ...prev,
      [sessionId]: !prev[sessionId],
    }));
  };

  return (
    <Card className="interview-card">
      <Card.Header>
        <h4 className="mb-0">📚 Interview Session History</h4>
        {sessions.length > 0 && (
          <Badge bg="primary" className="ms-2">
            {sessions.length} Session(s)
          </Badge>
        )}
      </Card.Header>
      <Card.Body>
        {sessions.length === 0 ? (
          <div className="alert alert-info">
            No saved sessions yet. Complete an interview and save it!
          </div>
        ) : (
          sessions
            .slice()
            .reverse()
            .map((session) => (
              <div key={session.session_id} className="session-item">
                <div className="session-header">
                  <div>
                    <strong>Session {session.session_id}</strong>
                    <div className="text-muted small">{session.timestamp}</div>
                  </div>
                  <div>
                    <Button
                      variant="outline-primary"
                      size="sm"
                      onClick={() => toggleSession(session.session_id)}
                      className="me-2"
                    >
                      {openSessions[session.session_id] ? "▼" : "▶"}
                    </Button>
                    <Button
                      variant="outline-danger"
                      size="sm"
                      onClick={() => onDeleteSession(session.session_id)}
                    >
                      🗑️
                    </Button>
                  </div>
                </div>

                <Collapse in={openSessions[session.session_id]}>
                  <div className="session-content">
                    <div className="mb-3">
                      <strong>❓ Question:</strong>
                      <div className="mt-1 p-2 bg-light rounded">
                        {session.question}
                      </div>
                    </div>

                    <div className="mb-3">
                      <strong>✍️ Your Response:</strong>
                      <div className="mt-1 p-2 bg-light rounded">
                        {session.response.length > 300
                          ? session.response.substring(0, 300) + "..."
                          : session.response}
                      </div>
                    </div>

                    {session.evaluation && (
                      <div className="mb-3">
                        <strong>🎯 AI Feedback:</strong>
                        <div className="mt-1 p-2 bg-success bg-opacity-10 rounded">
                          <ReactMarkdown>{session.evaluation}</ReactMarkdown>
                        </div>
                      </div>
                    )}

                    {session.follow_ups && (
                      <div className="mb-3">
                        <strong>❓ Follow-up Questions:</strong>
                        <div className="mt-1 p-2 bg-warning bg-opacity-10 rounded">
                          <ReactMarkdown>{session.follow_ups}</ReactMarkdown>
                        </div>
                      </div>
                    )}

                    {session.diagram_description && (
                      <div className="mb-3">
                        <strong>📊 System Diagram Description:</strong>
                        <div className="mt-1 p-2 bg-info bg-opacity-10 rounded">
                          {session.diagram_description}
                        </div>
                      </div>
                    )}
                  </div>
                </Collapse>
              </div>
            ))
        )}
      </Card.Body>
    </Card>
  );
}

export default SessionHistory;
