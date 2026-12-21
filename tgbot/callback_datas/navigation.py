from aiogram.filters.callback_data import CallbackData


class SystemNavigation(CallbackData, prefix="sysnav"):
    to: str

class MenuSection(CallbackData, prefix="mensec"):
    name: str

class MenuNavigation(CallbackData, prefix="mennav"):
    to: str

class StatsNavigation(CallbackData, prefix="stnav"):
    to: str

class PlaceholdersNavigation(CallbackData, prefix="plhnav"):
    to: str
    by: str