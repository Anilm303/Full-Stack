from django.db import models
from django.contrib.auth.models import User
from store.models import Product


# Cart model
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # ❌ self.user,username → ✅ self.user.username
        return f"Cart of {self.user.username}"

    @property
    def total_price(self):
        # Sums total_price of all related CartItems
        return sum(item.total_price for item in self.items.all())


# Cart Item model
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)  # ❌ quanitiy → ✅ quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        return self.product.price * self.quantity
