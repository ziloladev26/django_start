from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView
from .forms import PostForm, TalabaForm, CommentForm, EmailShareForm
from .models import Post
from django.core.paginator import Paginator


# Create your views here.


def home(request):
    return render(request, 'index.html')


def talaba_qoshish(request):
    if request.method == "POST":
        form = TalabaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("talaba_qoshish")
    else:
        form = TalabaForm()

    return render(request, "talaba_qoshish.html", {"form": form})


def post_list(request):
    postlar = Post.objects.all().order_by("-yaratilgan_sana")
    return render(request, "post_list.html", {"postlar": postlar})


def post_qoshish(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("post_list")
    else:
        form = PostForm()

    return render(request, "post_qoshish.html", {"form": form})


# 1. Generic ListView (Custom Manager bilan)
class PostListView(ListView):
    queryset = Post.published.all()  # Faqat 'published' statusdagilarni oladi
    context_object_name = 'postlar'  # HTML da ishlatiladigan nom
    template_name = 'post_list.html'


# 2. Generic DetailView (bitta maqolani ochish uchun)
class PostDetailView(DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'post_detail.html'

    # Agar oddiy funksiya bilan yozilganda get_object_or_404() shunday ishlatilardi:
    # post = get_object_or_404(Post, slug=slug, status='published')


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status="published")
    comments = post.comments.filter(faol=True)

    if request.method == "POST":
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            return redirect(post.get_absolute_url())
    else:
        comment_form = CommentForm()

    context = {
        "post": post,
        "comments": comments,
        "comment_form": comment_form,
    }
    return render(request, "post_detail.html", context)


def post_share(request, slug):
    post = get_object_or_404(Post, slug=slug, status="published")
    sent = False

    if request.method == "POST":
        form = EmailShareForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            post_url = request.build_absolute_uri(post.get_absolute_url())
            subject = f"{cd['ism']} sizga '{post.sarlavha}' maqolasini ulashdi"
            message = (
                f"'{post.sarlavha}' maqolasini quyidagi havola orqali o'qing:\n"
                f"{post_url}\n\n"
                f"{cd['ism']}ning izohi: {cd['izoh']}"
            )
            send_mail(
                subject=subject,
                message=message,
                from_email=cd["email"],
                recipient_list=[cd["qabul_qiluvchi_email"]],
            )
            sent = True
    else:
        form = EmailShareForm()

    return render(
        request,
        "post_share.html",
        {"post": post, "form": form, "sent": sent},
    )
