from django.db import models

# Create your models here.
##################################
#  Model for Swap Meet
#################################

class SwapMeet(models.Model):
  call_sign = models.CharField(max_length=6)
  slug = models.SlugField(max_length=50)
  contact_name = models.CharField(max_length=50)
  contact_email = models.EmailField()
  contact_phone = models.CharField(max_length=12)
  item_name = models.CharField(max_length=50)
  item_description = models.CharField(max_length=200)
  asking_price = models.IntegerField(blank=True, null=True)
  image = models.ImageField(upload_to='uploads/swap/', blank=True)
  create_date = models.DateField()
  sold = models.BooleanField(default=False, blank=True)

  class Meta:
    verbose_name_plural = 'Swap Meet'

  def __repr__(self):
    return f"Swapmeet('{self.call_sign}', '{self.contact_name}', '{self.contact_email}', '{self.contact_phone}', '{self.item_name}', '{self.item_description}', '{self.asking_price}', '{self.image}', '{self.create_date}', '{self.sold}')"
