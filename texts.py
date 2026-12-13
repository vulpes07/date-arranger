LANGS = ("ru", "kg", "en", "de", "uk")
LANG_NAMES = {"ru": "Russian", "kg": "Kyrgyz", "en": "English", "de": "German", "uk": "Ukrainian"}

T = {
    "start": {
        "ru": "👋 Привет, {name}! Вас приветствует бот для приглашения самой красивой девушки на свидание ❤️\n\nПеред использованием пройдите регистрацию. Если уже зарегистрированы, нажмите /info.\n\nЕсли хотите сменить язык, нажмите /start\n\nПо всем вопросам: @vulpes_07\n\nВыберите действие:",
        "kg": "👋 Салам, {name}! Сизди эң сулуу кызды жолугушууга чакыруучу бот тосуп алат ❤️\n\nКолдонуудан мурун катталыңыз. Эгер буга чейин катталган болсоңуз, /info басыңыз.\n\nТилди өзгөртүү үчүн /start басыңыз\n\nБардык суроолор боюнча: @vulpes_07\n\nАракетти тандаңыз:",
        "en": "👋 Hello, {name}! Welcome to the bot that invites the most beautiful girl on a date ❤️\n\nPlease register before using it. If you are already registered, press /info.\n\nTo change the language, press /start\n\nFor any questions: @vulpes_07\n\nChoose an action:",
        "de": "👋 Hallo, {name}! Willkommen beim Bot, der das schönste Mädchen zu einem Date einlädt ❤️\n\nBitte registrieren Sie sich vor der Nutzung. Wenn Sie bereits registriert sind, drücken Sie /info.\n\nUm die Sprache zu ändern, drücken Sie /start\n\nBei Fragen: @vulpes_07\n\nWählen Sie eine Aktion:",
        "uk": "👋 Привіт, {name}! Вітаю в боті, який запрошує найгарнішу дівчину на побачення ❤️\n\nПеред використанням пройдіть реєстрацію. Якщо вже зареєстровані, натисніть /info.\n\nЩоб змінити мову, натисніть /start\n\nЗ усіх питань: @vulpes_07\n\nОберіть дію:",
    },
    "ask_name": {
        "ru": "Введите ваше имя:", "kg": "Атыңызды жазыңыз:", "en": "Enter your name:",
        "de": "Geben Sie Ihren Namen ein:", "uk": "Введіть ваше ім'я:",
    },
    "ask_age": {
        "ru": "Введите свой возраст:", "kg": "Жашыңызды жазыңыз:", "en": "Enter your age:",
        "de": "Geben Sie Ihr Alter ein:", "uk": "Введіть свій вік:",
    },
    "age_err": {
        "ru": "Пожалуйста, введите возраст цифрами.", "kg": "Жашыңызды сан менен жазыңыз.",
        "en": "Please enter your age as a number.", "de": "Bitte geben Sie Ihr Alter als Zahl ein.",
        "uk": "Будь ласка, введіть вік цифрами.",
    },
    "ask_gender": {
        "ru": "Выберите пол:", "kg": "Жынысыңызды тандаңыз:", "en": "Choose your gender:",
        "de": "Wählen Sie Ihr Geschlecht:", "uk": "Оберіть стать:",
    },
    "male": {"ru": "Мужчина", "kg": "Эркек", "en": "Male", "de": "Mann", "uk": "Чоловік"},
    "female": {"ru": "Женщина", "kg": "Аял", "en": "Female", "de": "Frau", "uk": "Жінка"},
    "ask_phone": {
        "ru": "Введите номер телефона:", "kg": "Телефон номериңизди жазыңыз:",
        "en": "Enter your phone number:", "de": "Geben Sie Ihre Telefonnummer ein:",
        "uk": "Введіть номер телефону:",
    },
    "phone_err": {
        "ru": "Пожалуйста, введите номер телефона цифрами.", "kg": "Телефон номериңизди сан менен жазыңыз.",
        "en": "Please enter your phone number using digits.", "de": "Bitte geben Sie Ihre Telefonnummer in Ziffern ein.",
        "uk": "Будь ласка, введіть номер телефону цифрами.",
    },
    "ask_location": {
        "ru": "Отправьте вашу геолокацию: включите локацию на устройстве и нажмите кнопку ниже.",
        "kg": "Геолокацияңызды жөнөтүңүз: түзмөктө локацияны күйгүзүп, төмөнкү баскычты басыңыз.",
        "en": "Send your location: turn on location on your device and tap the button below.",
        "de": "Senden Sie Ihren Standort: Aktivieren Sie die Ortung auf Ihrem Gerät und tippen Sie auf die Schaltfläche unten.",
        "uk": "Надішліть вашу геолокацію: увімкніть локацію на пристрої та натисніть кнопку нижче.",
    },
    "btn_location": {
        "ru": "📍 Отправить локацию", "kg": "📍 Локация жөнөтүү", "en": "📍 Send location",
        "de": "📍 Standort senden", "uk": "📍 Надіслати локацію",
    },
    "registered": {
        "ru": "Ваши данные успешно сохранены! Спасибо за регистрацию, можете пользоваться ботом. Я вас люблю ❤️",
        "kg": "Дайындарыңыз ийгиликтүү сакталды! Каттоодон өткөнүңүз үчүн рахмат, ботту колдоно аласыз. Мен сизди сүйөм ❤️",
        "en": "Your data has been saved successfully! Thank you for registering, you can now use the bot. I love you ❤️",
        "de": "Ihre Daten wurden erfolgreich gespeichert! Vielen Dank für die Registrierung, Sie können den Bot jetzt nutzen. Ich liebe Sie ❤️",
        "uk": "Ваші дані успішно збережено! Дякую за реєстрацію, можете користуватися ботом. Я вас кохаю ❤️",
    },
    "reg_error": {
        "ru": "Ошибка: не хватает данных. Начните регистрацию заново.",
        "kg": "Ката: маалымат жетишсиз. Каттоону кайра баштаңыз.",
        "en": "Error: some data is missing. Please start the registration again.",
        "de": "Fehler: Daten fehlen. Bitte starten Sie die Registrierung erneut.",
        "uk": "Помилка: бракує даних. Почніть реєстрацію заново.",
    },
    "need_register": {
        "ru": "Пройдите регистрацию, чтобы воспользоваться функциями бота.",
        "kg": "Боттун мүмкүнчүлүктөрүн колдонуу үчүн катталыңыз.",
        "en": "Please register to use the bot.",
        "de": "Bitte registrieren Sie sich, um den Bot zu nutzen.",
        "uk": "Пройдіть реєстрацію, щоб скористатися ботом.",
    },
    "btn_register": {
        "ru": "➕ Зарегистрироваться", "kg": "➕ Катталуу", "en": "➕ Register",
        "de": "➕ Registrieren", "uk": "➕ Зареєструватися",
    },
    "btn_date": {
        "ru": "💌 Назначить свидание", "kg": "💌 Жолугушуу дайындоо", "en": "💌 Arrange a date",
        "de": "💌 Date vereinbaren", "uk": "💌 Призначити побачення",
    },
    "btn_admin": {
        "ru": "🛠 Админ-панель", "kg": "🛠 Админ панель", "en": "🛠 Admin panel",
        "de": "🛠 Admin-Panel", "uk": "🛠 Адмін-панель",
    },
    "btn_list": {
        "ru": "📋 Список пользователей", "kg": "📋 Колдонуучулардын тизмеси", "en": "📋 List of users",
        "de": "📋 Benutzerliste", "uk": "📋 Список користувачів",
    },
    "btn_remove": {
        "ru": "❌ Удалить пользователя", "kg": "❌ Колдонуучуну жок кылуу", "en": "❌ Remove user",
        "de": "❌ Benutzer entfernen", "uk": "❌ Видалити користувача",
    },
    "info": {
        "ru": "📋 Доступные команды:", "kg": "📋 Жеткиликтүү буйруктар:", "en": "📋 Available commands:",
        "de": "📋 Verfügbare Befehle:", "uk": "📋 Доступні команди:",
    },
    "admin_welcome": {
        "ru": "👋 Приветствую, администратор {name}!\n🛠 Вам доступны все функции.",
        "kg": "👋 Саламатсызбы, администратор {name}!\n🛠 Сизге бардык функциялар жеткиликтүү.",
        "en": "👋 Welcome, administrator {name}!\n🛠 All functions are available to you.",
        "de": "👋 Willkommen, Administrator {name}!\n🛠 Alle Funktionen stehen Ihnen zur Verfügung.",
        "uk": "👋 Вітаю, адміністраторе {name}!\n🛠 Вам доступні всі функції.",
    },
    "no_access": {
        "ru": "⛔ У вас нет доступа к этой функции.", "kg": "⛔ Бул функцияга кирүү укугуңуз жок.",
        "en": "⛔ You don't have access to this function.", "de": "⛔ Sie haben keinen Zugriff auf diese Funktion.",
        "uk": "⛔ У вас немає доступу до цієї функції.",
    },
    "no_users": {
        "ru": "В базе данных нет пользователей.", "kg": "Маалымат базасында колдонуучулар жок.",
        "en": "There are no users in the database.", "de": "Es sind keine Benutzer in der Datenbank.",
        "uk": "У базі даних немає користувачів.",
    },
    "choose_remove": {
        "ru": "Выберите пользователя для удаления:", "kg": "Жок кылуу үчүн колдонуучуну тандаңыз:",
        "en": "Choose a user to remove:", "de": "Wählen Sie den zu entfernenden Benutzer:",
        "uk": "Оберіть користувача для видалення:",
    },
    "removed": {
        "ru": "✅ Пользователь {id} удалён.", "kg": "✅ Колдонуучу {id} жок кылынды.",
        "en": "✅ User {id} was removed.", "de": "✅ Benutzer {id} wurde entfernt.",
        "uk": "✅ Користувача {id} видалено.",
    },
    "user_card": {
        "ru": "{id}. {name}\nВозраст: {age}\nПол: {gender}\nТелефон: {phone}\nUsername: @{username}\nИмя в Telegram: {tg_name}\nID: {user_id}\nЛокация: {address}\nКоординаты: {lat}, {lon}",
        "kg": "{id}. {name}\nЖашы: {age}\nЖынысы: {gender}\nТелефон: {phone}\nUsername: @{username}\nTelegram'дагы аты: {tg_name}\nID: {user_id}\nЛокация: {address}\nКоординаттар: {lat}, {lon}",
        "en": "{id}. {name}\nAge: {age}\nGender: {gender}\nPhone: {phone}\nUsername: @{username}\nTelegram name: {tg_name}\nID: {user_id}\nLocation: {address}\nCoordinates: {lat}, {lon}",
        "de": "{id}. {name}\nAlter: {age}\nGeschlecht: {gender}\nTelefon: {phone}\nUsername: @{username}\nTelegram-Name: {tg_name}\nID: {user_id}\nStandort: {address}\nKoordinaten: {lat}, {lon}",
        "uk": "{id}. {name}\nВік: {age}\nСтать: {gender}\nТелефон: {phone}\nUsername: @{username}\nІм'я в Telegram: {tg_name}\nID: {user_id}\nЛокація: {address}\nКоординати: {lat}, {lon}",
    },
    "date_question": {
        "ru": "💌 Когда пойдём на свидание? Выбери удобный день и время (сб и вс, 12:30–19:30):",
        "kg": "💌 Жолугушууга качан барабыз? Ыңгайлуу күндү жана убакытты тандаңыз (ишемби жана жекшемби, 12:30–19:30):",
        "en": "💌 When shall we go on a date? Pick a day and time that suits you (Sat & Sun, 12:30–19:30):",
        "de": "💌 Wann gehen wir aus? Wähle einen passenden Tag und eine Uhrzeit (Sa & So, 12:30–19:30):",
        "uk": "💌 Коли підемо на побачення? Обери зручний день і час (сб і нд, 12:30–19:30):",
    },
    "date_wait": {
        "ru": "⏳ Минутку, смотрю прогноз погоды...", "kg": "⏳ Бир азга күтүңүз, аба ырайын карап жатам...",
        "en": "⏳ One moment, checking the weather forecast...", "de": "⏳ Einen Moment, ich prüfe die Wettervorhersage...",
        "uk": "⏳ Хвилинку, дивлюся прогноз погоди...",
    },
    "date_result": {
        "ru": "💌 Время свидания: <b>{slot}</b>", "kg": "💌 Жолугушуу убактысы: <b>{slot}</b>",
        "en": "💌 Date time: <b>{slot}</b>", "de": "💌 Zeit des Dates: <b>{slot}</b>",
        "uk": "💌 Час побачення: <b>{slot}</b>",
    },
    "weather_fail": {
        "ru": "Не удалось получить прогноз погоды.", "kg": "Аба ырайы боюнча божомолду алуу мүмкүн болгон жок.",
        "en": "Couldn't get the weather forecast.", "de": "Die Wettervorhersage konnte nicht abgerufen werden.",
        "uk": "Не вдалося отримати прогноз погоди.",
    },
    "admin_notify": {
        "ru": "📅 Выбрано время свидания:\nПользователь: {name} (@{username}, ID: {uid})\nВремя: {slot}",
        "kg": "📅 Жолугушуу убактысы тандалды:\nКолдонуучу: {name} (@{username}, ID: {uid})\nУбакыт: {slot}",
        "en": "📅 Date time selected:\nUser: {name} (@{username}, ID: {uid})\nTime: {slot}",
        "de": "📅 Date-Zeit ausgewählt:\nBenutzer: {name} (@{username}, ID: {uid})\nZeit: {slot}",
        "uk": "📅 Обрано час побачення:\nКористувач: {name} (@{username}, ID: {uid})\nЧас: {slot}",
    },
    "date_line": {
        "ru": "💌 Свидание: {slot} ({date})",
        "kg": "💌 Жолугушуу: {slot} ({date})",
        "en": "💌 Date: {slot} ({date})",
        "de": "💌 Date: {slot} ({date})",
        "uk": "💌 Побачення: {slot} ({date})",
    },
    "date_none": {
        "ru": "💌 Свидание: пока не выбрано",
        "kg": "💌 Жолугушуу: азырынча тандала элек",
        "en": "💌 Date: not chosen yet",
        "de": "💌 Date: noch nicht gewählt",
        "uk": "💌 Побачення: ще не обрано",
    },
}


