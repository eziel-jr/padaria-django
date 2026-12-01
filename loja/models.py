
from django.db import models

class Produto(models.Model):

    CATEGORIAS = [
        ('paes', 'Pães'),
        ('bolos', 'Bolos'),
        ('doces', 'Doces'),
        ('bebidas', 'Bebidas'),
        ('salgados', 'Salgados'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIAS
    )
    imagem = models.URLField(blank=True)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']
