from django.shortcuts import render

posts = [
    {
        'id': 1,
        'location': 'Остров отчаянья',
        'pub_date': '25 октября 1659 года',
        'category': 'not-my-day',
        'category_slug': 'not-my-day',
        'text': 'Всю ночь и весь день шел дождь и дул сильный порывистый ветер. 25 октября. Корабль за ночь разбило в щепки; на том месте, где он стоял, торчат какие-то жалкие обломки, да и те видны только во время отлива. Весь этот день я хлопотал около вещей: укрывал и укутывал их, чтобы не испортились от дождя.',
    },
    {
        'id': 2,
        'location': 'Остров отчаянья',
        'pub_date': '1 октября 1659 года',
        'category': 'not-my-day',
        'category_slug': 'not-my-day',
        'text': 'Проснувшись поутру, я увидел, что наш корабль сняло с мели приливом и пригнало гораздо ближе к берегу. Это подало мне надежду, что, когда ветер стихнет, мне удастся добраться до корабля и запастись едой и другими необходимыми вещами.',
    },
    {
        'id': 3,
        'location': 'Остров отчаянья',
        'pub_date': '30 сентября 1659 года',
        'category': 'travel',
        'category_slug': 'travel',
        'text': 'Наш корабль, застигнутый в открытом море страшным штормом, потерпел крушение. Весь экипаж, кроме меня, утонул; я же, несчастный Робинзон Крузо, был выброшен полумертвым на берег этого проклятого острова, который назвал островом Отчаяния.',
    },
]


def index(request):
    context = {'posts': posts}
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    post = None
    for p in posts:
        if p['id'] == id:
            post = p
            break
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    context = {'category_slug': category_slug}
    return render(request, 'blog/category.html', context)