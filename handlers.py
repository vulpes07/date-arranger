import os
import re
import asyncio
import logging

from pathlib import Path
from dotenv import load_dotenv
from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    InlineKeyboardButton, InlineKeyboardMarkup,
    KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove, FSInputFile,
)

import database as db
import services
from texts import LANGS, SLOTS, t, all_t, slot_label, format_slot

load_dotenv()

router = Router()
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
BASE_DIR = Path(__file__).resolve().parent


def find_welcome_photo():
    folders = [BASE_DIR / "assets", BASE_DIR.parent / "assets", BASE_DIR]
    for folder in folders:
        if folder.is_dir():
            for p in sorted(folder.iterdir()):
                if p.stem.lower().startswith("welcome") and p.suffix.lower() in (".jpg", ".jpeg", ".png"):
                    return p
    logging.warning("Фото не найдено. Искал в: %s", [str(f) for f in folders])
    return None

class Reg(StatesGroup):
    name = State()
    age = State()
    gender = State()
    phone = State()
    location = State()


def is_admin(uid: int) -> bool:
    return uid == ADMIN_ID


LANG_KB = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
    InlineKeyboardButton(text="🇰🇬 Кыргызча", callback_data="lang_kg"),
    InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
], [
    InlineKeyboardButton(text="🇩🇪 Deutsch", callback_data="lang_de"),
    InlineKeyboardButton(text="🇺🇦 Українська", callback_data="lang_uk"),
]])


def main_kb(lang: str, uid: int) -> ReplyKeyboardMarkup:
    registered = db.is_registered(uid)
    rows = []
    if registered:
        rows.append([KeyboardButton(text=t(lang, "btn_date"))])
    if not registered:
        rows.append([KeyboardButton(text=t(lang, "btn_register"))])
    if is_admin(uid):
        rows.append([KeyboardButton(text=t(lang, "btn_admin"))])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)


def admin_kb(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text=t(lang, "btn_date"))],
        [KeyboardButton(text=t(lang, "btn_list"))],
        [KeyboardButton(text=t(lang, "btn_remove"))],
    ], resize_keyboard=True)


def slot_kb(lang: str) -> InlineKeyboardMarkup:
    buttons = [InlineKeyboardButton(text=slot_label(lang, i), callback_data=f"slot_{i}")
               for i in range(len(SLOTS))]
    return InlineKeyboardMarkup(inline_keyboard=[buttons[i:i + 2] for i in range(0, len(buttons), 2)])



async def send_start(msg: types.Message, user: types.User):
    lang = db.get_lang(user.id)
    text = t(lang, "start", name=user.first_name)
    kb = main_kb(lang, user.id)
    photo = find_welcome_photo()
    if photo:
        await msg.answer_photo(FSInputFile(photo), caption=text, reply_markup=kb)
    else:
        await msg.answer(text, reply_markup=kb)


@router.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Выберите язык 🌍\nТилди тандаңыз 🌍\nChoose the language 🌍\n"
        "Wählen Sie die Sprache 🌍\nОберіть мову 🌍",
        reply_markup=LANG_KB,
    )


@router.callback_query(F.data.startswith("lang_"))
async def choose_lang(callback: types.CallbackQuery, state: FSMContext):
    lang = callback.data[5:]
    if lang not in LANGS:
        await callback.answer()
        return
    db.set_lang(callback.from_user.id, lang)
    await state.clear()
    await callback.message.delete()
    await send_start(callback.message, callback.from_user)  # имя берём у callback.from_user, а не у бота
    await callback.answer()


@router.message(Command("info"))
async def cmd_info(message: types.Message):
    lang = db.get_lang(message.from_user.id)
    await message.answer(f"{message.from_user.full_name}, {t(lang, 'info')}",
                         reply_markup=main_kb(lang, message.from_user.id))



@router.message(Command("admin"))
@router.message(F.text.in_(all_t("btn_admin")))
async def admin_panel(message: types.Message):
    lang = db.get_lang(message.from_user.id)
    if not is_admin(message.from_user.id):
        await message.answer(t(lang, "no_access"))
        return
    await message.answer(t(lang, "admin_welcome", name=message.from_user.first_name),
                         reply_markup=admin_kb(lang))


@router.message(Command("list_users"))
@router.message(F.text.in_(all_t("btn_list")))
async def list_users_cmd(message: types.Message):
    lang = db.get_lang(message.from_user.id)
    if not is_admin(message.from_user.id):
        await message.answer(t(lang, "no_access"))
        return
    users = db.list_users()
    if not users:
        await message.answer(t(lang, "no_users"))
        return
    for (id_, name, age, gender, ph, lat, lon, uid, fn, ln, un) in users:
        address = await services.get_address(lat, lon) if lat is not None else "-"
        g = t(lang, gender) if gender in ("male", "female") else gender

        d = db.get_date(uid)
        if d:
            wd, s, e, date_iso, _ = d
            date_line = t(lang, "date_line", slot=format_slot(lang, wd, s, e), date=date_iso)
        else:
            date_line = t(lang, "date_none")

        card = t(
            lang, "user_card", id=id_, name=name, age=age, gender=g, phone=ph,
            username=un or "-", tg_name=f"{fn or ''} {ln or ''}".strip(), user_id=uid,
            address=address, lat=lat, lon=lon,
        )
        await message.answer(f"{card}\n{date_line}")
        await asyncio.sleep(1) 


@router.message(Command("remove_user"))
@router.message(F.text.in_(all_t("btn_remove")))
async def remove_user_cmd(message: types.Message):
    lang = db.get_lang(message.from_user.id)
    if not is_admin(message.from_user.id):
        await message.answer(t(lang, "no_access"))
        return
    users = db.list_users()
    if not users:
        await message.answer(t(lang, "no_users"))
        return
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"{u[0]}. {u[1]}", callback_data=f"remove_{u[0]}")] for u in users
    ])
    await message.answer(t(lang, "choose_remove"), reply_markup=kb)


