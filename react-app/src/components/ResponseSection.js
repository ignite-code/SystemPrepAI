import React, { useState } from "react";
import {
  Card,
  Button,
  Form,
  Nav,
  Tab,
  Row,
  Col,
  Spinner,
} from "react-bootstrap";

function ResponseSection({
  response,
  diagramDescription,
  onResponseChange,
  onDiagramChange,
  onGetFeedback,
  onGetFollowUp,
  onSaveSession,
  loadingStates,
}) {
  const [activeTab, setActiveTab] = useState("response");

  return (
    <Card className="interview-card">
      <Card.Body>
        <h3>✍️ Your Solution</h3>

        <Tab.Container activeKey={activeTab} onSelect={setActiveTab}>
          <Nav variant="tabs" className="response-tabs mb-3">
            <Nav.Item>
              <Nav.Link eventKey="response">💭 Written Response</Nav.Link>
            </Nav.Item>
            <Nav.Item>
              <Nav.Link eventKey="diagram">📊 Diagram Description</Nav.Link>
            </Nav.Item>
          </Nav>

          <Tab.Content>
            <Tab.Pane eventKey="response">
              <Form.Group>
                <Form.Label>Describe your system design approach:</Form.Label>
                <Form.Control
                  as="textarea"
                  rows={12}
                  value={response}
                  onChange={(e) => onResponseChange(e.target.value)}
                  placeholder={`Start with your approach:

1. Requirements Clarification:
   - What specific features do we need?
   - What's the expected scale?
   - Any constraints I should know about?

2. High-Level Architecture:
   - Main components and their relationships
   - Data flow between components
   - Technology stack choices

3. Detailed Design:
   - Database schema
   - API endpoints
   - Specific algorithms/data structures

4. Scalability & Reliability:
   - How to handle growth
   - Failure scenarios and mitigation
   - Monitoring and metrics

5. Trade-offs:
   - Alternative approaches considered
   - Why you chose this solution`}
                />
              </Form.Group>
            </Tab.Pane>

            <Tab.Pane eventKey="diagram">
              <Form.Group>
                <Form.Label>Describe your system diagram:</Form.Label>
                <Form.Control
                  as="textarea"
                  rows={8}
                  value={diagramDescription}
                  onChange={(e) => onDiagramChange(e.target.value)}
                  placeholder="e.g., Load Balancer -> API Gateway -> Microservices -> Database Cluster with read replicas"
                />
              </Form.Group>

              <Form.Group className="mt-3">
                <Form.Label>Or upload a system diagram (optional):</Form.Label>
                <Form.Control type="file" accept=".png,.jpg,.jpeg,.pdf" />
              </Form.Group>
            </Tab.Pane>
          </Tab.Content>
        </Tab.Container>

        <Row className="mt-3">
          <Col md={5}>
            <Button
              variant="primary"
              size="lg"
              className="w-100 btn-custom"
              onClick={onGetFeedback}
              disabled={loadingStates.evaluating}
            >
              {loadingStates.evaluating ? (
                <>
                  <Spinner size="sm" className="loading-spinner" />
                  Evaluating...
                </>
              ) : (
                "🎯 Get AI Feedback"
              )}
            </Button>
          </Col>
          <Col md={5}>
            <Button
              variant="outline-primary"
              size="lg"
              className="w-100 btn-custom"
              onClick={onGetFollowUp}
              disabled={loadingStates.followUp}
            >
              {loadingStates.followUp ? (
                <>
                  <Spinner size="sm" className="loading-spinner" />
                  Generating...
                </>
              ) : (
                "❓ Get Follow-up Questions"
              )}
            </Button>
          </Col>
          <Col md={2}>
            <Button
              variant="outline-success"
              size="lg"
              className="w-100 btn-custom"
              onClick={onSaveSession}
              title="Quick Save Current Session"
              disabled={loadingStates.saving}
            >
              {loadingStates.saving ? (
                <>
                  <Spinner size="sm" className="loading-spinner" />
                  💾
                </>
              ) : (
                "💾"
              )}
            </Button>
          </Col>
        </Row>
      </Card.Body>
    </Card>
  );
}

export default ResponseSection;
