import React, { useState } from "react";
import { Button, Form, Card } from "react-bootstrap";

function InterviewSetup({ onStartInterview, interviewStarted }) {
  const [settings, setSettings] = useState({
    difficulty: "intermediate",
    domain: "general",
    timeLimit: 30,
  });

  const handleStartInterview = () => {
    onStartInterview(settings);
  };

  const handleSettingChange = (field, value) => {
    setSettings((prev) => ({ ...prev, [field]: value }));
  };

  return (
    <Card className="mb-4">
      <Card.Header>
        <h5 className="mb-0">🔧 Interview Setup</h5>
      </Card.Header>
      <Card.Body>
        <Form>
          <Form.Group className="mb-3">
            <Form.Label>Experience Level:</Form.Label>
            <Form.Select
              value={settings.difficulty}
              onChange={(e) =>
                handleSettingChange("difficulty", e.target.value)
              }
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </Form.Select>
            <Form.Text className="text-muted">
              Choose based on your system design experience
            </Form.Text>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Focus Domain:</Form.Label>
            <Form.Select
              value={settings.domain}
              onChange={(e) => handleSettingChange("domain", e.target.value)}
            >
              <option value="general">General</option>
              <option value="distributed_systems">Distributed Systems</option>
              <option value="web_services">Web Services</option>
              <option value="mobile_backend">Mobile Backend</option>
              <option value="data_intensive">Data Intensive</option>
            </Form.Select>
            <Form.Text className="text-muted">
              Choose your area of interest
            </Form.Text>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Time Limit (minutes): {settings.timeLimit}</Form.Label>
            <Form.Range
              min="0"
              max="60"
              value={settings.timeLimit}
              onChange={(e) =>
                handleSettingChange("timeLimit", parseInt(e.target.value))
              }
            />
            <Form.Text className="text-muted">
              Set interview duration from 0 to 60 minutes
            </Form.Text>
          </Form.Group>

          <Button
            variant="danger"
            size="lg"
            className="w-100 btn-custom"
            onClick={handleStartInterview}
          >
            🚀 Start New Interview
          </Button>
        </Form>
      </Card.Body>
    </Card>
  );
}

export default InterviewSetup;
