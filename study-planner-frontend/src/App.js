import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [goal, setGoal] = useState('');
  const [days, setDays] = useState(10);
  const [hoursPerDay, setHoursPerDay] = useState(3.0);
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    
    try {
      const response = await axios.post('http://localhost:8000/plan', {
        goal,
        days: parseInt(days),
        hours_per_day: parseFloat(hoursPerDay)
      });
      setPlan(response.data);
    } catch (err) {
      setError('Failed to generate study plan. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>AI Study Planner</h1>
        <p>Create personalized study plans with AI assistance</p>
      </header>

      <main className="main-content">
        <form onSubmit={handleSubmit} className="plan-form">
          <div className="form-group">
            <label htmlFor="goal">Study Goal:</label>
            <textarea
              id="goal"
              value={goal}
              onChange={(e) => setGoal(e.target.value)}
              placeholder="e.g., Learn Python programming from scratch and build a web application"
              required
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="days">Number of Days:</label>
              <input
                type="number"
                id="days"
                value={days}
                onChange={(e) => setDays(e.target.value)}
                min="1"
                max="30"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="hours">Hours per Day:</label>
              <input
                type="number"
                id="hours"
                value={hoursPerDay}
                onChange={(e) => setHoursPerDay(e.target.value)}
                min="0.5"
                max="12"
                step="0.5"
                required
              />
            </div>
          </div>

          <button type="submit" disabled={loading} className="submit-btn">
            {loading ? 'Generating Plan...' : 'Generate Study Plan'}
          </button>
        </form>

        {error && <div className="error-message">{error}</div>}

        {plan && (
          <div className="plan-results">
            <h2>Your Study Plan</h2>
            <div className="plan-overview">
              <h3>Overview</h3>
              <p>{plan.overview}</p>
            </div>

            <div className="plan-days">
              {plan.plan.map((day) => (
                <div key={day.day} className="day-card">
                  <h4>Day {day.day}</h4>
                  <div className="day-content">
                    <div className="topics">
                      <strong>Topics:</strong>
                      <ul>
                        {day.topics.map((topic, index) => (
                          <li key={index}>{topic}</li>
                        ))}
                      </ul>
                    </div>

                    <div className="tasks">
                      <strong>Tasks:</strong>
                      <ul>
                        {day.tasks.map((task, index) => (
                          <li key={index}>{task}</li>
                        ))}
                      </ul>
                    </div>

                    <div className="day-meta">
                      <span className="hours">⏰ {day.estimated_hours} hours</span>
                    </div>

                    {day.notes && (
                      <div className="notes">
                        <strong>Notes:</strong>
                        <p>{day.notes}</p>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
