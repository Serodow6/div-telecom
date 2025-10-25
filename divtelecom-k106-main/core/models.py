from django.db import models


class Slider(models.Model):
    created_at = models.DateTimeField()
    title = models.CharField(max_length = 100)
    image = models.ImageField()

    def __str__(self):
        return self.title


class Product(models.Model):
    title = models.CharField(max_length = 100)
    price = models.DecimalField(decimal_places=2, max_digits = 2)
    cover_image = models.ImageField()
    storage = models.CharField(max_length = 100)
    ram = models.CharField(max_length = 100)
    cpu = models.CharField(max_length = 100)
    camera = models.CharField(max_length = 100)
    os = models.IntegerField()
    color = models.CharField(max_length = 100)
    display_type = models.CharField(max_length = 100)
    battery = models.CharField(max_length = 100)
    gpu = models.CharField(max_length = 100)
    ip_rating = models.CharField(max_length = 100)
    network = models.CharField(max_length = 100)
    category = models.IntegerField()
    brand = models.IntegerField()
    

    def __str__(self):
        return self.title


class Brand(models.Model):
    title = models.CharField(max_length = 100)
    logo = models.IntegerField()


    def __str__(self):
        return self.title


class Image(models.Model):
    file = models.ImageField()
    created_at = models.ImageField()
    product = models.IntegerField()


    def __str__(self):
        return self.title

class Favourite_product(models.Model):
    product = models.IntegerField()
    user = models.IntegerField()

    def __str__(self):
        return self.title

class Cart(models.Model):
    user = models.IntegerField()
    product = models.IntegerField()
    total_price = models.IntegerField()  


    def __str__(self):
        return self.title

class User(models.Model):
    email = models.IntegerField()
    full_name = models.CharField(max_length = 100)
    phone_number  = models.IntegerField()
    adress = models.IntegerField()

    def __str__(self):
        return self.title

class Comment(models.Model):
    text = models.CharField(max_length = 100)
    product = models.IntegerField()
    user = models.IntegerField()
    rating = models.IntegerField()
    created_at = models.DateTimeField()

    def __str__(self):
        return self.title

class Order(models.Model):
    cart = models.IntegerField()
    total_payment = models.DecimalField(decimal_places=2, max_digits = 2)
    payment_type = models.CharField(max_length = 100)
    location = models.IntegerField()
    user = models.IntegerField()

    def __str__(self):
        return self.title

class Promocode(models.Model):
    code = models.CharField(max_length = 100)
    expire_date = models.IntegerField()
    discount_percentage = models.IntegerField()

    def __str__(self):
        return self.title