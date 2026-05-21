# from django.http import HttpResponseForbidden
# from django.http import HttpResponseNotAllowed
# from django.contrib.auth.views import redirect_to_login
# from django.shortcuts import get_object_or_404, redirect, render

# from .forms import ProductForm
# from .models import Favorite, Product


# def require_admin(request):
#     if not request.user.is_authenticated:
#         return redirect_to_login(request.get_full_path())
#     if not (request.user.is_staff or request.user.is_superuser):
#         return HttpResponseForbidden('Staff access required.')
#     return None

# class ProductListView(ListView)

# def require_normal_user(request):
#     if not request.user.is_authenticated:
#         return redirect_to_login(request.get_full_path())
#     if request.user.is_staff or request.user.is_superuser:
#         return HttpResponseForbidden('Normal user access required.')
#     return None


# def require_post(request):
#     if request.method != 'POST':
#         return HttpResponseNotAllowed(['POST'])
#     return None


# def product_list(request):
#     products = Product.objects.all()
#     favorite_product_ids = set()
#     if request.user.is_authenticated:
#         favorite_product_ids = set(
#             Favorite.objects.filter(owner=request.user).values_list('product_id', flat=True)
#         )
#     return render(
#         request,
#         'products/product_list.html',
#         {'products': products, 'favorite_product_ids': favorite_product_ids},
#     )


# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     is_favorite = False
#     if request.user.is_authenticated:
#         is_favorite = Favorite.objects.filter(owner=request.user, product=product).exists()
#     return render(request, 'products/product_detail.html', {'product': product, 'is_favorite': is_favorite})


# def product_create(request):
#     denied = require_admin(request)
#     if denied is not None:
#         return denied

#     form = ProductForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         product = form.save()
#         return redirect('products:detail', pk=product.pk)
#     return render(request, 'products/product_form.html', {'form': form, 'title': 'Add product'})


# def product_update(request, pk):
#     denied = require_admin(request)
#     if denied is not None:
#         return denied

#     product = get_object_or_404(Product, pk=pk)
#     form = ProductForm(request.POST or None, instance=product)
#     if request.method == 'POST' and form.is_valid():
#         product = form.save()
#         return redirect('products:detail', pk=product.pk)
#     return render(request, 'products/product_form.html', {'form': form, 'product': product, 'title': 'Edit product'})


# def product_delete(request, pk):
#     denied = require_admin(request)
#     if denied is not None:
#         return denied

#     denied = require_post(request)
#     if denied is not None:
#         return denied

#     product = get_object_or_404(Product, pk=pk)
#     product.delete()
#     return redirect('products:list')


# def favorite_add(request, pk):
#     denied = require_normal_user(request)
#     if denied is not None:
#         return denied

#     denied = require_post(request)
#     if denied is not None:
#         return denied

#     product = get_object_or_404(Product, pk=pk)
#     Favorite.objects.get_or_create(owner=request.user, product=product)
#     return redirect('products:detail', pk=product.pk)


# def favorite_remove(request, pk):
#     denied = require_normal_user(request)
#     if denied is not None:
#         return denied

#     denied = require_post(request)
#     if denied is not None:
#         return denied

#     product = get_object_or_404(Product, pk=pk)
#     Favorite.objects.filter(owner=request.user, product=product).delete()
#     return redirect('products:detail', pk=product.pk)


# def favorite_list(request):
#     denied = require_normal_user(request)
#     if denied is not None:
#         return denied

#     favorites = Favorite.objects.select_related('product').filter(owner=request.user)
#     return render(request, 'products/favorite_list.html', {'favorites': favorites})


from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.views import redirect_to_login
from django.http import HttpResponseForbidden

from .models import Product, Favorite
from .forms import ProductForm

def admin_check(request):
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    if not (request.user.is_staff or request.user.is_superuser):
        return HttpResponseForbidden("Staff access required.")
    return None

def normal_user_check(request):
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    if request.user.is_staff or request.user.is_superuser:
        return HttpResponseForbidden("Normal user access required.")
    return None

class ProductListView(ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            context["favorite_product_ids"] = set(
                Favorite.objects.filter(owner=self.request.user)
                .values_list("product_id", flat=True)
            )
        else:
            context["favorite_product_ids"] = set()

        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            context["is_favorite"] = Favorite.objects.filter(
                owner=self.request.user,
                product=self.object
            ).exists()
        else:
            context["is_favorite"] = False

        return context

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not (request.user.is_staff or request.user.is_superuser):
            return HttpResponseForbidden("Staff only")

        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy("products:detail", kwargs={"pk": self.object.pk})
    
class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not (request.user.is_staff or request.user.is_superuser):
            return HttpResponseForbidden("Staff only")

        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy("products:detail", kwargs={"pk": self.object.pk})

class ProductDeleteView(DeleteView):
    model = Product
    success_url = reverse_lazy("products:list")

    def dispatch(self, request, *args, **kwargs):
        if request.method != "POST":
            return HttpResponseForbidden("POST only")

        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if not (request.user.is_staff or request.user.is_superuser):
            return HttpResponseForbidden("Staff only")

        return super().dispatch(request, *args, **kwargs)

class FavoriteAddView(View):
    def post(self, request, pk):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if request.user.is_staff or request.user.is_superuser:
            return HttpResponseForbidden("Normal users only")

        product = get_object_or_404(Product, pk=pk)
        Favorite.objects.get_or_create(owner=request.user, product=product)

        return redirect("products:detail", pk=pk)
    

class FavoriteRemoveView(View):
    def post(self, request, pk):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if request.user.is_staff or request.user.is_superuser:
            return HttpResponseForbidden("Normal users only")

        product = get_object_or_404(Product, pk=pk)
        Favorite.objects.filter(owner=request.user, product=product).delete()

        return redirect("products:detail", pk=pk)

class FavoriteListView(ListView):
    template_name = "products/favorite_list.html"
    context_object_name = "favorites"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if request.user.is_staff or request.user.is_superuser:
            return HttpResponseForbidden("Normal users only")

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Favorite.objects.select_related("product").filter(owner=self.request.user)