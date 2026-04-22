from django.shortcuts import render,redirect

from django.core.paginator import Paginator,PageNotAnInteger,EmptyPage
from django.http import HttpResponse

from .forms import FoodForm

from .models import Food

def show_foods(request):
    query = request.GET.get('q')
    category = request.GET.get('category')

    foods = Food.objects.all()

    if query:
        foods = foods.filter(name__icontains=query)

    if category:
        foods = foods.filter(category=category)

    page_num = request.GET.get('page')
    paginator = Paginator(foods, 10)

    try:
        foods = paginator.page(page_num)
    except PageNotAnInteger:
        foods = paginator.page(1)
    except EmptyPage:
        foods = paginator.page(paginator.num_pages)

    context = {
        'all_foods': foods
    }

    return render(request, 'showFoods.html', context)




def show_one_food(request,pk):
    try:
        one_food=Food.objects.get(id=pk)

        context ={
          'one_food':one_food
        }
        return render(request,'showFoodDetail.html',context)
    except:
        return HttpResponse("<h3>Food Item not found......</h3>")


def add_food(request):
    form = FoodForm()

    if(request.method=='POST'):
        form = FoodForm(request.POST,request.FILES)

        if(form.is_valid()):
            form.save()
            #foods = Food.objects.all()
            #context = {'all_foods': foods}
            return redirect('show-foods')
            #return redirect(request,'showFoods.html',context)

    context = {
        'form' :form
    }

    return render(request,'addFood.html',context)





def update_food(request,pk):
    try:
        one_food=Food.objects.get(id=pk)

        form = FoodForm(instance=one_food)

        if(request.method=='POST'):
            form = FoodForm(request.POST,request.FILES,instance=one_food)


            if(form.is_valid()):
                form.save()
                return redirect('show-foods')
        
        context = {
            'form':form
        }
        return render(request,'updateFood.html',context)
    except:
        return HttpResponse("<h3>Food Item not found......</h3>")
    

def delete_food(request,pk):
    try:
        one_food = Food.objects.get(id=pk)
        one_food.delete()

        return redirect('show-foods')
    except:
        return HttpResponse("<h3>Food Item not found......</h3>")
    



def search_food(request):
    query = request.GET.get('q')

    foods = []
    if query:
        foods = Food.objects.filter(name__icontains=query)

    return render(request, 'search.html', {
        'foods': foods,
        'query': query
    })

        




