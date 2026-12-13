from django.contrib import messages
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.template.loader import render_to_string
from django.views import View
from django.views.generic.detail import DetailView
from mysite import settings

from .models import Page, Variable, Card, Benefit, Client, Questions, Article, Application


class HomePageView(View):
    def get(self, request):
        context = {
            "title": Variable.objects.get(name='title_home').text,
            "keywords": Variable.objects.get(name='keywords_home').text,
            "description": Variable.objects.get(name='description_home').text,

            "hero_1": Variable.objects.get(name='hero_1').title,
            "hero_2": Variable.objects.get(name='hero_2').title,
            "hero_h1": Variable.objects.get(name='hero_h1').text,
            "hero_lead": Variable.objects.get(name='hero_lead').text,

            "block_2_1": Variable.objects.get(name='block_2_1').title,
            "block_2_2": Variable.objects.get(name='block_2_2').text,
            "block_2_3": Variable.objects.get(name='block_2_3').text,
            "block_2_4": Variable.objects.get(name='block_2_4').text,
            "block_2_5": Variable.objects.get(name='block_2_5').text,
            "block_2_6": Variable.objects.get(name='block_2_6').text,

            "block_3_1": Variable.objects.get(name='block_3_1').title,
            "block_3_2": Variable.objects.get(name='block_3_2').text,
            "block_3_3": Variable.objects.get(name='block_3_3').text,

            "block_4_1": Variable.objects.get(name='block_4_1').title,
            "block_4_2": Variable.objects.get(name='block_4_2').title,
            "block_4_3": Variable.objects.get(name='block_4_3').text,
            "block_4_4": Variable.objects.get(name='block_4_4').title,
            "block_4_5": Variable.objects.get(name='block_4_5').title,

            "block_5_1": Variable.objects.get(name='block_5_1').title,

            "block_6_1": Variable.objects.get(name='block_6_1').title,
            "block_6_2": Variable.objects.get(name='block_6_2').title,
            "block_6_3": Variable.objects.get(name='block_6_3').title,

            "block_7_1": Variable.objects.get(name='block_7_1').text,
            "block_7_2": Variable.objects.get(name='block_7_2').title,
            "block_7_3": Variable.objects.get(name='block_7_3').text,
            "block_7_4": Variable.objects.get(name='block_7_4').text,

            "block_8_1": Variable.objects.get(name='block_8_1').title,
            "block_8_2": Variable.objects.get(name='block_8_2').title,
            "block_8_3": Variable.objects.get(name='block_8_3').text,

            "cards": Card.objects.all(),
            "benefits": Benefit.objects.all(),
            "clients": Client.objects.all(),
            "questions": Questions.objects.all()
        }
        return render(request, 'home.html', context=context)


class PageView(View):
    def get(self, request, **kwargs):
        page = get_object_or_404(Page, slug=kwargs.get('slug'))

        context = {
            'page': page,
        }

        if page.type == 'clients':
            context['clients'] = Client.objects.all()

        if page.type == 'blog':
            articles_list = Article.objects.all()

            paginator = Paginator(articles_list, 6)
            articles = paginator.get_page(request.GET.get('page'))

            context['articles'] = articles

        return render(request, 'page.html', context=context)


class ArticleView(DetailView):
    model = Article
    template_name = 'article.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_object = Article.objects.get(slug=self.kwargs['slug'])
        articles = Article.objects.exclude(id=current_object.id).all()[:2]
        context['articles'] = articles

        return context


class ApplicationView(View):
    def post(self, request, **kwargs):
        name = request.POST.get('name')
        company = request.POST.get('company')
        phone = request.POST.get('phone')

        message = render_to_string('message.html', {
            'name': name,
            'company': company,
            'phone': phone,
        })

        try:
            application = Application.objects.create(
                name=name,
                company=company,
                phone=phone,
            )
            send_mail(
                'Заявка с сайта',
                message,
                settings.EMAIL_HOST_USER,
                [settings.EMAIL_ADMIN],
                html_message=message,
                fail_silently=False
            )
        except Exception as e:
            messages.error(request, 'Ошибка отправки заявки!')

        messages.success(request, 'Ваша заявка успешно отправлена!')
        return redirect(request.META.get('HTTP_REFERER', '/'))
