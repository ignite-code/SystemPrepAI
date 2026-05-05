import React, { useState, useEffect } from "react";
import { Card, Button, ProgressBar } from "react-bootstrap";

function TimerSection({ timeStarted, timeLimit }) {
  const [timeRemaining, setTimeRemaining] = useState(0);
  const [expired, setExpired] = useState(false);

  useEffect(() => {
    if (!timeStarted || timeLimit === 0) return;

    const interval = setInterval(() => {
      const elapsed = (Date.now() - new Date(timeStarted).getTime()) / 1000;
      const remaining = Math.max(0, timeLimit * 60 - elapsed);
      setTimeRemaining(remaining);

      if (remaining <= 0 && !expired) {
        setExpired(true);
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [timeStarted, timeLimit, expired]);

  const formatTime = (seconds) => {
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = Math.floor(seconds % 60);
    return `${minutes}:${remainingSeconds.toString().padStart(2, "0")}`;
  };

  const getTimerClass = () => {
    if (timeRemaining <= 0) return "timer-display timer-expired";
    if (timeRemaining < 300) return "timer-display timer-warning"; // Less than 5 minutes
    return "timer-display";
  };

  const refreshTimer = () => {
    // Force a re-render
    setTimeRemaining((prev) => prev);
  };

  if (!timeStarted) {
    return (
      <Card className="timer-container">
        <Card.Body>
          <div className="text-muted">
            ⏰ Timer will start when you begin a new interview
          </div>
        </Card.Body>
      </Card>
    );
  }

  if (timeLimit === 0) {
    return (
      <Card className="timer-container">
        <Card.Body>
          <div className="text-muted">⏰ No time limit set</div>
        </Card.Body>
      </Card>
    );
  }

  return (
    <Card className="timer-container">
      <Card.Body>
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <div style={{ flex: 1 }}>
            <div
              style={{
                fontSize: "16px",
                fontWeight: "bold",
                color: "#666",
                marginBottom: "8px",
                textAlign: "center",
              }}
            >
              ⏰ Time Remaining
            </div>
            <div className={getTimerClass()}>
              {timeRemaining <= 0 ? "⏰ Time's Up!" : formatTime(timeRemaining)}
            </div>
          </div>
          <div style={{ marginLeft: "10px" }}>
            <Button
              variant="outline-secondary"
              size="sm"
              onClick={refreshTimer}
              title="Refresh timer"
            >
              🔄
            </Button>
          </div>
        </div>

        {timeLimit > 0 && (
          <ProgressBar
            now={((timeLimit * 60 - timeRemaining) / (timeLimit * 60)) * 100}
            className="progress-custom"
            variant={timeRemaining < 300 ? "warning" : "primary"}
          />
        )}

        {timeRemaining < 300 && timeRemaining > 0 && (
          <div className="alert alert-warning mt-3 mb-0">
            ⚠️ Less than 5 minutes left!
          </div>
        )}

        {expired && (
          <div className="alert alert-danger mt-3 mb-0">⏰ Time's Up!</div>
        )}
      </Card.Body>
    </Card>
  );
}

export default TimerSection;
