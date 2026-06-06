from django.conf import settings
from django.db import models
from django.utils import timezone


class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        return super().update(deleted_at=timezone.now())

    def hard_delete(self):
        return super().delete()

    def alive(self):
        return self.filter(deleted_at__isnull=True)

    def dead(self):
        return self.filter(deleted_at__isnull=False)


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).alive()

    def all_with_deleted(self):
        return SoftDeleteQuerySet(self.model, using=self._db)


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # soft delete
    deleted_at = models.DateTimeField(null=True, blank=True)

    # simples versionamento (incrementa no update)
    version = models.PositiveIntegerField(default=1)

    objects = SoftDeleteManager()
    all_objects = SoftDeleteQuerySet.as_manager()

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        self.deleted_at = timezone.now()
        self.save(update_fields=['deleted_at'])

    def save(self, *args, **kwargs):
        if self.pk and self._state.adding is False:
            # update: incrementa versão
            self.version = (self.version or 1) + 1
        super().save(*args, **kwargs)


class Paciente(BaseModel):
    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, blank=True, default='')
    data_nascimento = models.DateField(null=True, blank=True)
    telefone = models.CharField(max_length=30, blank=True, default='')

    def __str__(self):
        return self.nome


class Consulta(BaseModel):
    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT, related_name='consultas')
    data_consulta = models.DateTimeField()
    motivo = models.CharField(max_length=255, blank=True, default='')

    def __str__(self):
        return f"Consulta {self.paciente_id} - {self.data_consulta}"


class Prescricao(BaseModel):
    consulta = models.OneToOneField(Consulta, on_delete=models.PROTECT, related_name='prescricao')
    medicamento = models.CharField(max_length=200)
    dosagem = models.CharField(max_length=120, blank=True, default='')
    orientacoes = models.TextField(blank=True, default='')

