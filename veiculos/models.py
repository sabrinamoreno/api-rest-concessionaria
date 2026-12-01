from django.db import models

class Veiculo(models.Model):

    COMBUSTIVEL_CHOICES = [
        ('flex', 'Flex'),
        ('gasolina', 'Gasolina'),
        ('diesel', 'Diesel'),
        ('eletrico', 'Elétrico'),
    ]

    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    ano = models.IntegerField()
    quilometragem = models.IntegerField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    combustivel = models.CharField(
        max_length=20,
        choices=COMBUSTIVEL_CHOICES
    )

    vendido = models.BooleanField(default=False)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marca} {self.modelo}"

    class Meta:
        ordering = ['marca', 'modelo']
