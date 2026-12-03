"""SULEIMAN GROUP catalogue — doors, facades and furniture made to order (own production in Almaty).
From Instagram @suleiman.group reels (Sep – Dec 2026), Russian only. Photos = clean frames of their reels (<code>_f<k>,
NF=8) and the TV-zone cover. Everything is made to size → price None («Расчёт по вашим размерам», see C.words);
«size» = finish options named in captions (натуральный шпон / крашеный МДФ / эко-шпон / плёнка ПВХ).
"""

RATIO = 2 / 3

CATS = [
    ("doors", "Межкомнатные двери", "Шпон, МДФ, скрытый монтаж", "DfP7vyAPFdK_f6"),
    ("furniture", "Фасады и мебель", "Фасады, радиусные элементы, металл", "DdLryvYAa5U_f4"),
]

FABRICS = {"veneer": "Натуральный шпон", "mdf": "Крашеный МДФ", "pvc": "Плёнка ПВХ", "bamboo": "Бамбук и алюминий", "metal": "Металл"}

FIN = ["Натуральный шпон", "Крашеный МДФ", "Эко-шпон"]
FAC = ["Плёнка ПВХ", "Крашеный МДФ", "Натуральный шпон"]


def P(slug, cat, fabric, name, photos, lead, source, date, sizes=FIN, details=(), new=False, color=("main", "По проекту", "#b59a76")):
    return dict(slug=slug, cat=cat, fabric=fabric, name=name, price=None, sizes=sizes, colors=[(color[0], color[1], color[2], photos)],
                lead=lead, details=list(details), source=source, date=date, new=new)


