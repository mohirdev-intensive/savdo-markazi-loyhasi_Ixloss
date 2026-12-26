"""All visible site texts in one place (PRD F10).

Templates never hold readable text: they ask for a key with {% t "key" %}
(see catalog/templatetags/site_texts.py). The MVP is Uzbek only, but TEXTS is
keyed by language, so Russian or English can be added later by adding one more
block here; the templates stay untouched.

Admin screens use Django's own Uzbek translation and the verbose names in
models.py; they are not part of the public site texts.
"""

import logging

logger = logging.getLogger(__name__)

LANGUAGE = "uz"

TEXTS = {
    "uz": {
        # Shared layout
        "site.name": "Savdo markazi",
        "site.description": "Savdo markazidagi do'konlar, kategoriyalar va aksiyalar.",
        "nav.skip": "Asosiy qismga o'tish",
        "nav.menu": "Menyu",
        "nav.label": "Asosiy menyu",
        "nav.home": "Bosh sahifa",
        "nav.stores": "Do'konlar",
        "nav.promotions": "Aksiyalar",
        "nav.map": "Xarita",
        "nav.search": "Qidirish",
        "demo.banner": "Bu sayt demo: ko'rsatilgan do'konlar va aksiyalar namunaviy ma'lumot, haqiqiy emas.",
        "footer.note": "© {year} Savdo markazi. Namuna ma'lumotlar bilan ishlaydigan demo.",
        "footer.admin": "Admin",
        # Home page
        "home.title": "Do'konlar va aksiyalar bir joyda",
        "home.lead": "Savdo markazidagi do'konlarni toping va aksiyalardan birinchi bo'lib xabardor bo'ling.",
        "home.search_label": "Do'kon yoki kategoriya nomi",
        "home.search_placeholder": "Masalan: poyabzal",
        "home.search_button": "Qidirish",
        "home.categories": "Kategoriyalar",
        "home.category_count": "{n} ta do'kon",
        "home.categories_empty": "Hozircha kategoriyalar qo'shilmagan.",
        "home.promos": "Joriy aksiyalar",
        "home.promos_empty": "Hozircha faol aksiyalar yo'q.",
        "home.until": "{date} gacha",
        "home.stat_stores": "do'kon",
        "home.stat_floors": "qavat",
        "home.stat_promos": "aksiya",
        "home.strip_text": "Har bir do'kon haqida ma'lumot, joylashuv va aksiyalar shu portalda yig'iladi.",
        "home.strip_button": "Barcha do'konlar",
        "home.promos_all": "Barcha aksiyalar",
        # Promotions page
        "promos.title": "Aksiyalar",
        "promos.lead": "Hozir amalda bo'lgan aksiyalar va tez orada boshlanadiganlari. Muddati o'tganlari ko'rsatilmaydi.",
        "promos.found": "{n} ta aksiya",
        "promos.empty": "Hozircha faol aksiyalar yo'q.",
        "promos.from": "{date} dan",
        "promos.upcoming": "Tez orada",
        "promos.upcoming_lead": "Bu aksiyalar hali boshlanmagan.",
        "promos.starts": "{date} dan boshlanadi, {end} gacha",
        "promos.store": "Do'kon: {store}",
        # Store list and search
        "stores.title": "Do'konlar",
        "stores.search_label": "Do'kon yoki kategoriya nomi",
        "stores.search_placeholder": "Masalan: poyabzal",
        "stores.search_button": "Qidirish",
        "stores.categories_label": "Kategoriyalar",
        "stores.all": "Hammasi",
        "stores.found": "{n} ta do'kon topildi",
        "stores.empty": "Hech narsa topilmadi. Boshqa so'z yoki kategoriyani sinab ko'ring.",
        "stores.reset": "Filtrni tozalash",
        "stores.floors": "Qavat: {floors}",
        "stores.no_floor": "Joylashuvi kiritilmagan",
        # Store card
        "store.back": "Barcha do'konlar",
        "store.categories": "Kategoriyalar",
        "store.location": "Joylashuvi",
        "store.zone_line": "{floor}, {label}",
        "store.hours": "Ish vaqti",
        "store.phone": "Telefon",
        "store.telegram": "Telegram",
        "store.no_info": "Ma'lumot kiritilmagan",
        "store.promos": "Joriy aksiyalar",
        "store.photo_alt": "{name} rasmi",
        "store.show_on_map": "Xaritada ko'rsatish",
        "store.view_on_map": "Xaritada ko'rish",
        "store.gallery": "Galereya",
        "store.gallery_alt": "{name}, rasm {n}",
        # Map
        "map.title": "Xarita",
        "map.floors_label": "Qavatlar",
        "map.plan_label": "{floor} rejasi. Do'konni bosing.",
        "map.hint": "Do'kon zonasini bosing yoki pastdagi ro'yxatdan tanlang.",
        "map.zone_label": "{store}, {floor}, {label}",
        "map.popup_open": "Do'kon kartochkasi",
        "map.popup_where": "Joylashuvi: {where}",
        "map.list_title": "Bu qavatdagi do'konlar",
        "map.list_empty": "Bu qavatda do'konlar yo'q.",
        "map.no_floors": "Hozircha qavatlar qo'shilmagan.",
        "map.selected": "Tanlangan do'kon: {store}",
        "map.other_floor": "{store} bu qavatda emas. Joylashuvi:",
        "map.no_zone": "{store} uchun xaritada joy belgilanmagan.",
        "map.legend_selected": "Tanlangan do'kon",
        "map.legend_other": "Boshqa do'konlar",
        # Errors
        "error.404_title": "Sahifa topilmadi",
        "error.404_text": "Bunday sahifa yo'q yoki ko'chirilgan.",
        "error.429_title": "Juda ko'p so'rov",
        "error.429_text": "Biroz kuting va qayta urinib ko'ring.",
        "error.home": "Bosh sahifaga qaytish",
        "error.api_429": "Juda ko'p so'rov. Biroz kuting.",
        "error.api_not_found": "Bunday kategoriya yo'q.",
    },
}


def get_text(key: str, **params) -> str:
    """Return the text for `key`, filling {placeholders} from params.

    A missing key must never crash a page, so it logs a warning and shows the
    key itself; the tests make sure every key used in a template exists.
    """
    try:
        text = TEXTS[LANGUAGE][key]
    except KeyError:
        logger.warning("Missing site text: %s", key)
        return key
    return text.format(**params) if params else text