@router.callback_query(F.data.startswith("remove_"))
async def do_remove(callback: types.CallbackQuery):
    lang = db.get_lang(callback.from_user.id)
    if not is_admin(callback.from_user.id):
        await callback.answer(t(lang, "no_access"), show_alert=True)
        return
    rid = int(callback.data.split("_")[1])
    db.remove_user(rid)
    await callback.message.edit_text(t(lang, "removed", id=rid))
    await callback.answer()



@router.message(F.text.in_(all_t("btn_date")))
async def date_start(message: types.Message):
    uid = message.from_user.id
    lang = db.get_lang(uid)
    if not db.is_registered(uid):
        await message.answer(t(lang, "need_register"), reply_markup=main_kb(lang, uid))
        return
    await message.answer(t(lang, "date_question"), reply_markup=slot_kb(lang))


@router.callback_query(F.data.startswith("slot_"))
async def slot_pick(callback: types.CallbackQuery):
    user = callback.from_user
    lang = db.get_lang(user.id)
    if not db.is_registered(user.id):
        await callback.answer(t(lang, "need_register"), show_alert=True)
        return
    i = int(callback.data[5:])
    if not 0 <= i < len(SLOTS):
        await callback.answer()
        return

    await callback.answer()
    await callback.message.edit_text(t(lang, "date_wait"))

    weekday, start, _ = SLOTS[i]
    hour = int(start.split(":")[0])
    label = slot_label(lang, i)
    lat, lon = db.get_user_location(user.id) or (None, None)
    _, _, end = SLOTS[i]
    db.save_date(user.id, weekday, start, end, services.next_date(weekday).isoformat())

    weather, compliment = await asyncio.gather(
        services.weather_advice(lang, label, weekday, hour, lat, lon),
        services.get_compliment(lang),
    )

    await callback.message.edit_text(
        f"{t(lang, 'date_result', slot=label)}\n\n{weather}\n\n{compliment}",
        parse_mode="HTML",
    )

    admin_lang = db.get_lang(ADMIN_ID)
    await callback.bot.send_message(
        ADMIN_ID,
        t(admin_lang, "admin_notify", name=user.full_name, username=user.username or "-",
          uid=user.id, slot=slot_label(admin_lang, i)),
    )



@router.message(Command("add_user"))
@router.message(F.text.in_(all_t("btn_register")))
async def reg_start(message: types.Message, state: FSMContext):
    lang = db.get_lang(message.from_user.id)
    await state.set_state(Reg.name)
    await message.answer(t(lang, "ask_name"), reply_markup=ReplyKeyboardRemove())


@router.message(Reg.name, F.text)
async def reg_name(message: types.Message, state: FSMContext):
    lang = db.get_lang(message.from_user.id)
    await state.update_data(name=message.text.strip())
    await state.set_state(Reg.age)
    await message.answer(t(lang, "ask_age"))


@router.message(Reg.age, F.text)
async def reg_age(message: types.Message, state: FSMContext):
    lang = db.get_lang(message.from_user.id)
    if not message.text.isdigit() or not 0 < int(message.text) < 120:
        await message.answer(t(lang, "age_err"))
        return
    await state.update_data(age=int(message.text))
    await state.set_state(Reg.gender)
    await message.answer(t(lang, "ask_gender"), reply_markup=InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, "male"), callback_data="gender_male")],
        [InlineKeyboardButton(text=t(lang, "female"), callback_data="gender_female")],
    ]))


@router.callback_query(Reg.gender, F.data.in_({"gender_male", "gender_female"}))
async def reg_gender(callback: types.CallbackQuery, state: FSMContext):
    lang = db.get_lang(callback.from_user.id)
    await state.update_data(gender=callback.data.split("_")[1])  
    await state.set_state(Reg.phone)
    await callback.message.answer(t(lang, "ask_phone"))
    await callback.answer()


@router.message(Reg.phone, F.text)
async def reg_phone(message: types.Message, state: FSMContext):
    lang = db.get_lang(message.from_user.id)
    phone = re.sub(r"[\s\-()]", "", message.text)
    if not phone.lstrip("+").isdigit() or not 7 <= len(phone.lstrip("+")) <= 15:
        await message.answer(t(lang, "phone_err"))
        return
    await state.update_data(ph_num=phone)
    await state.set_state(Reg.location)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=t(lang, "btn_location"), request_location=True)]],
        resize_keyboard=True,
    )
    await message.answer(f"{message.from_user.full_name}, {t(lang, 'ask_location')}", reply_markup=kb)


@router.message(Reg.location, F.location)
async def reg_location(message: types.Message, state: FSMContext):
    uid = message.from_user.id
    lang = db.get_lang(uid)
    data = await state.get_data()
    if not all(k in data for k in ("name", "age", "gender", "ph_num")):
        await state.clear()
        await message.answer(t(lang, "reg_error"), reply_markup=main_kb(lang, uid))
        return

    db.add_user(
        name=data["name"], age=data["age"], gender=data["gender"], ph_num=data["ph_num"],
        latitude=message.location.latitude, longitude=message.location.longitude,
        user_id=uid, first_name=message.from_user.first_name,
        last_name=message.from_user.last_name, username=message.from_user.username,
    )
    await state.clear()
    await message.answer(t(lang, "registered"), reply_markup=main_kb(lang, uid))


@router.message(Reg.location)
async def reg_location_wrong(message: types.Message):
    lang = db.get_lang(message.from_user.id)
    await message.answer(t(lang, "ask_location"))
