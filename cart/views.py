from django.shortcuts import render,redirect,get_object_or_404


from .models import Cart

from foods.models import Food


def add_2_cart(request,pk):
    one_food = get_object_or_404(Food,id=pk)
    cart_item, created = Cart.objects.get_or_create(food=one_food)


    if(not created):
       cart_item.quantity += 1

    cart_item.save()
    return redirect('view-cart')

def reduce_cart_item_quantity(request,cart_id):
    one_cart_item = get_object_or_404(Cart,id=cart_id)

    if(one_cart_item.quantity):
        one_cart_item.quantity-=1
        one_cart_item.save()
    else:
        one_cart_item.delete()

    return redirect('view-cart')


def remove_cart_item(request,cart_id):
    one_cart_item = get_object_or_404(Cart,id=cart_id)

    one_cart_item.delete()

    return redirect('view-cart')


def view_cart(request):
    cart_items = Cart.objects.all()
    total_cart_items_price = sum(i.total_price() for i in cart_items)

    context = {
        'cart_items':cart_items,
        'total_cart_items_price':total_cart_items_price
    }

    return render(request,'Cart/cart.html',context)
