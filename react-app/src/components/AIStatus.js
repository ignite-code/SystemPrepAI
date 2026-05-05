import React, { useState } from "react";
import { Card, Button, Collapse } from "react-bootstrap";
import { apiService } from "../services/apiService";

function AIStatus({ status, onRefresh }) {
  const [open, setOpen] = useState(false);
  const [testLoading, setTestLoading] = useState(false);
  const [testResult, setTestResult] = useState("");

  const handleTestAI = async () => {
    setTestLoading(true);
    setTestResult("");
    try {
      const response = await apiService.testAI();
      setTestResult(
        response.status === "success"
          ? `✅ AI Test: ${response.response}`
          : `❌ AI Test Failed: ${response.response}`,
      );
    } catch (error) {
      setTestResult(`❌ AI Test Error: ${error.message}`);
    }
    setTestLoading(false);
  };

  return (
    <Card className="status-card">
      <Card.Header>
        <h6 className="mb-0">🤖 AI Status</h6>
      </Card.Header>
      <Card.Body>
        {status.connected ? (
          <>
            <div className="status-connected">✅ Connected to Ollama</div>
            <div className="mb-2">🎯 Model: {status.current_model}</div>
            <Button
              variant="outline-primary"
              size="sm"
              onClick={handleTestAI}
              disabled={testLoading}
              className="w-100 mb-2"
            >
              {testLoading ? "Testing..." : "🧪 Test AI Response"}
            </Button>
            {testResult && (
              <div className="mt-2 small text-muted">{testResult}</div>
            )}
          </>
        ) : (
          <div className="status-disconnected">❌ Ollama Disconnected</div>
        )}

        <Button
          variant="outline-secondary"
          size="sm"
          onClick={() => setOpen(!open)}
          className="w-100 mt-2"
        >
          {open ? "keyboard_arrow_down" : "keyboard_arrow_right"} Available
          Models
        </Button>

        <Collapse in={open}>
          <div className="mt-2">
            {status.available_models && status.available_models.length > 0 ? (
              status.available_models.map((model, index) => (
                <div key={index} className="small text-muted">
                  • {model}
                </div>
              ))
            ) : (
              <div className="small text-muted">No models found</div>
            )}
          </div>
        </Collapse>
      </Card.Body>
    </Card>
  );
}

export default AIStatus;
