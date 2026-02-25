from django.db import models
from django.utils import timezone
import uuid

class ComplaintData(models.Model):
    grid = models.CharField(max_length=100, unique=True, editable=False)
    gname = models.CharField(max_length=250)
    gsem = models.CharField(max_length=100)
    gdept = models.CharField(max_length=250)
    gcmpt = models.TextField()
    gdate = models.DateTimeField(default=timezone.now)
    gstatus = models.CharField(max_length=150, null=True, blank=True)
    gremarks = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.grid:
            self.grid = "GRV-" + str(uuid.uuid4().hex[:6]).upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.grid

  


class Departments(models.Model):
    deptname = models.CharField(max_length=200,unique=True)

    def __str__(self):
        return self.deptname  