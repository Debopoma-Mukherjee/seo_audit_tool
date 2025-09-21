from django.shortcuts import render
from .audit import seo_audit

def home(request):
    report = None
    if request.method == "POST":
        url = request.POST.get("url")
        if url and not url.startswith("http"):
            url = "http://" + url
        report = seo_audit(url)
    return render(request, "dashboard.html", {"report": report})

def title_checker(request):
    report = None
    if request.method == "POST":
        url = request.POST.get("url")
        if url and not url.startswith("http"):
            url = "http://" + url
        report = seo_audit(url)
    return render(request, "title_checker.html", {"report": report})

def meta_checker(request):
    report = None
    if request.method == "POST":
        url = request.POST.get("url")
        if url and not url.startswith("http"):
            url = "http://" + url
        report = seo_audit(url)
    return render(request, "meta_checker.html", {"report": report})

def h1_checker(request):
    report = None
    if request.method == "POST":
        url = request.POST.get("url")
        if url and not url.startswith("http"):
            url = "http://" + url
        report = seo_audit(url)
    return render(request, "h1_checker.html", {"report": report})

def images_checker(request):
    report = None
    if request.method == "POST":
        url = request.POST.get("url")
        if url and not url.startswith("http"):
            url = "http://" + url
        report = seo_audit(url)
    return render(request, "images_checker.html", {"report": report})
