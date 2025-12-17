from django.contrib import admin
from . import models
# Register your models here.
admin.site.register(models.Client)
admin.site.register(models.RegisterLocation)


# admin.site.register(models.Immobile)
# admin.site.register(models.ImmobileImage)

# Registra o relacionamento dentro de uma mesma página na amdministração do django
class ImmobileImageInlineAdmin(admin.TabularInline):
    model = models.ImmobileImage
    extra = 0 #


class ImmobileAdmin(admin.ModelAdmin):
    inlines = [ImmobileImageInlineAdmin]


admin.site.register(models.Immobile, ImmobileAdmin)