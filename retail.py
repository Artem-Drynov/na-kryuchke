"""Final desktop storefront: six pages, real products, locally stored photos."""
from pathlib import Path
import re,json,hashlib
import desktop as base
from shop_content import SHOP, CONTACTS, DELIVERY, SERVICE, polish
root=Path(__file__).parent
p=root/'dist'
records=json.loads((root/'product-photos.json').read_text(encoding='utf-8'))
for r in records:r['id']={2:5,5:2}.get(r['id'],r['id'])
photo={r['id']:r['photos'][0] for r in records}
hero=base.hero
hero=hero.replace('Снасти с характером.<br>Рыбе не обещаем. Тебе — приключение.','Собирай снасти.<br>У воды планы интереснее.')
hero=re.sub(r'<span>55°.*?</span>','',hero)
hero=hero.replace('01 / НАЧАЛО ХОРОШЕГО ДНЯ','КАТАЛОГ / ИСТОРИИ / ХОРОШИЙ КЛЁВ').replace('ЛИСТАЙ ГЛУБЖЕ ↓','СМОТРЕТЬ КАТАЛОГ ↗')
categories=f'''<section class="section shop-categories"><div class="section-heading"><div><span class="eyebrow">КАТАЛОГ ТОВАРОВ</span><h2>Собираемся<br><em>на воду.</em></h2></div><p>Удилище, катушка, приманка.<br>Дальше — только ты и убедительные рыбацкие истории.</p></div><div class="photo-categories"><a href="catalog.html?type=rod"><div><span>01 / УДИЛИЩА</span><h3>Первый аргумент.</h3><b>Выбрать удилище ↗</b></div><img src="{photo[1]}" alt="Спиннинг Flamingo Scorpion" loading="lazy"></a><a href="catalog.html?type=reel"><div><span>02 / КАТУШКИ</span><h3>Держим под контролем.</h3><b>Выбрать катушку ↗</b></div><img src="{photo[2]}" alt="Катушка Daiwa Fuego LT" loading="lazy"></a><a href="catalog.html?type=lure"><div><span>03 / ПРИМАНКИ</span><h3>Есть о чём поговорить.</h3><b>Выбрать приманку ↗</b></div><img src="{photo[6]}" alt="Блесна EastShark ASP-cast" loading="lazy"></a></div></section>'''
picks='''<section class="section home-picks"><div class="section-heading"><div><span class="eyebrow">ПОПУЛЯРНЫЕ ТОВАРЫ</span><h2>Снасти, с которыми<br>хочется на берег.</h2></div><a class="text-link" href="catalog.html">Весь каталог ↗</a></div><div class="products" id="homeProducts"></div></section>'''
promos='''<section class="section shop-promos"><div><span class="eyebrow">ПОЙМАТЬ СКИДКУ</span><h2>Скидки тоже<br><em>нужно подсекать.</em></h2><p>Выбирай место и приманку, рассчитывай заброс и следи за леской. На виртуальном озере можно выловить бонус до 15%. А можно — ещё одну убедительную историю о том, как почти поймал.</p><a class="button dark-button" href="fishing.html">Сделать заброс ↗</a></div><a class="promo-game-card" href="fishing.html"><span>СНАЧАЛА ЗАБРОС — ПОТОМ В КОРЗИНУ</span><strong>до 15%</strong><p>Поклёвка не гарантирована.<br>Повод для ещё одной попытки — всегда.</p><b>Поймать скидку ↗</b></a></section>'''
service=SERVICE
film='''<section class="section film-quote"><span class="eyebrow">БЕЗ СУЕТЫ. В ХОРОШЕЙ КОМПАНИИ.</span><blockquote>«За солидное мужское молчание.»</blockquote><div><p>Снасти собраны. Чай в термосе. Можно просто посидеть у воды.<br>Шутки оставим на тот случай, если опять не клюёт.</p><a class="text-link" href="about.html">О магазине и контакты ↗</a></div></section>'''
home=hero+base.base.ticker+categories+picks+promos+service+film
catalog=base.catalog[:base.catalog.index('<section class="lake-invite')]
catalog=catalog.replace('Твой арсенал.<br><em>Без лишних историй.</em>','Каталог<br><em>рыболовных товаров.</em>').replace('Сначала выбираем снасть.<br>Рыбацкие байки приложатся на берегу.','Удилища, катушки и приманки для твоей рыбалки.<br>Самовывоз в Воронеже и доставка по городу.')
catalog=catalog.replace('<section class="catalog-top">','<section class="catalog-top"><!-- product browsing, not a presentation cover -->')
catalog=catalog.replace('<option>Дальняя дистанция</option>','<option>Дальняя дистанция</option><option>Тяжёлая оснастка</option><option>Поплавочная ловля</option>')
product=base.product
product=product.replace('<p>В демонстрации можно выбрать самовывоз или курьера. Деньги остаются у тебя, а снасти пока живут в макете.</p>','<p>Самовывоз — бесплатно, курьер по Воронежу — 290 ₽. От 5 000 ₽ после скидки доставка бесплатная. Подробнее на странице <a href="delivery.html">«Доставка и оплата»</a>.</p>')
about=base.about[:base.about.index('<section class="section faq">')]
about=about.replace('В 4:20 нормальные люди ещё спят. Мы уже ищем второй носок, наливаем чай в термос и стараемся не разбудить весь дом молнией от чехла. У каждого свои странности. У наших хотя бы есть красивый рассвет.','Перед рассветом нормальные люди ещё спят. Мы уже ищем второй носок и стараемся не разбудить весь дом молнией от чехла. У каждого свои странности. У наших хотя бы есть красивый рассвет.')
about=re.sub(r'<section class="section cinema-note">.*?</section>','''<section class="section cinema-note"><div class="cinema-ticket"><span>ВСТРЕЧАЕМСЯ НА БЕРЕГУ</span><strong>04:30</strong><small>РАССВЕТ НЕ БУДЕТ ЖДАТЬ</small><i>МЕСТО У ВОДЫ / ПЛАН НА ВЫХОДНЫЕ</i></div><div><span class="eyebrow">СВОЯ КОМПАНИЯ. СВОЙ БЕРЕГ.</span><h2>«Культурно<br><em>отдыхать умею!»</em></h2><p>Наш план на выходные: проверить снасти, собрать компанию и уточнить, в какую сторону наш берег. Последний пункт лучше не пропускать — истории бывают разные.</p><p>Кто-то считает поклёвки. Кто-то — минуты тишины. Мы за то, чтобы каждый вернулся со своей хорошей историей. Размер улова при пересказе, конечно, может немного измениться.</p></div></section>''',about,flags=re.S)
contacts=CONTACTS
about+=contacts
delivery=DELIVERY
fishing=base.fishing.replace('04:20 · РАССВЕТ','ВЕТЕР 2 М/С · РАССВЕТ').replace('Хорошая техника помогает. Хорошая история — получается в любом случае.','«Три часа ни одной поклевки!» — здесь ждать столько не придётся. А вот терпение пригодится.')
dialogs=base.dialogs.replace('Будильник на 4:20. Снасти в корзине. План почти идеальный.','Твой уголок на берегу. Здесь снасти, заказы и пойманные бонусы.')
pages={'index.html':('Главная',home),'catalog.html':('Каталог товаров',catalog),'product.html':('Карточка товара',product),'delivery.html':('Доставка и оплата',delivery),'about.html':('О магазине и контакты',about),'fishing.html':('Поймать скидку',fishing)}
menu=[('index.html','Главная'),('catalog.html','Каталог товаров'),('fishing.html','Поймать скидку ↗'),('about.html','О магазине и контакты'),('delivery.html','Доставка и оплата')]
app_version=hashlib.sha256((p/'app.js').read_bytes()).hexdigest()[:10]
grid_version=hashlib.sha256((p/'grid.css').read_bytes()).hexdigest()[:10]
for filename,(title,content) in pages.items():
 nav=''.join(f'<a href="{url}" {"aria-current=page" if filename==url else ""}>{label}</a>' for url,label in menu)
 primary=nav
 html=f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#142522"><meta name="description" content="На крючке — рыболовная витрина с реальными моделями снастей, фотографиями и игрой на скидку. Демонстрационный магазин."><title>{title} — На крючке</title><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="extended.css"><link rel="stylesheet" href="desktop.css"><link rel="stylesheet" href="retail.css"></head><body class="page-{filename.split('.')[0]}"><a href="#main" class="skip-link">К содержимому</a><header><a class="logo" href="index.html"><span class="brand-wordmark">на крючке<img class="brand-hook" src="assets/brand-hook.svg" alt="" aria-hidden="true"></span><small>РЫБОЛОВНЫЙ МАГАЗИН</small></a><nav aria-label="Основная навигация">{primary}</nav><div class="header-actions"><button class="account-button" id="authOpen">Войти</button><button class="cart-button" id="cartOpen" aria-label="Открыть корзину">Корзина <span id="cartCount">0</span></button><button id="menuToggle" class="menu-toggle" aria-label="Открыть меню" aria-expanded="false">☰</button></div></header><nav class="mobile-nav" id="mobileNav" aria-label="Мобильная навигация" hidden>{nav}</nav><main id="main">{content}</main><footer><div><a class="logo" href="index.html"><span class="brand-wordmark">на крючке<img class="brand-hook" src="assets/brand-hook.svg" alt="" aria-hidden="true"></span></a><p>Снасти для хорошего дня.<br>Истории для долгих разговоров.</p><small>Демонстрационная витрина. Покупка не подключена.</small></div><div class="footer-nav">{nav}</div><div class="footer-end"><span>ХОРОШЕГО КЛЁВА.<br>И ХОРОШИХ ИСТОРИЙ.</span><small>© 2026 · На крючке</small></div></footer>{dialogs}<script src="data.js"></script><script src="shop-info.js"></script><script src="app.js"></script><script src="retail.js"></script>{'<script src="fishing-engine.js"></script><script src="lake-render.js"></script><script src="fishing.js"></script>' if filename=='fishing.html' else ''}</body></html>'''
 html=html.replace('<link rel="stylesheet" href="retail.css">', '<link rel="stylesheet" href="retail.css"><link rel="stylesheet" href="grid.css">')
 html=polish(html)
 html=html.replace('src="app.js"', f'src="app.js?v={app_version}"')
 html=html.replace('href="grid.css"', f'href="grid.css?v={grid_version}"')
 html=html.replace('4:20','4:30').replace('04:20','04:30')
 (p/filename).write_text(html,encoding='utf-8')
(p/'shop-info.js').write_text('const shopInfo = '+json.dumps(SHOP,ensure_ascii=False)+';\n',encoding='utf-8')
print('Built six retail pages')
