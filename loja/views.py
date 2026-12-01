
from django.shortcuts import render
from .models import Produto

def inicio(request):
    produtos = Produto.objects.filter(disponivel=True)

    categoria = request.GET.get('categoria')

    if categoria:
        produtos = produtos.filter(categoria=categoria)

    categorias = Produto.CATEGORIAS

    return render(request, 'loja/index.html', {
        'produtos': produtos,
        'categorias': categorias,
        'categoria_selecionada': categoria
    })
