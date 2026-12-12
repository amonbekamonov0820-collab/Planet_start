from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import VIP_MONTHLY_PRICE_TEXT, VIP_COIN_PRICE, VIP_COIN_DAYS


def movie_action_buttons(movie_code: str):
    buttons = [
        [InlineKeyboardButton(text="💬 Do'stga ulashish", switch_inline_query=f"kino_{movie_code}")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def vip_purchase_buttons():
    buttons = [
        [InlineKeyboardButton(
            text=f"💎 1 Oylik VIP - {VIP_MONTHLY_PRICE_TEXT}",
            callback_data="vip_buy_money",
        )],
        [InlineKeyboardButton(
            text=f"🪙 Coin evaziga VIP olish ({VIP_COIN_PRICE} coin = {VIP_COIN_DAYS} kun)",
            callback_data="vip_buy_coins",
        )],
        [InlineKeyboardButton(text="🎟 Promo kod", callback_data="vip_promo")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def admin_remove_list_buttons(admin_ids: list):
    buttons = [
        [InlineKeyboardButton(text=f"🗑 {aid} ni o'chirish", callback_data=f"deladmin_{aid}")]
        for aid in admin_ids
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def custom_buttons_manage_list(buttons_rows):
    buttons = [
        [InlineKeyboardButton(text=f"🗑 {b['button_text']}", callback_data=f"delbtn_{b['id']}")]
        for b in buttons_rows
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
