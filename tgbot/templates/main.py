import textwrap
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from utils import github_str_to_dt
from .. import callback_datas as calls


def error_text(placeholder: str):
    txt = textwrap.dedent(f"""
        <b>❌ Возникла ошибка </b>
        \n<blockquote>{placeholder}</blockquote>
    """)
    return txt


def back_kb(cb: str):
    rows = [[InlineKeyboardButton(text="⬅️ Назад", callback_data=cb)]]
    return InlineKeyboardMarkup(inline_keyboard=rows)


# golden_key, User Agent, прокси, таймаут, периодичность запросов и подключение к Telegram бот читает только при запуске
RESTART_NOTE = "\n\n❗ Изменения вступят в силу после перезапуска бота"


def restart_offer_kb(back_cb: str):
    rows = [
        [InlineKeyboardButton(text="🔄 Перезапустить сейчас", callback_data="restart_bot")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data=back_cb)]
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def confirm_kb(confirm_cb: str, cancel_cb: str):
    rows = [[
        InlineKeyboardButton(text="✅ Подтвердить", callback_data=confirm_cb),
        InlineKeyboardButton(text="❌ Отменить", callback_data=cancel_cb)
    ]]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def destroy_kb():
    rows = [[InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def new_release_text(release):
    tag = release["tag_name"]
    desc = release.get("body", "Без описания")
    url = release["html_url"]
    published_at = github_str_to_dt(
        release["published_at"]
    ).strftime("%d.%m.%Y %H:%M:%S")

    txt = textwrap.dedent(f"""
        <b>🚀 Доступна новая версия — <a href="{url}">{tag}</a></b>
        \n<b>💎 Изменения:</b>\n<blockquote>{desc}</blockquote>
        \n<b>📅 Дата выхода:</b> {published_at}
    """)
    return txt


def new_release_kb():
    rows = [
        [InlineKeyboardButton(text="⬇️ Установить", callback_data="install_update")],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def new_sign_text(user):
    username = "@" + user.username.replace("@", "")
    txt = textwrap.dedent(f"""
        <b>🔑 Новая авторизация</b>

        Пользователь <b>{username}</b> только что авторизовался в боте
        
        ❗ <b>Если это были не Вы</b>, как можно скорее перейдите в раздел <b>«🔑 Авторизации»</b> в меню бота и удалите этого пользователя, а после смените пароль от Telegram бота
    """)
    return txt


def do_action_text(placeholder: str):
    txt = textwrap.dedent(f"""
        <b>🧩 Действие</b>
        \n{placeholder}
    """)
    return txt


def log_text(title: str, text=""):
    txt = textwrap.dedent(f"""
        <b>{title}</b>
        \n{text}
    """)
    return txt


def log_new_mess_kb(chat_name: str):
    rows = [
        [
        InlineKeyboardButton(text="✏️ Ответить", callback_data=calls.RememberChatName(name=chat_name, do="send_mess").pack()),
        InlineKeyboardButton(text="⚡ Быстрый ответ", callback_data=calls.RememberChatName(name=chat_name, do="send_fast_reply").pack()),
        ],
        [InlineKeyboardButton(text="🚫 В ЧС", callback_data=calls.RememberChatName(name=chat_name, do="blacklist").pack())],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def log_new_order_kb(chat_name: str, order_id: str):
    rows = [
        [
        InlineKeyboardButton(text="✏️ Ответить", callback_data=calls.RememberChatName(name=chat_name, do="send_mess").pack()),
        InlineKeyboardButton(text="📦 Возврат", callback_data=calls.RememberOrderId(or_id=order_id, do="refund").pack()),
        ],
        [
        InlineKeyboardButton(text="⚡ Быстрый ответ", callback_data=calls.RememberChatName(name=chat_name, do="send_fast_reply").pack()),
        InlineKeyboardButton(text="🚫 В ЧС", callback_data=calls.RememberChatName(name=chat_name, do="blacklist").pack()),
        ],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def log_order_status_kb(chat_name: str):
    rows = [
        [InlineKeyboardButton(text="🚫 В ЧС", callback_data=calls.RememberChatName(name=chat_name, do="blacklist").pack())],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def log_blacklisted_order_kb(chat_name: str, order_id: str, refunded: bool = False):
    rows = []
    if not refunded:
        rows.append([InlineKeyboardButton(text="📦 Возврат", callback_data=calls.RememberOrderId(or_id=order_id, do="refund").pack())])
    rows.append([InlineKeyboardButton(text="🗑️ Убрать из ЧС", callback_data=calls.RememberChatName(name=chat_name, do="blacklist").pack())])
    rows.append([InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")])
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def log_new_review_kb(chat_name: str, order_id: str):
    rows = [
        [
        InlineKeyboardButton(text="💬🌟 Ответить на отзыв", callback_data=calls.RememberOrderId(or_id=order_id, do="answer_rev").pack()),
        InlineKeyboardButton(text="✏️ Ответить", callback_data=calls.RememberChatName(name=chat_name, do="send_mess").pack()),
        ],
        [
        InlineKeyboardButton(text="⚡ Быстрый ответ", callback_data=calls.RememberChatName(name=chat_name, do="send_fast_reply").pack()),
        InlineKeyboardButton(text="🚫 В ЧС", callback_data=calls.RememberChatName(name=chat_name, do="blacklist").pack()),
        ],
        [InlineKeyboardButton(text="❌ Закрыть", callback_data="destroy")]
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    return kb


def sign_text(placeholder: str):
    return f"<b>🔐 Авторизация</b>\n\n{placeholder}"


def call_seller_text(username: str, chat_id: str):
    txt = textwrap.dedent(f"""
        ❗ <b>{username}</b> вызывает вас в <a href="https://funpay.com/chat/?node={chat_id}">чат</a>
    """)
    return txt