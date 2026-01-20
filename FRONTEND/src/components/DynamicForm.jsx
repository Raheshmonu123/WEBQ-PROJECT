import React, { useState, useEffect } from 'react';
import axiosInstance from '../config/axiosConfig';
import FormField from './FormField';
import '../styles/DynamicForm.css';

const DynamicForm = ({ university }) => {
  const [fields, setFields] = useState([]);
  const [formData, setFormData] = useState({});
  const [loading, setLoading] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [errors, setErrors] = useState({});

  useEffect(() => {
    if (!university) {
      setFields([]);
      setFormData({});
      setError('');
      setSuccess('');
      setErrors({});
      return;
    }

    const fetchFields = async () => {
      setLoading(true);
      setError('');
      setSuccess('');
      try {
        const response = await axiosInstance.get(`/universities/${university.id}/fields/`);
        const fieldsList = response.data.fields || [];
        
        
        const sortedFields = fieldsList.sort((a, b) => a.order - b.order);
        setFields(sortedFields);
        
        
        const initialData = {};
        sortedFields.forEach((field) => {
          initialData[field.field_name] = '';
        });
        setFormData(initialData);
        setErrors({});
      } catch (err) {
        setError('Failed to fetch form fields. Please try again.');
        console.error('Error fetching fields:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchFields();
  }, [university]);

  const handleFieldChange = (fieldName, value) => {
    setFormData({
      ...formData,
      [fieldName]: value,
    });
    
    if (errors[fieldName]) {
      setErrors({
        ...errors,
        [fieldName]: '',
      });
    }
  };

  const validateForm = () => {
    const newErrors = {};
    fields.forEach((field) => {
      if (field.is_required && !formData[field.field_name]) {
        newErrors[field.field_name] = `${field.label} is required.`;
      }
    });
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      setError('Please fill in all required fields.');
      return;
    }

    setSubmitting(true);
    setError('');
    setSuccess('');

    try {
      
      const submitData = new FormData();
      submitData.append('university_id', university.id);

      
      Object.entries(formData).forEach(([key, value]) => {
        if (value instanceof File) {
          submitData.append(key, value);
        } else if (value) {
          submitData.append(key, value);
        }
      });

      await axiosInstance.post('/applications/submit/', submitData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setSuccess('Application submitted successfully!');
      setFormData({});
      setErrors({});
      
      
      const initialData = {};
      fields.forEach((field) => {
        initialData[field.field_name] = '';
      });
      setFormData(initialData);
    } catch (err) {
      
      if (err.response?.data) {
        const backendErrors = err.response.data;
        if (typeof backendErrors === 'object') {
          setErrors(backendErrors);
          setError('Please correct the errors below.');
        } else {
          setError(err.response.data.detail || 'Failed to submit application.');
        }
      } else {
        setError('An error occurred. Please try again.');
      }
      console.error('Error submitting form:', err);
    } finally {
      setSubmitting(false);
    }
  };

  if (!university) {
    return (
      <div className="dynamic-form-container">
        <p className="placeholder-message">Select a university to view the application form.</p>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="dynamic-form-container">
        <p className="loading-message">Loading form fields...</p>
      </div>
    );
  }

  return (
    <div className="dynamic-form-container">
      <h2 className="form-title">{university.name} Application Form</h2>

      {error && <div className="alert alert-error">{error}</div>}
      {success && <div className="alert alert-success">{success}</div>}

      {fields.length === 0 ? (
        <p className="no-fields-message">No form fields available for this university.</p>
      ) : (
        <form onSubmit={handleSubmit} className="dynamic-form">
          {fields.map((field) => (
            <FormField
              key={field.id}
              field={field}
              value={formData[field.field_name]}
              onChange={handleFieldChange}
              errors={errors}
            />
          ))}
          <button
            type="submit"
            className="submit-button"
            disabled={submitting}
          >
            {submitting ? 'Submitting...' : 'Submit Application'}
          </button>
        </form>
      )}
    </div>
  );
};

export default DynamicForm;
