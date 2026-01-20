import React from 'react';
import FileInput from './FileInput';
import { FIELD_TYPES } from '../constants/fieldTypes';
import '../styles/FormField.css';

const FormField = ({ field, value, onChange, errors }) => {
  const fieldError = errors[field.field_name];

  const renderField = () => {
    switch (field.field_type) {
      case FIELD_TYPES.TEXT:
        return (
          <input
            type="text"
            name={field.field_name}
            value={value || ''}
            onChange={(e) => onChange(field.field_name, e.target.value)}
            placeholder={field.label}
            className={`form-input ${fieldError ? 'input-error' : ''}`}
          />
        );

      case FIELD_TYPES.NUMBER:
        return (
          <input
            type="number"
            name={field.field_name}
            value={value || ''}
            onChange={(e) => onChange(field.field_name, e.target.value)}
            placeholder={field.label}
            className={`form-input ${fieldError ? 'input-error' : ''}`}
          />
        );

      case FIELD_TYPES.EMAIL:
        return (
          <input
            type="email"
            name={field.field_name}
            value={value || ''}
            onChange={(e) => onChange(field.field_name, e.target.value)}
            placeholder={field.label}
            className={`form-input ${fieldError ? 'input-error' : ''}`}
          />
        );

      case FIELD_TYPES.DATE:
        return (
          <input
            type="date"
            name={field.field_name}
            value={value || ''}
            onChange={(e) => onChange(field.field_name, e.target.value)}
            className={`form-input ${fieldError ? 'input-error' : ''}`}
          />
        );

      case FIELD_TYPES.SELECT:
        return (
          <select
            name={field.field_name}
            value={value || ''}
            onChange={(e) => onChange(field.field_name, e.target.value)}
            className={`form-input ${fieldError ? 'input-error' : ''}`}
          >
            <option value="">-- Select {field.label} --</option>
            {field.options && Array.isArray(field.options) && field.options.map((option, idx) => (
              <option key={idx} value={option}>
                {option}
              </option>
            ))}
          </select>
        );

      case FIELD_TYPES.FILE:
        return (
          <FileInput
            field={field}
            value={value}
            onChange={onChange}
            error={fieldError}
          />
        );

      default:
        return null;
    }
  };

  return (
    <div className="form-group">
      <label className="form-label">
        {field.label}
        {field.is_required && <span className="required-indicator">*</span>}
      </label>
      {renderField()}
      {fieldError && <div className="error-message">{fieldError}</div>}
    </div>
  );
};

export default FormField;
