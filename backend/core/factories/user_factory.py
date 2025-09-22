from django.contrib.auth import get_user_model

User = get_user_model()

class UserFactory:
    @staticmethod
    def get_or_create_from_email(email):
        # Creates a user if not exists (with unusable password). Useful for LDAP users to get a Django user instance.
        user, created = User.objects.get_or_create(email=email, defaults={'username': email.split('@')[0]})
        return user
