"""Fictional storefront content for the browser-only shop prototype.

Contact details are sample data, not a verified operating business.
Keep identity, checkout and messages local: no payment or mail services.
"""
SHOP = {
    'city': 'Краснодар',
    'address': 'Краснодар, ул. Тихого Берега, 12',
    'phone': '+7 (861) 000-04-30',
    'email': 'hello@na-kryuchke.example',
    'hours': 'Ежедневно, 09:00–20:00',
    'deliveryFee': 290,
    'freeDeliveryFrom': 5000,
}

SERVICE = '''<section class="service-strip"><a href="delivery.html#delivery"><b>Доставка</b><span>По Краснодару — 290 ₽. От 5 000 ₽ — бесплатно ↗</span></a><a href="delivery.html#payment"><b>Оплата при получении</b><span>Сначала проверь снасти, потом выбирай: карта или наличные ↗</span></a><a href="about.html#contacts"><b>Помощь с выбором</b><span>С 09:00 до 20:00. Подберём комплект под твою рыбалку ↗</span></a></section>'''

CONTACTS = f'''<section class="section shop-contacts" id="contacts">
<div><span class="eyebrow">КОНТАКТЫ</span><h2>Свои на берегу.<br><em>И на связи.</em></h2>
<p>Подберём спиннинг под твою речку, объясним разницу между катушками и не будем смеяться над вопросом «а на что лучше клюёт?».</p>
<div class="shop-contact-list"><div><span>МАГАЗИН И САМОВЫВОЗ</span><b>{SHOP['address']}</b><p>{SHOP['hours']}<br>Вход со стороны набережной. Парковка рядом.</p></div>
<div><span>ПОЗВОНИТЬ</span><b>{SHOP['phone']}</b><p>Соберём комплект и отложим до твоего приезда.</p></div>
<div><span>НАПИСАТЬ</span><b>{SHOP['email']}</b><p>Вопросы по снастям, доставке и твоему следующему выезду.</p></div></div>
<a class="text-link" href="delivery.html">Доставка, оплата и получение ↗</a></div>
<form id="contactForm" novalidate><h3>Разберёмся со снастями.</h3><label>Имя<input id="contactName" required maxlength="40" placeholder="Как к тебе обращаться?" value="Алексей"></label><label>Вопрос<textarea id="contactMessage" required minlength="10" maxlength="1000" rows="4" placeholder="Расскажи, куда собираешься">Хочу собрать комплект для небольшой речки. Ловлю с берега, приманки до 20 г. Что посоветуете?</textarea></label><p id="contactFeedback" class="field-error" role="status"></p><button class="button lime" type="submit">Оставить вопрос ↗</button><small>Твой вопрос сохранится вместе с номером обращения.</small></form></section>'''

