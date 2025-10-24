from django.http import HttpResponse

def index(request):
    return HttpResponse("Lista de posts do blog")

def post(request, ano, slug):
    return HttpResponse(f"Exibindo post do ano {ano} com slug: {slug}")

def autor(request, nome):
    return HttpResponse(f"Posts do autor: {nome}")
