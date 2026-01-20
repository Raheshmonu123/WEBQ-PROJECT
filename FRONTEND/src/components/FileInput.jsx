import React, { useState } from 'react';
import { ALLOWED_FILE_TYPES } from '../constants/fieldTypes';
import '../styles/FileInput.css';

const FileInput = ({ field, value, onChange, error }) => {
  const [fileName, setFileName] = useState(value?.name || '');
  const [fileSizeError, setFileSizeError] = useState('');

  const getAllowedMimeTypes = () => {
    if (!field.file_types || !Array.isArray(field.file_types)) {
      return Object.values(ALLOWED_FILE_TYPES);
    }
    return field.file_types.map((type) => ALLOWED_FILE_TYPES[type] || type).filter(Boolean);
  };

  const getMaxFileSize = () => {
    return field.max_file_size || 5; 
  };

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    setFileSizeError('');

    if (!file) {
      setFileName('');
      onChange(field.field_name, null);
      return;
    }

    
    const allowedMimeTypes = getAllowedMimeTypes();
    if (!allowedMimeTypes.includes(file.type)) {
      setFileSizeError(`Invalid file type. Allowed types: ${field.file_types?.join(', ') || 'PDF, DOCX, JPG, PNG'}`);
      setFileName('');
      e.target.value = '';
      return;
    }

    
    const maxSizeMB = getMaxFileSize();
    const maxSizeBytes = maxSizeMB * 1024 * 1024;
    if (file.size > maxSizeBytes) {
      setFileSizeError(`File size exceeds ${maxSizeMB}MB limit.`);
      setFileName('');
      e.target.value = '';
      return;
    }

    setFileName(file.name);
    onChange(field.field_name, file);
  };

  const acceptedExtensions = field.file_types
    ? field.file_types.map((type) => {
        switch (type) {
          case 'pdf':
            return '.pdf';
          case 'docx':
            return '.docx';
          case 'jpg':
            return '.jpg,.jpeg';
          case 'png':
            return '.png';
          default:
            return '';
        }
      }).join(',')
    : '.pdf,.docx,.jpg,.jpeg,.png';

  return (
    <div className="file-input-wrapper">
      <input
        type="file"
        name={field.field_name}
        onChange={handleFileChange}
        accept={acceptedExtensions}
        className={`file-input ${error || fileSizeError ? 'input-error' : ''}`}
      />
      {fileName && <div className="file-name">{fileName}</div>}
      {fileSizeError && <div className="error-message">{fileSizeError}</div>}
    </div>
  );
};

export default FileInput;
