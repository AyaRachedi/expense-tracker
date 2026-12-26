from django.db import models
import uuid
from django.conf import settings


# Create your models here.
class Transaction(models.Model):
    id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    null=True,
    on_delete=models.CASCADE,
    related_name="transactions",
)
    text=models.CharField(max_length=255)
    amount=models.DecimalField(max_digits=10, decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)

# class meta definit comment l'objet ets configure par exlxppe son tri

    class Meta:
# crrated at c plus anciens vers splus recent et qd on mets - ca veut sire plus recnet ver sme,plsu anciens 
        ordering=["-created_at"]


# __str__ methode qui definit comment l'object crerr de transaction va s'afficheer en text

    def __str__(self):
        return f"{self.text} ({self.amount})"