def t(lang: str, key: str, **kw) -> str:
    text = T[key].get(lang) or T[key]["ru"]
    return text.format(**kw) if kw else text


def all_t(key: str) -> set:
    """Все переводы ключа (для фильтров по тексту кнопок)."""
    return set(T[key].values())



DAYS = {
    5: {"ru": "СБ", "kg": "Ишм", "en": "Sat", "de": "Sa", "uk": "СБ"},
    6: {"ru": "ВС", "kg": "Жек", "en": "Sun", "de": "So", "uk": "НД"},
}


def _build_slots():
    slots = []
    for h in range(12, 20):
        for m in (0, 30):
            start_min = h * 60 + m
            if start_min < 12 * 60 + 30 or start_min > 19 * 60:
                continue
            end_min = start_min + 30
            s = f"{start_min // 60}:{start_min % 60:02d}"
            e = f"{end_min // 60}:{end_min % 60:02d}"
            for weekday in (5, 6):
                slots.append((weekday, s, e))
    return slots


SLOTS = _build_slots()  


def format_slot(lang: str, weekday: int, s: str, e: str) -> str:
    return f"{DAYS[weekday][lang]} {s} - {e}"


def slot_label(lang: str, i: int) -> str:
    weekday, s, e = SLOTS[i]
    return format_slot(lang, weekday, s, e)