PRODUCTS = [
    # ── Двери ──
    P("dver-frezerovka", "doors", "mdf", "Дверь с фрезеровкой и золотыми молдингами",
      ["DfP7vyAPFdK_f6", "DfP7vyAPFdK_f7", "DfP7vyAPFdK_f5", "DfP7vyAPFdK_f4"],
      "Изготавливаем двери любой сложности: фрезеровка на станке, покраска и декоративные вставки. Доставка по всему Казахстану.",
      "DfP7vyAPFdK", "2026-11-04", details=["Двери любой сложности", "Доставка по всему Казахстану"], color=("taupe", "Тауп с золотом", "#b3a796")),
    P("dver-skrytogo-montazha-elochka", "doors", "veneer", "Дверь скрытого монтажа «Ёлочка»",
      ["DdwZbU6o1mK_f2", "DdwZbU6o1mK_f7", "DdwZbU6o1mK_f1"],
      "Дверь скрытого монтажа из натурального шпона дуба с рисунком «ёлочка» — без наличников, в одной плоскости со стеной. Изготовим по вашим размерам.",
      "DdwZbU6o1mK", "2026-09-25", sizes=["Натуральный шпон дуба"], details=["Скрытый монтаж, без наличников", "Любые размеры", "Оптовые цены — от 120 000 ₸, замер и доставка бесплатно"],
      color=("oak", "Дуб", "#9c7a3e")),
    P("dver-shpon-solnechnyi-luch", "doors", "veneer", "Дверь из натурального шпона «Солнечный луч»",
      ["Dd0Rc3Psdqw_f2", "Dd0Rc3Psdqw_f3", "Dd0Rc3Psdqw_f6", "DfnB5QzAtnc_f3"],
      "Двери из натурального шпона, где текстура раскрывается солнечными лучами: колоссальная ювелирная работа — шпон набран лучами из одной точки.",
      "Dd0Rc3Psdqw", "2026-09-27", sizes=["Натуральный шпон"], color=("oak", "Натуральный шпон", "#b39563")),
    P("dver-solnyshko", "doors", "pvc", "Дверь с рельефом «Солнышко»",
      ["DdDWmgqt30s_f4", "DdDWmgqt30s_f2", "DdDWmgqt30s_f5"],
      "Рисунок «Солнышко»: рельефные лучи на деревянном каркасе, которые сходятся в одну точку. Изготавливаем из натурального шпона и МДФ.",
      "DdDWmgqt30s", "2026-09-17", sizes=["Натуральный шпон", "МДФ"], color=("white", "Белый", "#eeeae2")),
    P("dveri-koplanarnye", "doors", "mdf", "Копланарные двери",
      ["DgP73pjAtih_f4", "DgP73pjAtih_f5", "DgP73pjAtih_f3"],
      "Реверсивные копланарные двери: эстетика белого цвета и идеальная геометрия — дверь и короб в одной плоскости. Современное решение для вашего интерьера.",
      "DgP73pjAtih", "2026-11-27", details=["Премиальный дизайн", "Индивидуальные размеры", "Гарантия качества"], new=True, color=("white", "Белый", "#f1efe9")),
    P("dveri-po-dizain-proektu", "doors", "mdf", "Двери по дизайн-проекту",
      ["DgcvJqSg-IU_f6", "DgcvJqSg-IU_f4", "DgcvJqSg-IU_f5"],
      "Готовая работа: 7 межкомнатных дверей для частного дома по дизайн-проекту — от цеха до готовых дверей за 9 дней.",
      "DgcvJqSg-IU", "2026-12-02", details=["7 дверей за 9 дней", "Посчитаем под ваш проект"], new=True, color=("white", "Белый", "#ecebe6")),
    P("dveri-bambuk", "doors", "bamboo", "Бамбуковые двери в алюминиевом профиле",
      ["DeBYxyNAO-I_f6", "DeBYxyNAO-I_f2", "DeBYxyNAO-I_f7"],
      "Стиль, прочность и современный дизайн в одном решении: элегантный внешний вид, надёжная конструкция и отличная шумоизоляция.",
      "DeBYxyNAO-I", "2026-10-02", sizes=["Бамбук в алюминиевом профиле"], color=("walnut", "Орех", "#5b3d2b")),
    P("dver-2-9-m", "doors", "mdf", "Дверь высотой 2,9 метра",
      ["DfeyWRLAGma_f3", "DfeyWRLAGma_f6", "DfeyWRLAGma_f0"],
      "Высокая дверь 2,9 метра в глубоком синем цвете — любые размеры, любой дизайн, любой цвет.",
      "DfeyWRLAGma", "2026-11-12", color=("navy", "Тёмно-синий", "#2a2f4f")),
    P("dveri-krashenye-stroy-siti", "doors", "mdf", "Крашеные двери с аркой",
      ["Dc-NnuON951_f6", "Dc-NnuON951_f2", "Dc-NnuON951_f3"],
      "Яркие крашеные двери с фрезерованной аркой — смотрите вживую в шоуруме «Строй-Сити Арка», бутик №1.",
      "Dc-NnuON951", "2026-09-06", color=("red", "Красный и зелёный", "#b5222c")),
    # ── Фасады и мебель ──
    P("fasady-na-zakaz", "furniture", "mdf", "Фасады на заказ",
      ["DdLryvYAa5U_f4", "DdLryvYAa5U_f2", "DdLryvYAa5U_f3", "Dc7n7Kii9hE_f7"],
      "Фасады для вашего идеального интерьера: плёнки ПВХ, крашеные фасады, натуральный шпон и радиусные фасады. Красим итальянскими материалами.",
      "DdLryvYAa5U", "2026-09-19", sizes=FAC, details=["Пишите в WhatsApp — рассчитаем стоимость"], color=("blue", "Любой цвет", "#2f86b3")),
    P("radiusnye-fasady-pvh", "furniture", "pvc", "Радиусные фасады из плёнки ПВХ",
      ["Ddoarp9gLqB_f6", "Ddoarp9gLqB_f1", "Ddoarp9gLqB_f3"],
      "Сложно, но мы сделали: радиусные фасады в плёнке ПВХ — изготовление радиусных углов любых размеров в Алматы.",
      "Ddoarp9gLqB", "2026-09-22", sizes=["Плёнка ПВХ"], color=("brown", "Шоколад", "#4d3528")),
    P("radiusnye-ugly", "furniture", "veneer", "Радиусные углы по вашему проекту",
      ["Dc5rN5IgGew_f3", "Dc5rN5IgGew_f6", "Dc5rN5IgGew_f2"],
      "Радиусные углы любых размеров и форм — в шпоне или ПВХ под ваш дизайн-проект.",
      "Dc5rN5IgGew", "2026-09-05", sizes=["Натуральный шпон", "Плёнка ПВХ"], color=("oak", "Шпон дуба", "#c7a273")),
    P("tv-zona-radius", "furniture", "veneer", "ТВ-зона с радиусными колоннами",
      ["DfKIKTpgVia_0", "DfKIKTpgVia_f1"],
      "Стильная ТВ-зона по дизайн-проекту: радиусные колонны в шпоне и радиусные элементы в плёнке. Мебель вашей мечты — на заказ.",
      "DfKIKTpgVia", "2026-11-02", sizes=["По дизайн-проекту"], color=("sand", "Песочный", "#d8c9b3")),
    P("metallicheskie-nozhki", "furniture", "metal", "Металлические ножки и каркасы",
      ["DdJKb8dgWBn_f5", "DdJKb8dgWBn_f6", "DdJKb8dgWBn_f7"],
      "Металлические ножки для столов, стульев и барных стоек — в собственном цехе под ваш размер и задачу: аккуратная сварка и порошковая покраска.",
      "DdJKb8dgWBn", "2026-09-18", sizes=["Столы", "Стулья", "Барные стойки", "Индивидуальный проект"], color=("black", "Чёрный", "#1a1a1a")),
]

ED = [
    "DfP7vyAPFdK_f6", "DdwZbU6o1mK_f2", "Dd0Rc3Psdqw_f3",
    "DdLryvYAa5U_f4", "Ddoarp9gLqB_f6", "DfKIKTpgVia_0",
    "DdJKb8dgWBn_f7", "Dc7n7Kii9hE_f2", "DdY_2ENg0WH_f2",
    "DgP73pjAtih_f4", "DgcvJqSg-IU_f6", "Dc-NnuON951_f6", "DdDWmgqt30s_f4", "Dc7n7Kii9hE_f6", "DfnB5QzAtnc_f3",
]
