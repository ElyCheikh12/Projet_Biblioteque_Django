
from django.contrib import admin

# Register your models here.


from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User , Livre
from django.utils.translation import gettext_lazy as _

class UserAdmin(BaseUserAdmin):
     fieldsets = (
        (None, {"fields": ("username", "password", )}),
        (_("Personal info"), {"fields": ("first_name", "last_name", "email", "nomFamille")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )




admin.site.register(User )
admin.site.register(Livre )


