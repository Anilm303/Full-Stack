from rest_framework import generics
from .serializers import CartItemSerializer, CartSerializer
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem

# get Cart
class CartView(generics.RetrieveAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        # Get or create the user's cart
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart

# Cart item view -> add item to user's cart (or update its quantity)
class CartItemCreateView(generics.CreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated] 
    
    # Custom logic when a cart item is created
    def perform_create(self, serializer):
        # Get or create the user's cart
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        
        # Validate serializer before accessing data
        serializer.is_valid(raise_exception=True)
        
        # Get the product and quantity from validated data
        product = serializer.validated_data["product"]
        quantity = serializer.validated_data.get("quantity")
        
        # Check if the product already exists in the cart
        cart_items = CartItem.objects.filter(cart=cart, product=product)
        
        if cart_items.exists():
            # If product already exists, increase its quantity
            cart_item = cart_items.first()
            cart_item.quantity += quantity
            cart_item.save()
        else:
            # If new item, save it and link to the user's cart
            serializer.save(cart=cart)
