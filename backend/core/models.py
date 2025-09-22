from django.db import models

# Optional: simple profile model if you want to store extra data
class Profile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.user.email
