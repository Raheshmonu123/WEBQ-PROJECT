"""
Script to load sample data for testing the API
Run with: python manage.py shell < load_sample_data.py
"""

from applications.models import University, ApplicationField

# Create sample universities
harvard = University.objects.create(
    name="Harvard University",
    location="Cambridge, MA"
)

mit = University.objects.create(
    name="Massachusetts Institute of Technology",
    location="Cambridge, MA"
)

stanford = University.objects.create(
    name="Stanford University",
    location="Stanford, CA"
)

# Create application fields for Harvard
ApplicationField.objects.create(
    university=harvard,
    label="Full Name",
    field_name="full_name",
    field_type="text",
    is_required=True,
    order=1
)

ApplicationField.objects.create(
    university=harvard,
    label="Email Address",
    field_name="email",
    field_type="email",
    is_required=True,
    order=2
)

ApplicationField.objects.create(
    university=harvard,
    label="Date of Birth",
    field_name="dob",
    field_type="date",
    is_required=True,
    order=3
)

ApplicationField.objects.create(
    university=harvard,
    label="GPA",
    field_name="gpa",
    field_type="number",
    is_required=True,
    order=4
)

ApplicationField.objects.create(
    university=harvard,
    label="Degree Program",
    field_name="degree_program",
    field_type="select",
    is_required=True,
    options=["Undergraduate", "Graduate", "Professional"],
    order=5
)

ApplicationField.objects.create(
    university=harvard,
    label="Resume/CV",
    field_name="resume",
    field_type="file",
    is_required=True,
    file_types=["pdf", "doc", "docx"],
    max_file_size=5,
    order=6
)

ApplicationField.objects.create(
    university=harvard,
    label="Statement of Purpose",
    field_name="statement",
    field_type="text",
    is_required=False,
    order=7
)

# Create application fields for MIT
ApplicationField.objects.create(
    university=mit,
    label="First Name",
    field_name="first_name",
    field_type="text",
    is_required=True,
    order=1
)

ApplicationField.objects.create(
    university=mit,
    label="Last Name",
    field_name="last_name",
    field_type="text",
    is_required=True,
    order=2
)

ApplicationField.objects.create(
    university=mit,
    label="Contact Email",
    field_name="contact_email",
    field_type="email",
    is_required=True,
    order=3
)

ApplicationField.objects.create(
    university=mit,
    label="Portfolio/Website",
    field_name="portfolio_url",
    field_type="text",
    is_required=False,
    order=4
)

ApplicationField.objects.create(
    university=mit,
    label="Project Submission",
    field_name="project_file",
    field_type="file",
    is_required=True,
    file_types=["pdf", "zip", "py", "java"],
    max_file_size=10,
    order=5
)

print("Sample data loaded successfully!")
print(f"Created {University.objects.count()} universities")
print(f"Created {ApplicationField.objects.count()} application fields")
