import React, { useState } from 'react';
import UniversitySelector from './components/UniversitySelector';
import DynamicForm from './components/DynamicForm';
import './App.css';

function App() {
  const [selectedUniversity, setSelectedUniversity] = useState(null);

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>University Application Portal</h1>
        <p className="app-subtitle">Submit your application to your chosen university</p>
      </header>

      <main className="app-main">
        <div className="selector-section">
          <UniversitySelector
            onUniversitySelect={setSelectedUniversity}
            selectedUniversity={selectedUniversity}
          />
        </div>

        <div className="form-section">
          <DynamicForm university={selectedUniversity} />
        </div>
      </main>

      <footer className="app-footer">
        <p>&copy; 2026 University Applications. All rights reserved.</p>
      </footer>
    </div>
  );
}

export default App;
