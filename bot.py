from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State,StatesGroup
import logging
import asyncio
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command
from datas import add_to_db,show_users
from buttons import send_contact

class RegState(StatesGroup):
    name = State()
    phone = State()
    adress = State()
admin_id=7683110611
api = '8747696407:AAF3s35XDSxFFl8CqwoqpavEThSUWASiTek'
bot = Bot(api)
dp=Dispatcher()


@dp.message(Command('start'))
async def send_Salem(sms:types.Message):
    if admin_id==sms.from_user.id:
        await sms.answer(text='Salem ADMIN')
    else:
        await sms.answer(text='Hello')
@dp.message(F.text=='registration')
async def start_reg(sms:types.Message,state:FSMContext):
    await sms.answer(text='Axa, bizge atinizdi jazin')
    await state.set_state(RegState.name)
@dp.message(RegState.name)
async def save_name(sms:types.Message,state:FSMContext):
    await state.update_data(ati=sms.text)
    await sms.answer(text='Endi bizge nomerinizdi jiberin:',
                     reply_markup=send_contact)
    await state.set_state(RegState.phone)
@dp.message(RegState.phone)
async def save_phone(sms:types.Message,state:FSMContext):
    # print(sms.contact.phone_number)
    await state.update_data(nomer=sms.contact.phone_number)
    await sms.answer(text='Endi adresinizdi jazin')
    await state.set_state(RegState.adress)
@dp.message(RegState.adress)
async def save_all(sms:types.Message,state:FSMContext):
    await state.update_data(adress=sms.text)
    datas = await state.get_data()
    await state.clear()
    await add_to_db(
        id=sms.from_user.id,
        name=datas['ati'],
        phone=datas['nomer'],
        adress=datas['adress']
    )
async def main():
    await dp.start_polling(bot)


if __name__=='__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())



    # @dp.message(F.text=='registration')
# async def start_reg(sms:types.Message,state:FSMContext):
#     await sms.answer(text='Axa, bizge nomerinizdi jiberin:',
#                      reply_markup=send_contact)
