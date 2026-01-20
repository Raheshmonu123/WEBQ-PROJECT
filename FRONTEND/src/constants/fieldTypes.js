export const FIELD_TYPES = {
  TEXT: 'text',
  NUMBER: 'number',
  EMAIL: 'email',
  SELECT: 'select',
  DATE: 'date',
  FILE: 'file',
};

export const FIELD_TYPE_LABELS = {
  text: 'Text Input',
  number: 'Number Input',
  email: 'Email Input',
  select: 'Dropdown',
  date: 'Date Picker',
  file: 'File Upload',
};

export const ALLOWED_FILE_TYPES = {
  pdf: 'application/pdf',
  docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  jpg: 'image/jpeg',
  png: 'image/png',
};

export const FILE_TYPE_EXTENSIONS = {
  'application/pdf': '.pdf',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
  'image/jpeg': '.jpg,.jpeg',
  'image/png': '.png',
};
