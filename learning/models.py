from django.db import models

class User(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.full_name

class Resource(models.Model):

    STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('approved', 'Approved'),
    ('rejected', 'Rejected'),
]

    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    views = models.IntegerField(default=0)
    description = models.TextField()

    resource_file = models.FileField(
    upload_to='resources/',
    default='resources/default.pdf'
)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    uploaded_by = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Bookmark(models.Model):

    user_name = models.CharField(max_length=100)

    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.user_name

class Rating(models.Model):

    user_name = models.CharField(max_length=100)

    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    def __str__(self):
        return str(self.rating)

class Comment(models.Model):

    user_name = models.CharField(max_length=100)

    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE
    )

    comment= models.TextField()

    def __str__(self):
        return self.user_name
