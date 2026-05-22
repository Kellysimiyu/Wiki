from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
import markdown2
import random

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    # Get the entry content
    content = util.get_entry(title)
    
    if content is None:
        # Entry doesn't exist - show error page
        return render(request, "encyclopedia/error.html", {
            "message": f"'{title}' does not exist."
        })
    
    # Convert markdown to HTML
    html_content = markdown2.markdown(content)
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html_content
    })


def search(request):
    query = request.GET.get("q", "")
    entries = util.list_entries()
    
    # Check for exact match
    if query in entries:
        return redirect("entry", title=query)
    
    # Find partial matches
    results = [entry for entry in entries if query.lower() in entry.lower()]
    
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })


def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        
        # Check if entry already exists
        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/error.html", {
                "message": f"'{title}' already exists. Try a different title."
            })
        
        # Save the new entry
        util.save_entry(title, content)
        return redirect("entry", title=title)
    
    return render(request, "encyclopedia/create.html")


def edit(request, title):
    content = util.get_entry(title)
    
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"'{title}' does not exist."
        })
    
    if request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(title, new_content)
        return redirect("entry", title=title)
    
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })


def random_page(request):
    entries = util.list_entries()
    random_title = random.choice(entries)
    return redirect("entry", title=random_title)
