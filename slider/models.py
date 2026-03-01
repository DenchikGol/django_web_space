from django.db import models
from filer.fields.image import FilerImageField


class Slide(models.Model):
    title = models.CharField("Заголовок", max_length=200, blank=True)
    image = FilerImageField(
        null=True,
        blank=True,
        verbose_name="Изображение",
        on_delete=models.SET_NULL,
        related_name="slides",
    )
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "Слайд"
        verbose_name_plural = "Слайды"

    def __str__(self):
        return self.title or f"Слайд #{self.pk}"
