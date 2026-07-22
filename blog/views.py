from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ArticleForm
from .models import Article


# ==========================
# Guest Views
# ==========================

def home(request):
    articles = Article.objects.all()
    return render(request, "blog/home.html", {
        "articles": articles
    })


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)

    return render(request, "blog/article.html", {
        "article": article
    })


# ==========================
# Dashboard
# ==========================

@login_required
def dashboard(request):
    articles = Article.objects.filter(
        author=request.user
    )

    return render(request, "blog/dashboard.html", {
        "articles": articles,
        "total_articles": articles.count(),
    })


# ==========================
# Create Article
# ==========================

@login_required
def article_create(request):

    if request.method == "POST":
        form = ArticleForm(request.POST)

        if form.is_valid():
            article = form.save(commit=False)

            article.author = request.user

            article.save()

            messages.success(
                request,
                "Article created successfully."
            )

            return redirect("dashboard")

    else:
        form = ArticleForm()

    return render(
        request,
        "blog/article_create.html",
        {"form": form}
    )


# ==========================
# Update Article
# ==========================

@login_required
def article_update(request, pk):

    article = get_object_or_404(
        Article,
        pk=pk,
        author=request.user
    )

    if request.method == "POST":

        form = ArticleForm(
            request.POST,
            instance=article
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Article updated successfully."
            )

            return redirect("dashboard")

    else:

        form = ArticleForm(instance=article)

    return render(
        request,
        "blog/article_update.html",
        {
            "form": form,
            "article": article,
        }
    )


# ==========================
# Delete Article
# ==========================

@login_required
def article_delete(request, pk):

    article = get_object_or_404(
        Article,
        pk=pk,
        author=request.user
    )

    if request.method == "POST":

        article.delete()

        messages.success(
            request,
            "Article deleted successfully."
        )

        return redirect("dashboard")

    return render(
        request,
        "blog/article_delete.html",
        {
            "article": article
        }
    )