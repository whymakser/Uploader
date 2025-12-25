import asyncio
from pyrogram.enums import ParseMode

async def example_cmd(client, message, args):
    await message.edit("<blockquote><emoji id=5891211339170326418>⌛️</emoji> <b>Example processing...</b></blockquote>", parse_mode=ParseMode.HTML)
    await asyncio.sleep(2)
    
    res = (
        f"<emoji id=5897962422169243693>👻</emoji> <b>Example Module</b>\n"
        f"<blockquote><emoji id=5776375003280838798>✅</emoji> <b>Status:</b> <code>Working</code>\n"
        f"<b>Args:</b> <code>{args if args else 'None'}</code></blockquote>"
    )
    await message.edit(res, parse_mode=ParseMode.HTML)

def register(app, commands, module_name):
    commands["example"] = {"func": example_cmd, "module": module_name}
