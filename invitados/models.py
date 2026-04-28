from django.db import models
import random

# Create your models here.
class InvitadoModel(models.Model):
    nombre = models.CharField(default="Nombre_del_invitado", blank=False)
    slug = models.SlugField(max_length=255, unique=True, db_index=True, null=True,blank=True)

    class Meta:
        verbose_name = "Invitado"
        verbose_name_plural = "Invitados"
    def __str__(self):
        return self.nombre
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.nombre.replace(" ", "-").lower()
            
            if InvitadoModel.objects.filter(slug=self.slug).exists():
                self.slug = f"{self.slug}-{random.randint(1, 10)}"
        super().save(*args, **kwargs)