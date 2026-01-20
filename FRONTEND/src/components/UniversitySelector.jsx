import React, { useState, useEffect } from 'react';
import axiosInstance from '../config/axiosConfig';
import '../styles/UniversitySelector.css';

const UniversitySelector = ({ onUniversitySelect, selectedUniversity }) => {
  const [universities, setUniversities] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchUniversities = async () => {
      setLoading(true);
      setError('');
      try {
        const response = await axiosInstance.get('/universities/');
        setUniversities(response.data.results || response.data);
      } catch (err) {
        setError('Failed to fetch universities. Please try again.');
        console.error('Error fetching universities:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchUniversities();
  }, []);

  const handleSelectChange = (e) => {
    const universityId = e.target.value;
    if (universityId) {
      const selected = universities.find((uni) => uni.id.toString() === universityId);
      onUniversitySelect(selected);
    } else {
      onUniversitySelect(null);
    }
  };

  return (
    <div className="university-selector-container">
      <label htmlFor="university-select" className="selector-label">
        Select University
      </label>
      {loading && <p className="loading-message">Loading universities...</p>}
      {error && <p className="error-message">{error}</p>}
      <select
        id="university-select"
        onChange={handleSelectChange}
        value={selectedUniversity?.id || ''}
        className="university-select"
        disabled={loading}
      >
        <option value="">-- Choose a University --</option>
        {universities.map((university) => (
          <option key={university.id} value={university.id}>
            {university.name} - {university.location}
          </option>
        ))}
      </select>
    </div>
  );
};

export default UniversitySelector;
