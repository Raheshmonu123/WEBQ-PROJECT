from django.db import models


class University(models.Model):
    
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name_plural = 'Universities'

    def __str__(self):
        return self.name


class ApplicationField(models.Model):
    
    FIELD_TYPE_CHOICES = [
        ('text', 'Text'),
        ('number', 'Number'),
        ('email', 'Email'),
        ('select', 'Select'),
        ('date', 'Date'),
        ('file', 'File'),
    ]

    id = models.AutoField(primary_key=True)
    university = models.ForeignKey(
        University, 
        on_delete=models.CASCADE, 
        related_name='fields'
    )
    label = models.CharField(max_length=255)
    field_name = models.CharField(max_length=255)
    field_type = models.CharField(
        max_length=10, 
        choices=FIELD_TYPE_CHOICES
    )
    is_required = models.BooleanField(default=True)
    options = models.JSONField(null=True, blank=True, help_text="For dropdown values")
    file_types = models.JSONField(null=True, blank=True, help_text="Allowed file extensions")
    max_file_size = models.IntegerField(null=True, blank=True, help_text="File size in MB")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        unique_together = ('university', 'field_name')
        verbose_name_plural = 'Application Fields'

    def __str__(self):
        return f"{self.university.name} - {self.label}"


class ApplicationSubmission(models.Model):
    id = models.AutoField(primary_key=True)
    university = models.ForeignKey(
        University, 
        on_delete=models.CASCADE,
        related_name='submissions'
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name_plural = 'Application Submissions'

    def __str__(self):
        return f"{self.university.name} - {self.submitted_at}"


class ApplicationFieldValue(models.Model):
    
    id = models.AutoField(primary_key=True)
    submission = models.ForeignKey(
        ApplicationSubmission,
        on_delete=models.CASCADE,
        related_name='field_values'
    )
    application_field = models.ForeignKey(
        ApplicationField,
        on_delete=models.CASCADE
    )
    value = models.TextField(null=True, blank=True)
    file = models.FileField(
        upload_to='applications/',
        null=True,
        blank=True
    )

    class Meta:
        unique_together = ('submission', 'application_field')
        verbose_name_plural = 'Application Field Values'

    def __str__(self):
        return f"{self.submission.id} - {self.application_field.label}"