DELIVERY = f'''<section class="catalog-top"><div><span class="eyebrow">ПОКУПАТЕЛЯМ</span><h1>Доставка<br><em>и оплата.</em></h1></div><p>От выбора снасти до первого заброса.<br>Соберём, упакуем и поможем добраться до воды.</p></section>
<section class="section order-steps"><div class="section-heading"><div><span class="eyebrow">КАК СОБРАТЬ ЗАКАЗ</span><h2>Проще,<br>чем встать в 4:30.</h2></div><a class="text-link" href="catalog.html">Перейти к снастям ↗</a></div><div class="steps-grid">
<article><span>01</span><h3>Выбери снасть.</h3><p>В карточке — фотографии и параметры. Фильтры помогут выбрать из восьми снастей ту самую.</p></article>
<article><span>02</span><h3>Проверь корзину.</h3><p>Количество, комплект и пойманный бонус — всё перед глазами. Скидка применяется к стоимости товаров.</p></article>
<article><span>03</span><h3>Выбери получение.</h3><p>Забери в магазине или выбери курьера по Краснодару. Стоимость доставки увидишь до подтверждения.</p></article>
<article><span>04</span><h3>Сохрани номер.</h3><p>Готовый набор получит свой номер и останется в истории на этом устройстве. Можно переходить к плану выезда.</p></article></div></section>
<section class="section delivery-methods" id="delivery"><div><span class="eyebrow">СПОСОБЫ ПОЛУЧЕНИЯ</span><h2>Снасти — к тебе.<br>Ты — к воде.</h2><p>По Краснодару доставляем за 1–2 дня. Заказы от 5 000 ₽ после применения скидки — с бесплатной доставкой. Самовывоз всегда бесплатный.</p></div><div>
<article><span>↪</span><div><h3>Самовывоз из магазина</h3><p>{SHOP['address']}.<br>{SHOP['hours']}. Подержи удилище в руках и проверь, как лежит катушка.</p><b>Бесплатно · хранение набора 3 дня</b></div></article>
<article><span>↗</span><div><h3>Курьер по Краснодару</h3><p>Привезём в пределах города за 1–2 дня, с 10:00 до 20:00. Удилища упаковываем в жёсткие тубусы: приключения начинаются на берегу.</p><b>290 ₽ · от 5 000 ₽ — бесплатно</b></div></article></div></section>
<section class="section payment-section" id="payment"><div><span class="eyebrow">ОПЛАТА ПРИ ПОЛУЧЕНИИ</span><h2>Сначала снасти.<br><em>Потом расчёт.</em></h2><p>Проверь комплект и упаковку при получении. В магазине и у курьера доступны карта и наличные. Пойманный бонус уже учтён в сумме — второй раз подсекать не придётся.</p><button class="button lime" id="deliveryCartOpen">Посмотреть мой набор ↗</button></div>
<div class="payment-receipt"><span>НА КРЮЧКЕ / ПРИМЕР РАСЧЁТА</span><div><b>Катушка Daiwa Fuego LT</b><strong>12 112 ₽</strong></div><div><b>Пойманный бонус · 10%</b><strong>−1 211 ₽</strong></div><div><b>Доставка по Краснодару</b><strong>Бесплатно</strong></div><div><b>К оплате при получении</b><strong>10 901 ₽</strong></div><small>Стоимость доставки рассчитывается после скидки. Бонусы не складываются — действует лучший улов.</small></div></section>
<section class="section faq"><span class="eyebrow">ЧАСТЫЕ ВОПРОСЫ</span><h2>Разберёмся до выезда.</h2>
<details><summary>Как применяется скидка из игры?</summary><p>Нажми «Применить бонус к набору» после удачного улова. В корзине появится отдельная строка скидки. Сохраняется лучший бонус, скидки не складываются. На доставку бонус не распространяется.</p></details>
<details><summary>Когда доставка бесплатная?</summary><p>При сумме товаров от 5 000 ₽ после всех скидок. Если сумма меньше, доставка по Краснодару стоит 290 ₽. Самовывоз бесплатный при любой сумме.</p></details>
<details><summary>Можно посмотреть снасть перед оплатой?</summary><p>Да. При получении проверь комплектность, внешний вид и упаковку. Для удилища — целостность колец и стыков, для катушки — плавность хода.</p></details>
<details><summary>Как задать вопрос или уточнить комплект?</summary><p>Позвони по номеру {SHOP['phone']} с 09:00 до 20:00 или оставь вопрос в разделе <a href="about.html#contacts">«О магазине и контакты»</a>. Если есть номер набора, укажи его в вопросе.</p></details></section>'''

def polish(html):
    replacements = {
        'На крючке — рыболовная витрина с реальными моделями снастей, фотографиями и игрой на скидку. Демонстрационный магазин.': 'На крючке — рыболовный магазин в Краснодаре. Удилища, катушки и приманки. Доставка по городу, самовывоз и игра на скидку до 15%.',
        'Демонстрационная витрина. Покупка не подключена.': 'Краснодар · ежедневно, 09:00–20:00',
        'Демонстрация. Никаких списаний — только предвкушение.': 'Оплата при получении. Пойманная скидка уже в расчёте.',
        'Демо-интерфейс. Не вводи настоящие пароли.': 'Твои снасти, пойманные бонусы и планы на следующий выезд.',
        'Демо-пароль': 'Пароль',
        'Демо-бонусы не имеют денежной ценности.': 'Скидка действует на товары. На доставку бонус не распространяется.',
        'Понимаю, что это демонстрация интерфейса': 'Сохранить профиль на этом устройстве',
        '<input id="authConsent" type="checkbox">': '<input id="authConsent" type="checkbox" checked>',
        'Выйти из демо-клуба': 'Выйти из клуба',
        '<div class="profile-bonus" id="profileBonus"></div>': '<div class="profile-bonus" id="profileBonus"></div><div class="profile-orders" id="profileOrders"></div>',
        'Это локальный демо-профиль. Пароли и email не сохраняются.': 'Лучший бонус и любимые снасти всегда под рукой.',
        'placeholder="Имя рыболова"': 'placeholder="Имя рыболова" value="Алексей"',
        'placeholder="angler@example.com"': 'placeholder="you@example.com" value="rybak@example.com"',
        'placeholder="Не менее 6 символов"': 'placeholder="Не менее 6 символов" value="na-kryuchke"',
    }
    for old, new in replacements.items():
        html = html.replace(old, new)
    return html
