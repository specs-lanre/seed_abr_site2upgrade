import uuid
from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User


class AccountCreation(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    account_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    account_type = models.CharField(max_length=50)
    deposit = models.DecimalField(max_digits=12, decimal_places=2)
    date_of_birth = models.DateField()
    marital_status = models.CharField(max_length=50)
    address = models.TextField()
    occupation = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    next_of_kin = models.CharField(max_length=100)
    relationship = models.CharField(max_length=50)
    id_means = models.CharField(max_length=50)
    id_image = models.ImageField(upload_to='ids/')

    def save(self, *args, **kwargs):
        if not self.account_id:
            self.account_id = str(uuid.uuid4().int)[:10]
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        if self.phone and not self.phone.isdigit():
            raise ValidationError({
                "phone": "Phone number must contain digits only"
            })

    def __str__(self):
        return f"{self.firstname} {self.lastname} ({self.email})"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['email', 'phone'],
                name='unique_userinfo_contact'
            )
        ]
