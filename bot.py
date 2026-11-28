#𝐌𝐔𝐋𝐓𝐈 𝐔𝐒𝐄𝐑𝐁𝐎𝐓 𝐒𝐘𝐒𝐓𝐄𝐌 𝐁𝐘 𝐍𝐔𝐋𝐋

import sys

def check_branding():
    try:
        with open(__file__, 'r', encoding='utf-8') as f:
            content = f.read()
            
            if "#𝐌𝐔𝐋𝐓𝐈 𝐔𝐒𝐄𝐑𝐁𝐎𝐓 𝐒𝐘𝐒𝐓𝐄𝐌 𝐁𝐘 𝐍𝐔𝐋𝐋" not in content:
                print("Error: Unauthorized Modification Detected!")
                print("Original branding missing. Closing script...")
                sys.exit()
    except Exception:
        sys.exit()

check_branding()

print("Script started successfully!")


import asyncio
import os
import json
import random
import time
import re
import shutil
import subprocess
from typing import Dict, Set, List, Optional, Callable
from dataclasses import dataclass, field
from collections import defaultdict
from telethon import TelegramClient, events, errors
from telethon.tl.functions.account import UpdateProfileRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest
from telethon.tl.functions.channels import EditAdminRequest, InviteToChannelRequest
from telethon.tl.functions.messages import EditChatAdminRequest
from telethon.tl.types import ChatAdminRights, ReactionEmoji
from telethon.tl import functions

try:
    from pytgcalls import PyTgCalls
    VOICE_OK = True
except Exception:
    PyTgCalls = None
    VOICE_OK = False




# ============ CONFIGURATION ============
API_ID = 39942980 #swap your api id
API_HASH = "0e389bfafc27fd7a43092112663f1398"

# Session storage
SESSIONS_DIR = "sessions"  #don't change
CONFIG_FILE = "userbot_config.json" #don't change

# Voice / call settings
CALL_AUDIO_DIR = "call_audio"      # global slots shared by all accounts
MAX_VOLUME = 200                   # 200 = maximum output volume py-tgcalls allows
MAX_SLOTS = 5


# ============ GLOBAL OWNERS ============
# Primary owner (first one is written to config on setup). More can be added at
# runtime with `-gaddowner` (reply) or by listing them in config "owner_ids".
GLOBAL_OWNER_ID: Optional[int] = 123456789 #this will be controlling id userbot won't run on this
GLOBAL_OWNER_IDS: Set[int] = set()

# ============ TEXT LOOPS ============
TEXT_LOOPS = {
    "null": [
        "Teri ma Kali randy 💔🦋",
        "Chal Ma Chuda mere se 🖕",
        "Chal Muje ko Baap Bol",
        "Teri ma mar du randyke 😂🦋",
        "KHAKE BURGUR TERI MA CHODU GHAR GHAR",
        "BAAP BOL MUJHE GAREEB",
        "Teri ma bhooki randy",
        "Chal na gawar",
        "Hakla kyun rha tu😂"
    ],
    "rebel": [
        "Cʜᴀᴘᴀʟ Kʜᴀ Mᴄ KsᴍK 🤢🤮🖕🏻🖕🏻",
        "Gᴜʟᴀᴍ Kᴇ ʟᴀᴅᴋᴇ 121 Fʏᴛᴇʀ ʙᴀɴᴇɢᴀ Tᴍᴋᴄ 😂🔥🔥",
        "Tᴇʀᴇ Mᴀᴀ ᴋɪ CHᴜᴛ ᴍ Sᴇ Bᴀᴅʙᴜ Aʀʜɪ Cʜᴜᴛ ᴋᴇsᴇ ᴍᴀʀᴜ ᴜsᴋɪ 🤮🤢",
        "Sɪʟᴀɪ Wᴀʟʏ Kᴇ ʟᴀᴅᴋᴇ Tᴇʀɪ ᴍᴀᴀ Kᴀ ʙʜᴏsᴅᴀ Sɪʟ Dᴜ?? 🧵🧵",
        "Tᴇʀɪ Mᴀᴀ Gʏᴍɴᴀsᴛɪᴄs 🤸🏻🤸🏻 Kʀᴛᴇ Kʀᴛᴇ Cʜᴜᴅɪ 🥵🔥",
        "UᴛʜUᴛʜUTʜ Tᴇʀɪ ᴍᴀᴀ ᴋᴏ Wᴀᴅɪʏᴏɴ Mᴇɪ Cʜᴏᴅᴜᴜɴ 🤸🏻🔥😂",
        "Tᴇʀɪ ᴍᴀᴀ Kᴇ ɴᴜᴅᴇs ᴋᴏ Vᴘs Eᴅɪᴛ ʙɴᴀ ᴅᴜ?? 👑🔥😂",
    ],
    "akshu": [
        "Gᴜʟᴀᴍɪ ᴋʀ ——➤(🎀)",
        "Tᴇʀɪ Mᴀ Cʜᴜᴅɪ ——➤(🎀)",
        "Sᴀʟᴀᴍ Tʜᴏᴋ ——➤(🎀)",
        "Cʜɪɴᴀᴀʀ ——➤(🎀)",
        "Mᴀᴢᴅᴏᴏʀ ——➤(🎀)",
        "Hᴀᴡᴀʙᴀᴢᴢ ——➤(🎀)",
        "अब्बू  ʙᴏʟ——➤(🎀)",
        "Tmkl ——➤(🎀)",
        "Kᴀᴍᴢᴏʀ Kᴜᴛɪʏᴀ ——➤(🎀)",
        "Bʜᴇᴇᴋ Mᴀɴɢ ——➤(🎀)",
        "RɴᴅɪMᴏɴ ——➤(🎀)",
        "Cʜᴜᴅᴀɪ Kɪᴅᴅᴇ ——➤(🎀)",
        "Gʜᴀᴛɪʏᴀ Bᴇᴛᴀ ——➤(🎀)",
        "Tᴇʀᴀ Bᴀᴀᴘ ʜᴜ ——➤(🎀)",
        "GAɴᴅ Mᴀʀᴀ ᴍᴜʟʟᴇ ——➤(🎀)",
        "Cʜᴜᴅᴇɢɪ Tᴇʀɪ MA ——➤(🎀)",
        "BɪᴛCʜ ——➤(🎀)",
        "HɪJᴅᴜSᴏɴ ——➤(🎀)",
        "Nᴀʟɪ Sᴀғ Kᴀʀ ᴊAᴋᴇ ——➤(🎀)",
        "GʜɪNᴏɴɪ Rɴ Dz ——➤(🎀)",
        "Cʜᴏᴛɪ Jᴀᴀᴛ ——➤(🎀)",
        "TᴇRɪ Mᴀ Kalwɪ ——➤(🎀)",
        "HɪJᴀB PᴇʜᴇN ——➤(🎀)",
        "Tᴍᴋc Mᴇ KᴏYʟA ——➤(🎀)"
    ],
    "dipesh": [
        "𝐂ʜʟ ʜᴀᴛ ɢᴀᴡᴀʀ ᴋɪ ᴀᴜʟᴀᴀᴅ ᴊɪᴛɴᴀ ᴛᴜ ʙᴏʟᴇɢᴀ ᴜᴛɴɪ ᴛᴇʀɪ ᴍᴀᴀ ᴄʜᴜᴅᴇɢɪ ! 😆😆😆😆😆😆😆",
        "𝐓ᴇʀɪ ᴍᴀᴀ ꜱᴇ ᴘᴜᴄʜɴᴀ ᴛᴇʀᴀ ʀᴇᴀʟ ʙᴀᴀᴘ ᴋᴏɴ ʜᴀɪ ᴡᴏ ᴍᴇʀᴀ ɴᴀᴀᴍ ʟᴇɢɪ ¡ 😍😍😍😍😍😍😍",
        "𝐓ᴇʀɪ ᴍᴀᴀ ᴋᴀ ᴋʜᴀꜱᴀᴍ ᴋʜᴀᴀꜱ ʜᴜ 🥹🥹🥹🥹🥹🥹🥹🥹🥹",
        "𝐂ʜʟ ʜᴀᴛ ʟᴡᴅᴇ ɢᴀʀᴇᴇʙ ᴛᴇʀɪ ᴍᴀᴀ ᴄʜᴜᴅ ᴋʀ ᴅᴀꜰᴀɴ ᴇʏ ¡ 😉😉😉😉😉😉😉😉😉😉😉",
        "𝐂ʜᴜᴘ ʀɴᴅʏᴋᴇ ʟᴀᴅᴋᴇ ᴍꜱɢ ᴍᴛ ᴋʀ ᴡʀɴᴀ ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ᴇxᴛʀᴀ ᴄᴏᴅ ᴅᴜɢᴀ ¡ 🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥🤥",
        "𝐓ᴇʀɪ ᴍᴀᴀ ᴋɪ ᴄʜᴜᴛ ᴍɪᴇ ᴜɴɢʟɪ ᴋʀ ʀʜᴀ 𝐔ᴄʜᴀᴋ ᴍᴛ ʟᴡᴅᴇ 🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻🖕🏻",
        "𝐀ᴀᴊ ᴛᴇʀɪ ᴍᴀᴀ ʙʜᴇɴ ᴍᴀᴜꜱɪ ꜱᴀꜱᴜ ᴍᴀᴀ ʙᴜᴀᴀ ꜰᴜꜰᴀ ꜱʙ ᴄʜᴜᴅᴇɢᴇ 😆😆😆😆😆😆😆😆😆😆",
        "𝐓ᴇʀɪ ᴍᴀᴀ ᴋᴏ ᴄʜᴏᴅ ᴋʀ ᴍᴀɪɴ ʀᴏᴀᴅ ᴘʀ ꜰᴇᴋ ᴅᴜɢᴀ ʟᴇɴᴇ ᴀᴊᴀɴᴀ ꜱʜᴀʀᴘ 7:00ᴘ.ᴍ. 😆😆😆😆🖕🏻🖕🏻🖕🏻😆😆🖕🏻🖕🏻🖕🏻🖕🏻😆😆🖕🏻🖕🏻😆😆"
    ],
    "marco": [
        "Teri ma Kali randy 💔🦋",
        "Chal Ma Chuda mere se 🖕",
        "Chal 𝐍ᴜʟʟ Baap Bol",
        "Teri ma mar du randyke 😂🦋",
        "KHAKE BURGUR TERI MA CHODU GHAR GHAR",
        "BAAP BOL MUJHE GAREEB",
        "Teri ma bhooki randy",
        "Chal na gawar",
        "Hakla kyun rha tu😂",
        "𝒯𝑒𝑟𝑖 𝑀𝑎 𝐺𝑎𝑑ℎ𝑒 𝐾𝑎 𝐿𝑜𝑑𝑎 𝐿𝑒𝑡𝑖 𝒉𝒆𝒉𝒆😂",
        "Tᴇʀᴀ ʙᴀᴀᴘ Sᴛᴀᴛɪᴏɴ Mᴀɪ ʟᴀɴɢᴅᴀ Cʜᴀʟᴛᴀ 😂",
        "𝘛𝘦𝘳𝘪 𝘉𝘦𝘩𝘦𝘯 𝘒...𝘒𝘩𝘶𝘭𝘦𝘦 𝘈𝘢𝘮 𝘗𝘦𝘭𝘶 𝘒𝘶𝘵𝘪𝘺𝘢 𝘣𝘢𝘯𝘢𝘬𝘦 TERA BHAI Bʜɪ TᴇRᴇ JᴀIsA KʀᴛA TʜA Usʜᴇ ʜɪᴊᴅᴀ ʙᴀɴᴀ ᴅɪʏᴀ😂",
        "Cʜᴜᴘ Bɪʜᴀʀɪ ʙᴀᴜɴᴇ😂",
        "𝑻𝒆𝒓𝒊 𝑴𝒂 𝑺𝒂𝒕𝒓𝒂𝒏𝒈𝒊 𝑹𝒂𝒏𝒅🩷🤍🩶🖤💜👌🏻",
        "Cʜᴜᴅᴋᴇ Pɢʟ Bᴀɴ Gʏᴀ ᴄʏᴀ 😂",
        "HɪJᴅᴏ Kᴇ RᴀJᴀ TᴜJʜE MᴇRᴇ LᴀNᴅ Kɪ sᴀʟᴀMɪ 😂",
        "Zᴏᴏ Kᴇ GᴏRɪLᴀ Sᴇ Tᴇʀɪ Mᴀ CʜᴜDᴡAU Oʀ ʙᴀᴄᴄʜᴇ Kᴀ NᴀMᴇ ᴅᴜ LADCHT DAS",
        "GᴀO Kᴇ SᴀRᴘᴀNᴄʜ Nᴇ Tᴇʀɪ Mᴀ ᴄʜᴏᴅɪ😂",
        "Chup rndyk kone mein baith 😂😂😂",
        "Teri Maa Ke भोसड़े में Theater Kholke सैयारा चाला दूंगा 🔈🔈🔥🔥🔥🔥😂😂😂🔈🔈🔈",
        "_✍🏻 𝐘ᴇ 𝐃ᴇKʜ ˢᶜʳⁱᵖᵗ ˡⁱᵏʰ ʳᵃʰᵃ ʰᵘ 𝐓ᴇʀɪ 𝐌ᴀA 𝐊ᴇ 𝐁ʜ𝐎sᴅᴇ 𝐌ᴇIɴ 😂😂😂",
        "SᴜAʀ TᴇRɪ MᴀA Kɪ CʜUᴛ 😌😌💤💤",
        "𝐓𝐔 𝐈𝐃𝐑 𝐂𝐎𝐌𝐄𝐁𝐀𝐂𝐊 𝐃𝐄𝐓𝐀 𝐑𝐄𝐇 𝐆𝐘𝐀 𝐔𝐃𝐇𝐑  𝐓ᴇʀ𝐈 𝐌ᴀA 𝐂ʜᴜᴅ 𝐆ʏɪ 🩷🩶🩵",
        "Choding ho rhi hai teri maa ki 😬👨🏻‍💻🔥",
        "Teri Maa Ki Chut Mein Loda Daluga Beta 🥵💯",
        "🧐 Teri maa ka bh🤪sda dikh rha hai 😎",
        " 😉🔥 Cya 😉🔥 re 😉 🔥 sapri 😉🔥 try 😉🔥 maa 😉🔥 tujh 😉🔥 nehlati 😉🔥 ny 😉🔥 ey 😉🔥 Cya 😉🔥",
        " Oye Madarchod Uth 😤😡🥵 Teri Maa Ka Choding Tem 😈👻🦶🏻",
        " Teri Maa Ko Football ⚽ bnake uske 𝗕𝗛😈𝗦𝗗𝗘 pe laat 🦶🏻 marunga 🤩🔥",
        "इस मंगलवार को ᴛᴇʀɪ ᴍᴀᴀ ᴋɪ ᴄʜᴜᴛ ᴋᴀ ʙʜᴀɴᴅᴀʀᴀ ʜᴏɢᴀ 😈😘👌🏻",
        " TᗴᖇI ᗰᗩᗩ Kᗩ ᗷOOᖇ ᗷᗴTᗩ 🤣🤮🔥😏🔥😂💞🌧️",
        "𝐌𝐀𝐀 𝐊𝐄 𝐋𝐎𝐃𝐄 🤮",
        "𝗣𝗘𝗛𝗟𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨𝗚𝗔 𝗙𝗜𝗥 𝗧𝗘𝗥𝗜 𝗠𝗔A 😆😂😆🔥🤢😂🤍😤",
        "ƇӇƲƤ ƬЄƦƖ Mƛƛ Ƙƛ ƁӇƠƧƊƛ ♻️",
        " 𝘚𝘱𝘢𝘮𝘮𝘦𝘳 𝘣𝘢𝘯𝘦𝘨𝘢 𝘳𝘢𝘯𝘥𝘪𝘬𝘦 🤢🔥",
        " 𝐀𝐉𝐀 𝐌🇨 𝐁𝐀𝐍𝐀𝐔 𝐓𝐔𝐉𝐇𝐄 𝐒𝐏𝐀𝐌𝐌𝐄𝐑 👻💥🤍😹👑",
        " 😍 Teri 😡 Randi 🤪 Maa 😤 Ko 😎 Pel 😭 Dunga 😍",
        "Idhar Aa Beta 🤪💔 Teri Maa Chodu 😂😘",
        " Oye Mazdur kaam pe ja 🔥⛏️🔥⛏️⛏️🔥⛏️💞💞🔥💞⛏️🔥💞⛏️⛏️",
        "Teri Maa Chodne K liye Pura Gc Khada Hai 🥴😁🩷💯",
        " Teri Maa Bio Mein #Proudrandi 💔🥀 likhti hai 🤩🔥🩷",
        "Rndyk lund se utr 😩👏🏻",
        "Arey Yarr Apni Maa Matt Nangi Kar 😩🔥💞😩⛏️🔥🥀🤩💞😩🔥😩🩷💞",
        " Tu hasta reh gya yaaro mein 😁💯💔 Teri maa chudgyi baazaro mein 😂🌹",
        "Teri Maa Chudwa denge re 🪖🔥⛏️🥴🤪💔🩷💯😁😩💞",
        " 🩷 Gud ❤️ nyt 🧡 rndyk 💛 kal 🩵 Aaunga 💙 Teri 🖤 Maa 🩶 Chodne 🤍",
        " 🥶 Are 😱 Mc 😩 Ye 🤔 Kaise 🤪 Kiya 😏 Teri 😎 Maa 😬 Randi 🙄 Hai 🤮 100% 😂",
        "🩷🩵🤍🩶🖤❤️💚 Ye sare dill teri maa k naam beta 😂😜🔥",
        " Hat peche hat tera baap Null aya 😂😂🥴😹🤲🏻💪🏻",
        "Leave le rndyk psnd nai aya tu meko 🤢👎🏻",
        "Teri maa chodu 💯 if yes then reply to my message 💀💀💀💪🏻🔥💯👆🏻💔😂😂💔💔💔",
        "😹 Tᴇʀɪ 🤪 RᴀNᴅɪ 😫 MᴀA 🤗 Kᴇ 🤢 BᴜR 🤣 Pᴇ 😤 LᴀAᴛ 🙄 MᴀR 😆 Kᴇ 😍 Tᴇʀɪ 😍 BᴇHᴇN 😈 CʜOᴅ 😅 DᴜGᴀ 🤩",
        "GᴀRᴇᴇʙ Ghar Ke Ladke Baap Log Ke Gc Mein Kya Krr Rha 🤢👞",
        " 🔮 𝐘𝐄 𝐃𝐄𝐊𝐇 𝐉𝐀𝐃𝐔 𝐒𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐂𝐇𝐎𝐃 𝐃𝐈y𝐚 😂🪄😂🪄", 
        " Teri Maa Ko बाहुबली style mein chodunga 🥶💔🤪😹", 
        "Tumhare Pitashree 𝐇ᴀɪ 𝐇ᴀᴍ 💯🔥🗿🌙",
        " Tery behn bole fuck me daddy 😍🌹💋", 
        " Cover le सस्ती रंडी k काले बच्चे 🤢🤮🖕🏻🥀"
    ],
    "sid": [
        "𓂃˖˳·˖ ִֶָ ⋆[HIJDA]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[R9D]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[GAY]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[CHAMAR]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[GAREEB]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[LND LE]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[तेरी मा रंडी]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[चुदाई खा]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ GAND MARA ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[JNL]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ TMKC ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ TBKC ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ TMKL ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ KMZR ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ BAUNA ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ KALWA ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ MOTE ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ MA CHUDA ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ BEHEN CHOD ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ MADARCHOD ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ",
        "𓂃˖˳·˖ ִֶָ ⋆[ KUTTA CHOD ]⋆ ִֶָ˖·˳˖𓂃 ִֶָ", 
    ],
    "arcons": [
        "Bᴀᴡᴀsɪʀ Kᴀ Mᴀʀɪᴢ",
        "HɪJᴅᴏ Kᴇ Sᴀᴜᴅᴀɢᴀʀ",
        "Zᴏᴍᴇᴛᴏ Bᴏʏ ᴄʜᴜᴘ",
        "Kɪɴɴᴀʀᴏ Kᴀ Bᴇᴛᴀ",
        "Kᴀᴄʜʀᴀ Uᴛʜᴀɴᴇ ᴡᴀʟᴇ",
        "Mᴜʟʟᴀ Bᴀᴜɴᴀ",
        "Cʜᴜᴛɪʏᴀ Bᴇᴛᴀ",
        "Nɪᴄʜɪ Jᴀᴀᴛ",
        "Kᴀʟʟᴜ Aғʀɪᴄᴀɴ",
        "Nᴀᴊᴀʏᴇsʜ Lᴀᴅᴋᴀ",
        "Tᴀɴᴅᴜʀɪ Wᴀʟᴀ",
        "Rᴀɴᴅᴡᴀ  Bᴇᴛᴇ",
        "Cʜɪ KAᴍᴢᴏʀ",
        "Mᴏᴄʜɪ Wᴀʟᴀ",
        "Gʜɪɴᴏɴɪ Rɴᴅ",
        "Cʜᴜᴅᴅᴋʀ E ɢᴏᴅ",
        "Uɴᴡᴀɴᴛᴇᴅ Cʜɪʟᴅ",
    ],

    "rox": ["{target} ˏˋ°•*⁀➷ 𝑳𝑼𝑵𝑫 𝑪𝑯𝑶𝑶𝑺 कुतिया के 🥂🌙"],
}

LOOP_REPEAT = {
    "rox": 30,
}

MAX_MSG_CHARS = 3800

def loop_messages(loop_name: str) -> List[str]:
    """Return the send list for a loop."""
    msgs = list(TEXT_LOOPS.get(loop_name, []))
    reps = LOOP_REPEAT.get(loop_name)

    if not reps or len(msgs) != 1:
        return msgs

    line = msgs[0]
    block = "\n".join([line] * reps)
    if len(block) <= MAX_MSG_CHARS:
        return [block]

    per_msg = max(1, MAX_MSG_CHARS // (len(line) + 1))
    chunks = []
    for i in range(0, reps, per_msg):
        chunks.append("\n".join([line] * min(per_msg, reps - i)))
    return chunks

# ============ DATA CLASSES ============
@dataclass
class AccountState:
    """Per-account state management"""
    session_name: str
    client: Optional[TelegramClient] = None
    call_app: Optional[object] = None
    local_owner_id: Optional[int] = None
    owners: Set[int] = field(default_factory=set)
    sudo_users: Set[int] = field(default_factory=set)
    original_profile: Dict = field(default_factory=dict)
    
    # Active operations
    active_loops: Dict[str, Dict[int, bool]] = field(default_factory=lambda: defaultdict(dict))
    active_spam: Dict[int, bool] = field(default_factory=dict)
    active_raid: Dict[int, bool] = field(default_factory=dict)
    active_copycat: Dict[int, int] = field(default_factory=dict)
    active_typing: Dict[int, bool] = field(default_factory=dict)
    active_tag: Dict[int, bool] = field(default_factory=dict)
    
    # Reply-keyword (ping-pong) loop state
    loop_wait: Dict[int, Dict] = field(default_factory=dict)
    
    # Chat management
    muted_chats: Dict[int, Set[int]] = field(default_factory=dict)
    safe_users: Dict[int, Set[int]] = field(default_factory=dict)
    live_forwards: Dict[int, List[int]] = field(default_factory=dict)
    recent_chats: Dict[int, float] = field(default_factory=dict)
    
    # Voice
    in_call: Set[int] = field(default_factory=set)
    active_play: Dict[int, bool] = field(default_factory=dict)
    play_tasks: Dict[int, asyncio.Task] = field(default_factory=dict)
    play_slot: Dict[int, int] = field(default_factory=dict)
    call_volume: Dict[int, int] = field(default_factory=dict)
    
    # Settings
    auto_react: Optional[str] = None
    haunt_mode: bool = False
    afk_mode: bool = False
    afk_message: str = "I'm AFK right now 🌙"
    afk_replied: Set[int] = field(default_factory=set)

# ============ GLOBAL STATE ============
accounts: Dict[str, AccountState] = {}

# ============ CONFIG MANAGEMENT ============
def load_config() -> Dict:
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {"sessions": [], "sudo_global": [], "owner_id": None, "owner_ids": []}

def save_config(config: Dict):
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

def ensure_dirs():
    if not os.path.exists(SESSIONS_DIR):
        os.makedirs(SESSIONS_DIR)
    if not os.path.exists(CALL_AUDIO_DIR):
        os.makedirs(CALL_AUDIO_DIR)

def get_session_path(name: str) -> str:
    return os.path.join(SESSIONS_DIR, name)

# ============ OWNER MANAGEMENT ============
def is_global_owner(user_id: int) -> bool:
    if GLOBAL_OWNER_ID is not None and user_id == GLOBAL_OWNER_ID:
        return True
    return user_id in GLOBAL_OWNER_IDS

def add_global_owner(user_id: int):
    global GLOBAL_OWNER_ID
    if GLOBAL_OWNER_ID is None:
        GLOBAL_OWNER_ID = user_id
    GLOBAL_OWNER_IDS.add(user_id)
    config = load_config()
    ids = set(config.get("owner_ids") or [])
    ids.add(user_id)
    config["owner_ids"] = sorted(ids)
    if not config.get("owner_id"):
        config["owner_id"] = GLOBAL_OWNER_ID
    save_config(config)

def remove_global_owner(user_id: int):
    GLOBAL_OWNER_IDS.discard(user_id)
    config = load_config()
    ids = set(config.get("owner_ids") or [])
    ids.discard(user_id)
    config["owner_ids"] = sorted(ids)
    save_config(config)

def is_channel_ctx(event) -> bool:
    if event.is_channel and not event.is_group:
        return True
    if event.is_group and event.sender_id == event.chat_id:
        return True
    return False

def setup_global_owner() -> int:
    global GLOBAL_OWNER_ID
    
    config = load_config()
    
    stored = set(config.get("owner_ids") or [])
    if config.get("owner_id"):
        stored.add(config["owner_id"])
    
    if stored:
        GLOBAL_OWNER_IDS.update(stored)
        GLOBAL_OWNER_ID = config.get("owner_id") or sorted(stored)[0]
        print(f"\n👑 Global Owners ({len(GLOBAL_OWNER_IDS)}): {sorted(GLOBAL_OWNER_IDS)}")
        return GLOBAL_OWNER_ID
    
    print("\n" + "="*50)
    print("  GLOBAL OWNER SETUP")
    print("="*50)
    print("\nThis UID will have FULL CONTROL over ALL userbots")
    print("(add more later with `-gaddowner` while replying to them)")
    
    while True:
        try:
            owner_input = input("\n👑 Enter Global Owner UID: ").strip()
            if not owner_input:
                print("❌ Owner ID is required!")
                continue
            
            owner_id = int(owner_input)
            add_global_owner(owner_id)
            GLOBAL_OWNER_ID = owner_id
            
            print(f"\n✅ Global Owner set: {GLOBAL_OWNER_ID}")
            print("This user can control ALL accounts with single commands!\n")
            return GLOBAL_OWNER_ID
            
        except ValueError:
            print("❌ Please enter a valid numeric UID")

# ============ FLOOD CONTROL ============
class FloodController:
    def __init__(self):
        self.message_times: List[float] = []
        self.window = 5
        self.max_messages = 25
        self.base_delay = 0.1
    
    async def wait(self):
        now = time.time()
        self.message_times = [t for t in self.message_times if now - t < self.window]
        
        if len(self.message_times) >= self.max_messages:
            delay = self.base_delay * (1 + (len(self.message_times) - self.max_messages) * 0.5)
            await asyncio.sleep(min(delay, 10))
        
        self.message_times.append(now)
    
    async def send_message(self, client, chat_id, text, **kwargs):
        await self.wait()
        try:
            return await client.send_message(chat_id, text, **kwargs)
        except errors.FloodWaitError as e:
            print(f"⏳ Flood wait: {e.seconds}s")
            await asyncio.sleep(e.seconds + 1)
            return await client.send_message(chat_id, text, **kwargs)

flood_controller = FloodController()

# ============ VOICE / CALL HELPERS ============
_handled_call_msgs: Set[tuple] = set()

def first_seen(event) -> bool:
    key = (event.chat_id, event.id)
    if key in _handled_call_msgs:
        return False
    _handled_call_msgs.add(key)
    if len(_handled_call_msgs) > 800:
        _handled_call_msgs.clear()
    return True

def slot_path(slot: int) -> str:
    return os.path.join(CALL_AUDIO_DIR, f"{slot}.mp3")

def chat_volume(st: AccountState, chat_id: int) -> int:
    return max(1, min(MAX_VOLUME, st.call_volume.get(chat_id, MAX_VOLUME)))

def audio_duration(path: str) -> float:
    if not shutil.which("ffprobe"):
        return 0.0
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", path],
            capture_output=True, text=True,
        )
        return float((r.stdout or "").strip())
    except Exception:
        return 0.0

def ensure_silence() -> str:
    path = os.path.join(CALL_AUDIO_DIR, "_silence.mp3")
    if os.path.exists(path):
        return path
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg not installed")
    r = subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-t", "3600", "-q:a", "9", path],
        capture_output=True,
    )
    if r.returncode != 0 or not os.path.exists(path):
        raise RuntimeError("could not build silence track")
    return path

def to_mp3(src: str, slot: int) -> str:
    dst = slot_path(slot)
    if src.lower().endswith(".mp3"):
        if os.path.abspath(src) != os.path.abspath(dst):
            shutil.move(src, dst)
        return dst
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg not installed (needed for conversion)")
    r = subprocess.run(
        ["ffmpeg", "-y", "-i", src, "-vn", "-ar", "48000", "-ac", "2",
         "-b:a", "192k", dst],
        capture_output=True,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode(errors="ignore")[-250:])
    try:
        os.remove(src)
    except OSError:
        pass
    return dst

async def _join_one(st: AccountState, chat_id: int):
    await st.call_app.play(chat_id, ensure_silence())
    await asyncio.sleep(0.6)
    try:
        await st.call_app.change_volume_call(chat_id, chat_volume(st, chat_id))
    except Exception:
        pass
    st.in_call.add(chat_id)

async def join_all(chat_id: int):
    joined, failed = [], []
    for name, st in list(accounts.items()):
        if not st.client or not st.call_app:
            failed.append(f"{name}: engine off")
            continue
        try:
            await _join_one(st, chat_id)
            joined.append(name)
        except Exception as e:
            failed.append(f"{name}: {e}")
    return joined, failed

async def _play_forever(st: AccountState, chat_id: int, path: str, duration: float):
    while st.active_play.get(chat_id):
        try:
            await st.call_app.play(chat_id, path)
            st.in_call.add(chat_id)
            await asyncio.sleep(0.6)
            try:
                await st.call_app.change_volume_call(chat_id, chat_volume(st, chat_id))
            except Exception:
                pass
        except asyncio.CancelledError:
            raise
        except Exception as e:
            print(f"⚠️ [{st.session_name}] play error: {e}")
            await asyncio.sleep(3)
            continue
        
        wait_for = duration - 0.25 if duration > 1.5 else 30.0
        slept = 0.0
        while slept < wait_for and st.active_play.get(chat_id):
            await asyncio.sleep(0.25)
            slept += 0.25

async def start_play_loop(st: AccountState, chat_id: int, path: str, slot: int):
    await stop_play_loop(st, chat_id)
    st.active_play[chat_id] = True
    st.play_slot[chat_id] = slot
    st.play_tasks[chat_id] = asyncio.create_task(
        _play_forever(st, chat_id, path, audio_duration(path))
    )

async def stop_play_loop(st: AccountState, chat_id: int):
    st.active_play[chat_id] = False
    st.play_slot.pop(chat_id, None)
    task = st.play_tasks.pop(chat_id, None)
    if task:
        task.cancel()
        try:
            await task
        except (asyncio.CancelledError, Exception):
            pass

async def play_all(chat_id: int, slot: int):
    path = slot_path(slot)
    if not os.path.exists(path):
        return [], [f"slot {slot} is empty"]
    started, failed = [], []
    for name, st in list(accounts.items()):
        if not st.client or not st.call_app:
            failed.append(f"{name}: engine off")
            continue
        try:
            await start_play_loop(st, chat_id, path, slot)
            started.append(name)
        except Exception as e:
            failed.append(f"{name}: {e}")
    return started, failed

async def remove_slot_all(chat_id: int, slot: int) -> bool:
    path = slot_path(slot)
    existed = os.path.exists(path)
    if existed:
        try:
            os.remove(path)
        except OSError as e:
            print(f"⚠️ remove slot {slot}: {e}")
    
    for st in list(accounts.values()):
        if st.play_slot.get(chat_id) == slot:
            await stop_play_loop(st, chat_id)
    return existed

async def leave_all(chat_id: int):
    left, failed = [], []
    for name, st in list(accounts.items()):
        if st.call_app:
            try:
                await stop_play_loop(st, chat_id)
                await st.call_app.leave_call(chat_id)
                st.in_call.discard(chat_id)
                left.append(name)
            except Exception as e:
                failed.append(f"{name}: {e}")
        else:
            st.in_call.discard(chat_id)
    return left, failed

async def set_volume_all(chat_id: int, vol: int):
    vol = max(1, min(MAX_VOLUME, vol))
    ok = 0
    for st in list(accounts.values()):
        st.call_volume[chat_id] = vol
        if not st.call_app:
            continue
        try:
            await st.call_app.change_volume_call(chat_id, vol)
            ok += 1
        except Exception:
            pass
    return ok

# ============ COMMAND EXECUTOR ============
class CommandExecutor:
    """Executes commands on a specific account"""
    
    def __init__(self, client: TelegramClient, state: AccountState):
        self.client = client
        self.state = state
    
    async def execute(self, command: str, chat_id: int, reply_to: Optional[int] = None,
                      target_name: Optional[str] = None, target_user_id: Optional[int] = None):
        raw = command.strip()
        cmd = raw.lower()
        parts = raw.split(maxsplit=1)
        head = parts[0].lower().lstrip("-") if parts else ""
        arg = parts[1].strip() if len(parts) > 1 else ""
        
        if parts and parts[0].startswith("-") and head in TEXT_LOOPS:
            loop_arg = arg or (target_name or "")
            wait_mode = False
            low_arg = loop_arg.lower()
            if low_arg == "reply":
                wait_mode = True
                loop_arg = ""
            elif low_arg.startswith("reply "):
                wait_mode = True
                loop_arg = loop_arg[6:].strip()
            await self._spam_loop(
                head, chat_id, reply_to,
                loop_arg or None,
                wait_mode=wait_mode,
                target_user_id=target_user_id,
            )
            return
        
        if cmd.startswith("-spam "):
            text = raw[6:].strip()
            await self._fast_spam(text, chat_id)
            return
        
        if cmd.startswith("-rr "):
            text = raw[4:].strip()
            await self._raid_spam(text, chat_id)
            return
        
        if cmd == "-stop":
            await self._stop_all(chat_id)
            return
        
        if cmd == "-haunt":
            self.state.haunt_mode = not self.state.haunt_mode
            return
        
        if cmd == "-ghost":
            await self._ghost(chat_id)
            return
        
        if cmd == "-muteall":
            self.state.muted_chats[chat_id] = {None}
            return
        
        if cmd == "-unmuteall":
            if chat_id in self.state.muted_chats:
                del self.state.muted_chats[chat_id]
            return
        
        if cmd.startswith("-tag"):
            msg = raw[4:].strip() or "👋"
            await self._tag_all(chat_id, msg)
            return
        
        if cmd == "-typing":
            await self._typing(chat_id)
            return
        
        if cmd.startswith("-afk"):
            msg = raw[4:].strip()
            if self.state.afk_mode and not msg:
                self.state.afk_mode = False
                self.state.afk_replied.clear()
            else:
                self.state.afk_mode = True
                self.state.afk_replied.clear()
                if msg:
                    self.state.afk_message = msg
            return
        
        if cmd.startswith("-react"):
            emoji = raw[6:].strip()
            self.state.auto_react = emoji if emoji else None
            return
        
        if cmd in ("-addowner", "-rmowner"):
            if target_user_id is None:
                return
            if cmd == "-addowner":
                self.add_owner(target_user_id)
            else:
                self.rm_owner(target_user_id)
            return
        
        if cmd == "-remove" or cmd.startswith("-remove "):
            slot = int(arg) if arg.isdigit() else 1
            if 1 <= slot <= MAX_SLOTS:
                await remove_slot_all(chat_id, slot)
            return
        
        if cmd == "-vol" or cmd.startswith("-vol "):
            vol = int(arg) if arg.isdigit() else MAX_VOLUME
            await set_volume_all(chat_id, vol)
            return
    
    def add_owner(self, user_id: int) -> str:
        if is_global_owner(user_id):
            return "⚠️ Already a global owner"
        if user_id == self.state.local_owner_id:
            return "⚠️ Already the local owner"
        if user_id in self.state.owners:
            return "⚠️ Already an owner"
        self.state.owners.add(user_id)
        return f"👑 `{user_id}` is now an owner"
    
    def rm_owner(self, user_id: int) -> str:
        if is_global_owner(user_id):
            return "⚠️ Cannot remove a global owner"
        if user_id == self.state.local_owner_id:
            return "⚠️ Cannot remove the local owner"
        if user_id not in self.state.owners:
            return "⚠️ Not an owner"
        self.state.owners.discard(user_id)
        return f"✅ `{user_id}` removed from owners"
    
    async def _spam_loop(self, loop_name: str, chat_id: int, reply_to: Optional[int] = None,
                         target_name: Optional[str] = None, wait_mode: bool = False,
                         target_user_id: Optional[int] = None):
        messages = loop_messages(loop_name)
        if not messages:
            return
        
        if wait_mode and target_user_id is not None:
            if loop_name in self.state.active_loops:
                self.state.active_loops[loop_name][chat_id] = False
            
            self.state.loop_wait[chat_id] = {
                "loop": loop_name,
                "idx": 0,
                "target": target_user_id,
                "target_name": target_name,
                "reply_to": reply_to,
            }
            print(f"🔁 [{self.state.session_name}] {loop_name} ping-pong armed in {chat_id} -> {target_user_id}")
            await self._send_wait_message(chat_id)
            return
        
        if loop_name not in self.state.active_loops:
            self.state.active_loops[loop_name] = {}
        
        if self.state.active_loops[loop_name].get(chat_id):
            return
        
        self.state.active_loops[loop_name][chat_id] = True
        print(f"🔥 [{self.state.session_name}] {loop_name} started in {chat_id} (reply_to={reply_to})")
        
        msg_count = 0
        while self.state.active_loops[loop_name].get(chat_id):
            for msg_text in messages:
                if not self.state.active_loops[loop_name].get(chat_id):
                    break
                
                text = msg_text.replace("{target}", target_name or "target")
                
                try:
                    await flood_controller.send_message(
                        self.client, chat_id, text,
                        reply_to=reply_to
                    )
                    msg_count += 1
                    await asyncio.sleep(0.15)
                    
                except errors.FloodWaitError as e:
                    await asyncio.sleep(e.seconds + 1)
                except Exception as e:
                    print(f"⚠️ [{self.state.session_name}] {loop_name} error: {e}")
                    await asyncio.sleep(1)
        
        print(f"🏁 [{self.state.session_name}] {loop_name} ended in {chat_id}")
    
    async def _send_wait_message(self, chat_id: int, trigger_msg_id: Optional[int] = None):
        st = self.state.loop_wait.get(chat_id)
        if not st:
            return
        
        messages = loop_messages(st["loop"])
        if not messages:
            self.state.loop_wait.pop(chat_id, None)
            return
        
        idx = st["idx"] % len(messages)
        text = messages[idx].replace("{target}", st.get("target_name") or "target")
        st["idx"] = idx + 1
        
        reply_to = trigger_msg_id or st.get("reply_to")
        
        try:
            await flood_controller.send_message(self.client, chat_id, text, reply_to=reply_to)
        except errors.FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)
        except Exception as e:
            print(f"⚠️ [{self.state.session_name}] ping-pong error: {e}")
    
    async def _fast_spam(self, text: str, chat_id: int):
        if chat_id in self.state.active_spam and self.state.active_spam[chat_id]:
            return
        
        self.state.active_spam[chat_id] = True
        print(f"💬 [{self.state.session_name}] Fast spam started in {chat_id}")
        
        while self.state.active_spam.get(chat_id):
            try:
                await flood_controller.send_message(self.client, chat_id, text)
            except Exception as e:
                print(f"⚠️ [{self.state.session_name}] Spam error: {e}")
                await asyncio.sleep(1)
        
        print(f"🏁 [{self.state.session_name}] Spam stopped in {chat_id}")
    
    async def _raid_spam(self, text: str, chat_id: int):
        if chat_id in self.state.active_raid and self.state.active_raid[chat_id]:
            return
        
        self.state.active_raid[chat_id] = True
        print(f"🔴 [{self.state.session_name}] Raid started in {chat_id}")
        
        batch_size = 7
        while self.state.active_raid.get(chat_id):
            try:
                for _ in range(batch_size):
                    if not self.state.active_raid.get(chat_id):
                        break
                    await self.client.send_message(chat_id, text)
                await asyncio.sleep(0.3)
            except errors.FloodWaitError as e:
                await asyncio.sleep(e.seconds + 1)
            except Exception as e:
                print(f"⚠️ [{self.state.session_name}] Raid error: {e}")
                await asyncio.sleep(1)
        
        print(f"🏁 [{self.state.session_name}] Raid stopped in {chat_id}")
    
    async def _stop_all(self, chat_id: int):
        for loop_name in list(self.state.active_loops.keys()):
            if chat_id in self.state.active_loops[loop_name]:
                self.state.active_loops[loop_name][chat_id] = False
        
        if chat_id in self.state.loop_wait:
            del self.state.loop_wait[chat_id]
        
        if chat_id in self.state.active_spam:
            self.state.active_spam[chat_id] = False
        
        if chat_id in self.state.active_raid:
            self.state.active_raid[chat_id] = False
        
        if chat_id in self.state.active_copycat:
            del self.state.active_copycat[chat_id]
        
        if chat_id in self.state.active_typing:
            self.state.active_typing[chat_id] = False
        
        if chat_id in self.state.active_tag:
            self.state.active_tag[chat_id] = False
        
        if chat_id in self.state.play_tasks:
            await stop_play_loop(self.state, chat_id)
        
        if chat_id in self.state.muted_chats:
            del self.state.muted_chats[chat_id]
        
        print(f"🛑 [{self.state.session_name}] All stopped in {chat_id}")
    
    async def _ghost(self, chat_id: int):
        print(f"👻 [{self.state.session_name}] Ghosting {chat_id}...")
        deleted = 0
        
        try:
            async for msg in self.client.iter_messages(chat_id, from_user='me', limit=None):
                try:
                    await msg.delete()
                    deleted += 1
                    if deleted % 100 == 0:
                        await asyncio.sleep(0.5)
                except:
                    pass
        except Exception as e:
            print(f"⚠️ [{self.state.session_name}] Ghost error: {e}")
        
        print(f"👻 [{self.state.session_name}] Deleted {deleted} messages")
    
    async def _tag_all(self, chat_id: int, msg: str):
        if chat_id in self.state.active_tag and self.state.active_tag[chat_id]:
            return
        
        self.state.active_tag[chat_id] = True
        
        try:
            participants = []
            async for user in self.client.iter_participants(chat_id):
                if not user.bot and not is_global_owner(user.id):
                    participants.append(user)
            
            chunk = []
            for user in participants:
                if not self.state.active_tag.get(chat_id):
                    break
                
                chunk.append(f"[​](tg://user?id={user.id})")
                
                if len(chunk) >= 5:
                    try:
                        await self.client.send_message(chat_id, msg + " " + " ".join(chunk))
                    except errors.FloodWaitError as e:
                        await asyncio.sleep(e.seconds)
                    except Exception as e:
                        print(f"⚠️ Tag error: {e}")
                    
                    chunk = []
                    await asyncio.sleep(1)
            
            if chunk and self.state.active_tag.get(chat_id):
                await self.client.send_message(chat_id, msg + " " + " ".join(chunk))
            
        except Exception as e:
            print(f"⚠️ [{self.state.session_name}] Tag error: {e}")
        
        self.state.active_tag[chat_id] = False
    
    async def _typing(self, chat_id: int):
        if chat_id in self.state.active_typing and self.state.active_typing[chat_id]:
            self.state.active_typing[chat_id] = False
            return
        
        self.state.active_typing[chat_id] = True
        
        async def typing_loop():
            while self.state.active_typing.get(chat_id):
                try:
                    async with self.client.action(chat_id, 'typing'):
                        await asyncio.sleep(4)
                except:
                    await asyncio.sleep(5)
        
        asyncio.create_task(typing_loop())

# ============ SESSION MANAGEMENT ============
async def login_session(session_name: str) -> bool:
    from telethon.errors import SessionPasswordNeededError
    
    session_path = get_session_path(session_name)
    client = TelegramClient(session_path, API_ID, API_HASH)
    
    print(f"\n{'='*50}")
    print(f"  Login: {session_name}")
    print(f"{'='*50}")
    
    await client.connect()
    
    if await client.is_user_authorized():
        me = await client.get_me()
        print(f"✅ Already logged in as {me.first_name} (ID: {me.id})")
        await client.disconnect()
        return True
    
    phone = input("📱 Phone (with +country code): ").strip()
    if not phone:
        print("❌ Phone number required")
        await client.disconnect()
        return False
    
    try:
        await client.send_code_request(phone)
    except Exception as e:
        print(f"❌ Failed to send code: {e}")
        await client.disconnect()
        return False
    
    code = input("🔑 OTP Code: ").strip()
    
    try:
        await client.sign_in(phone, code)
    except SessionPasswordNeededError:
        password = input("🔐 2FA Password: ").strip()
        try:
            await client.sign_in(password=password)
        except Exception as e:
            print(f"❌ Login failed: {e}")
            await client.disconnect()
            return False
    except Exception as e:
        print(f"❌ Login failed: {e}")
        await client.disconnect()
        return False
    
    me = await client.get_me()
    print(f"✅ Logged in as {me.first_name} (ID: {me.id})")
    await client.disconnect()
    return True

async def setup_sessions() -> List[str]:
    ensure_dirs()
    config = load_config()
    sessions = config.get("sessions", [])
    
    print("\n" + "="*50)
    print("  SESSION SETUP")
    print("="*50)
    print(f"\nExisting sessions: {sessions if sessions else 'None'}")
    print("\nEnter session names to add (press Enter to finish):")
    
    while True:
        name = input(f"  Session name [{len(sessions)+1}]: ").strip()
        if not name:
            break
        
        if name in sessions:
            print(f"  ⚠️ Session '{name}' already exists")
            continue
        
        if await login_session(name):
            sessions.append(name)
            config["sessions"] = sessions
            save_config(config)
            print(f"  ✅ Added '{name}'")
        else:
            print(f"  ❌ Failed to add '{name}'")
    
    return sessions

# ============ BOT HANDLERS ============
def create_handlers(client: TelegramClient, state: AccountState, executor: CommandExecutor):
    def is_authorized(event) -> bool:
        if is_channel_ctx(event):
            return True
        user_id = event.sender_id
        if is_global_owner(user_id):
            return True
        if event.out:
            return True
        if user_id == state.local_owner_id or user_id in state.owners:
            return True
        return user_id in state.sudo_users
    
    def is_owner(event) -> bool:
        if is_channel_ctx(event):
            return True
        user_id = event.sender_id
        if is_global_owner(user_id):
            return True
        return event.out or user_id == state.local_owner_id or user_id in state.owners
    
    async def respond(event, text: str):
        if event.out:
            try:
                await event.edit(text)
            except:
                await event.respond(text)
        else:
            try:
                await event.delete()
            except:
                pass
            await client.send_message(event.chat_id, text)
    
    @client.on(events.NewMessage(pattern=r"^-g(.+)"))
    async def global_command(event):
        if not (is_global_owner(event.sender_id) or is_channel_ctx(event)):
            return
        
        raw = event.pattern_match.group(1).strip()
        parts = raw.split(maxsplit=1)
        command = parts[0]
        target_arg = parts[1].strip() if len(parts) > 1 else None
        
        chat_id = event.chat_id
        reply_to = event.reply_to_msg_id if event.is_reply else None
        
        target_name = target_arg
        target_user_id = None
        if event.is_reply:
            try:
                reply = await event.get_reply_message()
                target_user_id = reply.sender_id
                if not target_name:
                    s = reply.sender
                    target_name = (
                        getattr(s, "first_name", None)
                        or (f"@{s.username}" if getattr(s, "username", None) else str(reply.sender_id))
                    )
            except Exception:
                pass
        
        def run_on(acc_state):
            acc_executor = CommandExecutor(acc_state.client, acc_state)
            asyncio.create_task(acc_executor.execute(
                f"-{command}", chat_id, reply_to, target_name, target_user_id
            ))
        
        sender_session = None
        for s_name, s_state in accounts.items():
            if s_state.local_owner_id == event.sender_id:
                sender_session = s_name
                break
        
        if sender_session is None:
            broadcast_count = 0
            for session_name, acc_state in accounts.items():
                if acc_state.client and acc_state.client.is_connected():
                    try:
                        run_on(acc_state)
                        broadcast_count += 1
                    except Exception as e:
                        print(f"⚠️ Broadcast error to {session_name}: {e}")
            await respond(event, f"🌐 Broadcasted `-{command}` to {broadcast_count} accounts")
            return
        
        broadcast_count = 0
        for session_name, acc_state in accounts.items():
            if session_name == sender_session:
                continue
            if acc_state.client and acc_state.client.is_connected():
                try:
                    run_on(acc_state)
                    broadcast_count += 1
                except Exception as e:
                    print(f"⚠️ Broadcast error to {session_name}: {e}")
        
        await executor.execute(f"-{command}", chat_id, reply_to, target_name, target_user_id)
        
        await respond(event, f"🌐 Broadcasted `-{command}` to {broadcast_count + 1} accounts")
    
    @client.on(events.NewMessage())
    async def activity_tracker(event):
        if event.is_group or event.is_channel:
            state.recent_chats[event.chat_id] = time.time()
    
    @client.on(events.NewMessage())
    async def mute_handler(event):
        if event.out:
            return
        chat_id = event.chat_id
        user_id = event.sender_id
        if is_global_owner(user_id):
            return
        if chat_id in state.safe_users and user_id in state.safe_users[chat_id]:
            return
        is_muted = False
        if chat_id in state.muted_chats:
            if user_id in state.muted_chats[chat_id] or None in state.muted_chats[chat_id]:
                is_muted = True
        if is_muted:
            try:
                await event.delete()
            except Exception as e:
                print(f"⚠️ Mute delete error: {e}")
    
    @client.on(events.NewMessage())
    async def live_forward(event):
        if event.chat_id in state.live_forwards and not event.out:
            for target_id in state.live_forwards[event.chat_id]:
                try:
                    await client.forward_messages(target_id, event.message)
                except Exception as e:
                    print(f"⚠️ Forward error: {e}")
    
    @client.on(events.NewMessage())
    async def auto_react(event):
        if state.auto_react and event.out:
            try:
                await client(
                    functions.messages.SendReactionRequest(
                        peer=event.input_chat,
                        msg_id=event.id,
                        reaction=[ReactionEmoji(emoticon=state.auto_react)]
                    )
                )
            except errors.FloodWaitError as e:
                await asyncio.sleep(e.seconds)
            except Exception as e:
                print(f"⚠️ React error: {e}")
    
    @client.on(events.NewMessage(incoming=True))
    async def loop_wait_trigger(event):
        st = state.loop_wait.get(event.chat_id)
        if not st:
            return
        if event.sender_id != st.get("target"):
            return
        await executor._send_wait_message(event.chat_id, event.id)
    
    @client.on(events.NewMessage())
    async def copycat_mirror(event):
        if event.out:
            return
        chat_id = event.chat_id
        if chat_id not in state.active_copycat:
            return
        if event.sender_id != state.active_copycat[chat_id]:
            return
        try:
            if event.media:
                await client.send_file(chat_id, event.media, caption=event.raw_text or "")
            else:
                await client.send_message(chat_id, event.raw_text)
        except Exception as e:
            print(f"⚠️ Copycat error: {e}")
    
    @client.on(events.NewMessage(incoming=True))
    async def afk_reply(event):
        if not state.afk_mode or event.out:
            return
        if not event.is_private and not event.mentioned:
            return
        if event.sender_id in state.sudo_users:
            return
        if event.sender_id in state.owners:
            return
        if event.sender_id in state.afk_replied:
            return
        if is_global_owner(event.sender_id):
            return
        state.afk_replied.add(event.sender_id)
        try:
            await client.send_message(event.chat_id, state.afk_message, reply_to=event.id)
        except Exception as e:
            print(f"⚠️ AFK error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-menu$"))
    async def menu_cmd(event):
        if not is_authorized(event):
            return
        menu = f"""
🤖 **Userbot Commands** ({state.session_name})

📢 **Spam Loops**
  `-null` 
  `-rebel` 
  `-akshu` 
  `-dipesh` 
  `-marco`
  `-sid`
  `-arcons`
  `-rox` / `-rox <name>`

⚡ **Fast Spam**
  `-spam <text>` - Fast spam
  `-rr <text>` - Ultra-fast raid spam
  `-stop` - Stop all spam, ping-pong and music

👻 **Ghost Features**
  `-haunt` - Toggle haunt mode
  `-copycat` - Mirror a user
  `-ghost` - Delete all your messages

🔇 **Chat Control**
  `-mute` - Mute user
  `-unmute` - Unmute user
  `-muteall` - Mute everyone
  `-unmuteall` - Unmute everyone
  `-sp` - Delete all incoming
  `-safe` - Protect user
  `-unsafe` - Remove protection

👥 **Admin Tools**
  `-admin` - Promote to admin
  `-take` - Remove admin
  `-kick` - Kick user
  `-ban` - Ban user
  `-unban` - Unban user
  `-pin` - Pin message
  `-unpin` - Unpin message

⚙️ **Settings**
  `-react <emoji>` - Auto-react
  `-typing` - Fake typing
  `-afk <msg>` - AFK mode
  `-tag <msg>` - Tag everyone

📞 **Voice Calls**
  `-save <1-5>` - Reply to audio to store in a slot
  `-slots` - Show saved slots
  `-remove <1-5>` - Delete a saved slot
  `-join` - All accounts join the voice chat
  `-play <1-5>` - Loop slot on all accounts at max output
  `-vol <1-200>` - Output volume (200 = max, default)
  `-leave` - All accounts leave the call

🔐 **Access Control**
  `-addowner` - Add an owner
  `-rmowner` - Remove an owner
  `-sudo` - Add sudo user
  `-unsudo` - Remove sudo user
  `-id` - Get user/chat ID
  `-info` - Get user info
  `-owner` - Show owner info

💾 **Profile**
  `-clone` - Clone user profile
  `-back` - Restore profile
        """
        await respond(event, menu)
    
    @client.on(events.NewMessage(pattern=r"^-stop$"))
    async def stop_cmd(event):
        if not is_authorized(event):
            return
        chat_id = event.chat_id
        await executor._stop_all(chat_id)
        await respond(event, "🛑 Stopped all operations")
    
    async def resolve_target(event) -> Optional[int]:
        if event.is_reply:
            reply = await event.get_reply_message()
            return reply.sender_id
        args = event.text.split()
        if len(args) > 1:
            arg = args[1].replace("@", "").strip()
            if arg.lstrip("-").isdigit():
                return int(arg)
            try:
                user = await client.get_entity(arg)
                return user.id
            except Exception:
                return None
        return None
    
    @client.on(events.NewMessage(pattern=r"^-addowner$"))
    async def addowner_cmd(event):
        if not is_owner(event):
            return
        target_id = await resolve_target(event)
        if target_id is None:
            await respond(event, "❌ Reply to a message or use `-addowner @username` / `-addowner <uid>`")
            return
        await respond(event, executor.add_owner(target_id))
    
    @client.on(events.NewMessage(pattern=r"^-rmowner$"))
    async def rmowner_cmd(event):
        if not is_owner(event):
            return
        target_id = await resolve_target(event)
        if target_id is None:
            await respond(event, "❌ Reply to a message or use `-rmowner @username` / `-rmowner <uid>`")
            return
        await respond(event, executor.rm_owner(target_id))
    
    @client.on(events.NewMessage(pattern=r"^-sudo$"))
    async def sudo_cmd(event):
        if not is_owner(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to a message to add sudo user")
            return
        reply = await event.get_reply_message()
        if is_global_owner(reply.sender_id):
            await respond(event, "⚠️ Global owner is already owner")
            return
        if reply.sender_id in state.owners or reply.sender_id == state.local_owner_id:
            await respond(event, "⚠️ That user is already an owner")
            return
        state.sudo_users.add(reply.sender_id)
        name = getattr(reply.sender, 'first_name', str(reply.sender_id))
        await respond(event, f"✅ {name} added as sudo user")
    
    @client.on(events.NewMessage(pattern=r"^-unsudo$"))
    async def unsudo_cmd(event):
        if not is_owner(event):
            return
        target_id = await resolve_target(event)
        if target_id is None:
            await respond(event, "❌ Reply to message or use `-unsudo @username`")
            return
        if target_id in state.sudo_users:
            state.sudo_users.discard(target_id)
            await respond(event, "✅ Removed from sudo users")
        else:
            await respond(event, "⚠️ Not a sudo user")
    
    loop_pattern = r"^-(" + "|".join(TEXT_LOOPS.keys()) + r")(?:\s+(.+))?$"
    @client.on(events.NewMessage(pattern=loop_pattern))
    async def spam_loop_handler(event):
        if not is_authorized(event):
            return
        loop_name = event.pattern_match.group(1).lower()
        args = (event.pattern_match.group(2) or "").strip()
        wait_mode = False
        low_args = args.lower()
        if low_args == "reply":
            wait_mode = True
            args = ""
        elif low_args.startswith("reply "):
            wait_mode = True
            args = args[6:].strip()
        
        target_name = args or None
        needs_target = any("{target}" in m for m in TEXT_LOOPS.get(loop_name, []))
        
        target_user_id = None
        if event.is_reply:
            try:
                reply = await event.get_reply_message()
                target_user_id = reply.sender_id
                if not target_name:
                    s = reply.sender
                    target_name = (
                        getattr(s, "first_name", None)
                        or (f"@{s.username}" if getattr(s, "username", None) else str(reply.sender_id))
                    )
            except Exception:
                pass
        
        if wait_mode and target_user_id is None:
            await respond(event, "❌ Reply to the target's message to use `reply` mode")
            return
        
        if needs_target and not target_name:
            target_name = "target"
        
        reply_to = event.reply_to_msg_id
        chat_id = event.chat_id
        
        try:
            await event.delete()
        except:
            pass
        
        await executor._spam_loop(loop_name, chat_id, reply_to, target_name, wait_mode, target_user_id)
    
    @client.on(events.NewMessage(pattern=r"^-spam (.+)"))
    async def spam_cmd(event):
        if not is_authorized(event):
            return
        text = event.pattern_match.group(1).strip()
        chat_id = event.chat_id
        try:
            await event.delete()
        except:
            pass
        await executor._fast_spam(text, chat_id)
    
    @client.on(events.NewMessage(pattern=r"^-rr (.+)"))
    async def raid_cmd(event):
        if not is_authorized(event):
            return
        text = event.pattern_match.group(1).strip()
        chat_id = event.chat_id
        try:
            await event.delete()
        except:
            pass
        await executor._raid_spam(text, chat_id)
    
    @client.on(events.NewMessage(pattern=r"^-haunt$"))
    async def haunt_cmd(event):
        if not is_authorized(event):
            return
        state.haunt_mode = not state.haunt_mode
        await respond(event, "👻 Haunt mode ON" if state.haunt_mode else "👻 Haunt mode OFF")
    
    @client.on(events.NewMessage(pattern=r"^-mute$"))
    async def mute_cmd(event):
        if not is_authorized(event):
            return
        chat_id = event.chat_id
        if event.is_reply:
            reply = await event.get_reply_message()
            user_id = reply.sender_id
            if is_global_owner(user_id):
                await respond(event, "⚠️ Cannot mute global owner")
                return
        elif event.is_private:
            user_id = (await event.get_input_chat()).user_id
        else:
            await respond(event, "❌ Reply to a message or use in private chat")
            return
        if chat_id not in state.muted_chats:
            state.muted_chats[chat_id] = set()
        state.muted_chats[chat_id].add(user_id)
        await respond(event, "🔇 User muted")
    
    @client.on(events.NewMessage(pattern=r"^-muteall$"))
    async def muteall_cmd(event):
        if not is_authorized(event):
            return
        state.muted_chats[event.chat_id] = {None}
        await respond(event, "🔇 Everyone muted")
    
    @client.on(events.NewMessage(pattern=r"^-unmute$"))
    async def unmute_cmd(event):
        if not is_authorized(event):
            return
        chat_id = event.chat_id
        if event.is_reply:
            reply = await event.get_reply_message()
            user_id = reply.sender_id
            if chat_id in state.muted_chats and user_id in state.muted_chats[chat_id]:
                state.muted_chats[chat_id].discard(user_id)
                await respond(event, "🔊 User unmuted")
            else:
                await respond(event, "⚠️ User not muted")
        else:
            if chat_id in state.muted_chats:
                del state.muted_chats[chat_id]
                await respond(event, "🔊 All unmuted")
    
    @client.on(events.NewMessage(pattern=r"^-unmuteall$"))
    async def unmuteall_cmd(event):
        if not is_authorized(event):
            return
        if event.chat_id in state.muted_chats:
            del state.muted_chats[event.chat_id]
        await respond(event, "🔊 Everyone unmuted")
    
    @client.on(events.NewMessage(pattern=r"^-sp$"))
    async def sp_cmd(event):
        if not is_authorized(event):
            return
        if "sp" not in state.active_loops:
            state.active_loops["sp"] = {}
        state.active_loops["sp"][event.chat_id] = True
        await respond(event, "🗑️ SP mode ON")
    
    @client.on(events.NewMessage(pattern=r"^-safe$"))
    async def safe_cmd(event):
        if not is_authorized(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to a message to protect user")
            return
        chat_id = event.chat_id
        reply = await event.get_reply_message()
        if chat_id not in state.safe_users:
            state.safe_users[chat_id] = set()
        state.safe_users[chat_id].add(reply.sender_id)
        name = getattr(reply.sender, 'first_name', str(reply.sender_id))
        await respond(event, f"🛡️ {name} is now safe")
    
    @client.on(events.NewMessage(pattern=r"^-unsafe$"))
    async def unsafe_cmd(event):
        if not is_authorized(event):
            return
        chat_id = event.chat_id
        if event.is_reply:
            reply = await event.get_reply_message()
            user_id = reply.sender_id
            if chat_id in state.safe_users and user_id in state.safe_users[chat_id]:
                state.safe_users[chat_id].discard(user_id)
                await respond(event, "⚠️ User removed from safe list")
            else:
                await respond(event, "⚠️ User not in safe list")
        else:
            if chat_id in state.safe_users:
                del state.safe_users[chat_id]
                await respond(event, "⚠️ Safe list cleared")
    
    @client.on(events.NewMessage(pattern=r"^-copycat$"))
    async def copycat_cmd(event):
        if not is_authorized(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to a message to mirror that user")
            return
        chat_id = event.chat_id
        reply = await event.get_reply_message()
        user_id = reply.sender_id
        if chat_id in state.active_copycat and state.active_copycat[chat_id] == user_id:
            del state.active_copycat[chat_id]
            await respond(event, "🪞 Copycat OFF")
        else:
            state.active_copycat[chat_id] = user_id
            name = getattr(reply.sender, 'first_name', str(user_id))
            await respond(event, f"🪞 Copycat ON - mirroring {name}")
    
    @client.on(events.NewMessage(pattern=r"^-id$"))
    async def id_cmd(event):
        if not is_authorized(event):
            return
        if event.is_reply:
            reply = await event.get_reply_message()
            user = await client.get_entity(reply.sender_id)
            name = getattr(user, 'first_name', 'Unknown')
            uname = f"@{user.username}" if user.username else "no username"
            owner_tag = " 👑 GLOBAL OWNER" if is_global_owner(reply.sender_id) else ""
            await respond(event, f"👤 {name}{owner_tag}\n🆔 `{reply.sender_id}`\n🔗 {uname}")
        else:
            chat = await event.get_chat()
            name = getattr(chat, 'title', getattr(chat, 'first_name', 'Unknown'))
            await respond(event, f"💬 {name}\n🆔 `{event.chat_id}`")
    
    @client.on(events.NewMessage(pattern=r"^-info$"))
    async def info_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-info @username`")
                return
        try:
            full = await client(functions.users.GetFullUserRequest(target))
            photos = await client.get_profile_photos(target)
            owner_status = "\n👑 **GLOBAL OWNER**" if is_global_owner(target.id) else ""
            text = (
                f"👤 **{target.first_name or ''} {target.last_name or ''}**{owner_status}\n"
                f"🆔 `{target.id}`\n"
                f"🔗 @{target.username or 'none'}\n"
                f"📝 {full.full_user.about or 'No bio'}\n"
                f"🖼 {len(photos)} photos\n"
                f"⭐ Premium: {'✅' if target.premium else '❌'}\n"
                f"🤖 Bot: {'✅' if target.bot else '❌'}"
            )
            await respond(event, text)
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-admin$"))
    async def admin_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-admin @username`")
                return
        if is_global_owner(target.id):
            await respond(event, "⚠️ Cannot modify global owner")
            return
        try:
            chat = await event.get_chat()
            is_super = getattr(chat, 'megagroup', False) or getattr(chat, 'broadcast', False)
            rights = ChatAdminRights(
                change_info=True, post_messages=True,
                edit_messages=True, delete_messages=True,
                ban_users=True, invite_users=True,
                pin_messages=True, add_admins=True,
                anonymous=False, manage_call=True, other=True
            )
            if is_super:
                await client(EditAdminRequest(channel=event.chat_id, user_id=target, admin_rights=rights, rank="Admin"))
            else:
                await client(EditChatAdminRequest(chat_id=event.chat_id, user_id=target, is_admin=True))
            await respond(event, f"✅ {target.first_name or target.username} is now admin")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-take$"))
    async def take_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-take @username`")
                return
        try:
            chat = await event.get_chat()
            is_super = getattr(chat, 'megagroup', False) or getattr(chat, 'broadcast', False)
            if is_super:
                await client(EditAdminRequest(channel=event.chat_id, user_id=target, admin_rights=ChatAdminRights(), rank=""))
            else:
                await client(EditChatAdminRequest(chat_id=event.chat_id, user_id=target, is_admin=False))
            await respond(event, f"✅ Removed admin from {target.first_name or target.username}")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-kick$"))
    async def kick_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-kick @username`")
                return
        if is_global_owner(target.id):
            await respond(event, "⚠️ Cannot kick global owner")
            return
        try:
            await client.kick_participant(event.chat_id, target)
            await respond(event, f"👢 Kicked {target.first_name or target.username}")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-ban$"))
    async def ban_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-ban @username`")
                return
        if is_global_owner(target.id):
            await respond(event, "⚠️ Cannot ban global owner")
            return
        try:
            await client.edit_permissions(event.chat_id, target, view_messages=False)
            await respond(event, f"🔨 Banned {target.first_name or target.username}")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-unban$"))
    async def unban_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-unban @username`")
                return
        try:
            await client.edit_permissions(event.chat_id, target, view_messages=True)
            await respond(event, f"✅ Unbanned {target.first_name or target.username}")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-pin$"))
    async def pin_cmd(event):
        if not is_authorized(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to message to pin")
            return
        reply = await event.get_reply_message()
        try:
            await client.pin_message(event.chat_id, reply.id, notify=False)
            await respond(event, "📌 Pinned")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-unpin$"))
    async def unpin_cmd(event):
        if not is_authorized(event):
            return
        try:
            if event.is_reply:
                reply = await event.get_reply_message()
                await client.unpin_message(event.chat_id, reply.id)
            else:
                await client.unpin_message(event.chat_id)
            await respond(event, "📌 Unpinned")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-ghost$"))
    async def ghost_cmd(event):
        if not is_authorized(event):
            return
        await respond(event, "👻 Deleting messages...")
        await executor._ghost(event.chat_id)
    
    @client.on(events.NewMessage(pattern=r"^-purge$"))
    async def purge_cmd(event):
        if not is_authorized(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to starting message")
            return
        reply = await event.get_reply_message()
        chat_id = event.chat_id
        from_id = reply.id
        to_id = event.id
        try:
            await client.delete_messages(chat_id, list(range(from_id, to_id + 1)))
            msg = await client.send_message(chat_id, f"🗑 Purged {to_id - from_id + 1} messages")
            await asyncio.sleep(3)
            await msg.delete()
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-typing$"))
    async def typing_cmd(event):
        if not is_authorized(event):
            return
        chat_id = event.chat_id
        if chat_id in state.active_typing and state.active_typing[chat_id]:
            state.active_typing[chat_id] = False
            await respond(event, "⌨️ Typing stopped")
            return
        await executor._typing(chat_id)
        await respond(event, "⌨️ Typing started")
    
    @client.on(events.NewMessage(pattern=r"^-afk(.*)"))
    async def afk_cmd(event):
        if not is_authorized(event):
            return
        msg = event.pattern_match.group(1).strip()
        if state.afk_mode and not msg:
            state.afk_mode = False
            state.afk_replied.clear()
            await respond(event, "✅ AFK mode OFF")
        else:
            state.afk_mode = True
            state.afk_replied.clear()
            if msg:
                state.afk_message = msg
            await respond(event, f"💤 AFK ON: {state.afk_message}")
    
    @client.on(events.NewMessage(pattern=r"^-react(.*)"))
    async def react_cmd(event):
        if not is_authorized(event):
            return
        emoji = event.pattern_match.group(1).strip()
        if emoji:
            state.auto_react = emoji
            await respond(event, f"✅ Auto-react: {emoji}")
        else:
            state.auto_react = None
            await respond(event, "🛑 Auto-react OFF")
    
    @client.on(events.NewMessage(pattern=r"^-forward (.+)"))
    async def forward_cmd(event):
        if not is_authorized(event):
            return
        link = event.pattern_match.group(1).strip()
        target_chat = event.chat_id
        try:
            source = await client.get_entity(link)
            source_id = source.id
            if source_id not in state.live_forwards:
                state.live_forwards[source_id] = []
            if target_chat not in state.live_forwards[source_id]:
                state.live_forwards[source_id].append(target_chat)
                await respond(event, f"✅ Live forward from {link}")
            else:
                await respond(event, "⚠️ Already forwarding from there")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-clone$"))
    async def clone_cmd(event):
        if not is_authorized(event):
            return
        target = None
        if event.is_reply:
            reply = await event.get_reply_message()
            target = await client.get_entity(reply.sender_id)
        else:
            args = event.text.split()
            if len(args) > 1:
                try:
                    target = await client.get_entity(args[1].replace("@", ""))
                except:
                    await respond(event, "❌ Could not find user")
                    return
            else:
                await respond(event, "❌ Reply to message or use `-clone @username`")
                return
        try:
            me = await client.get_me()
            full_me = await client(functions.users.GetFullUserRequest(me))
            photos = await client.get_profile_photos('me')
            if not state.original_profile:
                state.original_profile = {
                    'first_name': me.first_name or '',
                    'last_name': me.last_name or '',
                    'about': full_me.full_user.about or '',
                    'photo': await client.download_media(photos[0]) if photos else None
                }
            full_target = await client(functions.users.GetFullUserRequest(target))
            await client(UpdateProfileRequest(
                first_name=target.first_name or '',
                last_name=target.last_name or '',
                about=full_target.full_user.about or ''
            ))
            target_photos = await client.get_profile_photos(target)
            if target_photos:
                if photos:
                    await client(DeletePhotosRequest(id=photos))
                path = await client.download_media(target_photos[0])
                await client(UploadProfilePhotoRequest(file=await client.upload_file(path)))
                if os.path.exists(path):
                    os.remove(path)
            await respond(event, f"✅ Cloned {target.first_name or target.username}")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-back$"))
    async def back_cmd(event):
        if not is_authorized(event):
            return
        if not state.original_profile:
            await respond(event, "❌ No backup found")
            return
        try:
            await client(UpdateProfileRequest(
                first_name=state.original_profile.get('first_name', ''),
                last_name=state.original_profile.get('last_name', ''),
                about=state.original_profile.get('about', '')
            ))
            if state.original_profile.get('photo'):
                photos = await client.get_profile_photos('me')
                if photos:
                    await client(DeletePhotosRequest(id=photos))
                await client(UploadProfilePhotoRequest(
                    file=await client.upload_file(state.original_profile['photo'])
                ))
            await respond(event, "✅ Profile restored")
        except Exception as e:
            await respond(event, f"❌ Error: {e}")
    
    @client.on(events.NewMessage(pattern=r"^-tag(.*)"))
    async def tag_cmd(event):
        if not is_authorized(event):
            return
        msg = event.pattern_match.group(1).strip() or "👋"
        await executor._tag_all(event.chat_id, msg)
    
    # ============ VOICE CALLS ============
    @client.on(events.NewMessage(pattern=r"^-save(?: (\d+))?$"))
    async def save_cmd(event):
        if not is_authorized(event) or not first_seen(event):
            return
        if not event.is_reply:
            await respond(event, "❌ Reply to an audio file / voice note to save it")
            return
        slot = int(event.pattern_match.group(1) or 1)
        if not 1 <= slot <= MAX_SLOTS:
            await respond(event, f"❌ Slot must be 1-{MAX_SLOTS}")
            return
        msg = await event.get_reply_message()
        if not msg.media:
            await respond(event, "❌ That message has no media")
            return
        tmp = None
        try:
            tmp = await client.download_media(msg, file=os.path.join(CALL_AUDIO_DIR, f"_tmp_{slot}"))
            if not tmp:
                await respond(event, "❌ Download failed")
                return
            to_mp3(tmp, slot)
            size = os.path.getsize(slot_path(slot)) / 1024
            await respond(event, f"💾 Saved to slot {slot} ({size:.0f} KB)")
        except Exception as e:
            await respond(event, f"❌ Save error: {e}")
            if tmp and os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass
    
    @client.on(events.NewMessage(pattern=r"^-slots$"))
    async def slots_cmd(event):
        if not is_authorized(event) or not first_seen(event):
            return
        playing = set(state.play_slot.values())
        lines = ["🎚 **Saved slots**"]
        for i in range(1, MAX_SLOTS + 1):
            p = slot_path(i)
            mark = " ▶️" if i in playing else ""
            if os.path.exists(p):
                lines.append(f"  {i}. ✅ {os.path.getsize(p)/1024:.0f} KB{mark}")
            else:
                lines.append(f"  {i}. ⬜ empty")
        lines.append(f"\n🔊 Output volume here: {chat_volume(state, event.chat_id)}/{MAX_VOLUME}")
        await respond(event, "\n".join(lines))
    
    @client.on(events.NewMessage(pattern=r"^-remove(?: (\d+))?$"))
    async def remove_cmd(event):
        if not is_authorized(event) or not first_seen(event):
            return
        slot = int(event.pattern_match.group(1) or 1)
        if not 1 <= slot <= MAX_SLOTS:
            await respond(event, f"❌ Slot must be 1-{MAX_SLOTS}")
            return
        existed = os.path.exists(slot_path(slot))
        await remove_slot_all(event.chat_id, slot)
        if existed:
            await respond(event, f"🗑 Slot {slot} removed (playback stopped)")
        else:
            await respond(event, f"⚠️ Slot {slot} was already empty")
    
    @client.on(events.NewMessage(pattern=r"^-join$"))
    async def join_cmd(event):
        if not is_authorized(event) or not first_seen(event):
            return
        if not VOICE_OK:
            await respond(event, "❌ Voice engine not installed (`pip install pytgcalls`)")
            return
        if event.is_private:
            await respond(event, "❌ Use in a group with an active voice chat")
            return
        await respond(event, "📞 Joining call with all accounts...")
        joined, failed = await join_all(event.chat_id)
        out = f"✅ Joined: {len(joined)} @ vol {chat_volume(state, event.chat_id)}"
        if failed:
            out += "\n⚠️ Failed: " + ", ".join(failed[:5])
        await client.send_message(event.chat_id, out)
    
    @client.on(events.NewMessage(pattern=r"^-play(?: (\d+))?$"))
    async def play_cmd(event):
        if not is_authorized(event) or not first_seen(event):
            return
        if not VOICE_OK:
            await respond(event, "❌ Voice engine not installed (`pip install pytgcalls`)")
            return
        slot = int(event.pattern_match.group(1) or 1)
        if not 1 <= slot <= MAX_SLOTS:
            await respond(event, f"❌ Slot must be 1-{MAX_SLOTS}")
            return
        if not os.path.exists(slot_path(slot)):
            await respond(event, f"❌ Slot {slot} empty — `-save {slot}` first")
            return
        played, failed = await play_all(event.chat_id, slot)
        if not played:
            await respond(event, "❌ Nobody could play:\n" + "\n".join(failed[:5]))
            return
        out = f"🔊 Slot {slot} looping on {len(played)} account(s) @ vol {chat_volume(state, event.chat_id)}"
        if failed:
            out += "\n⚠️ Failed: " + ", ".join(failed[:5])
        await client.send_message(event.chat_id, out)
    
    @client.on(events.NewMessage(pattern=r"^-leave$"))
    async def leave_cmd(event):
        if not is_authorized(event) or not first_seen(event) or not VOICE_OK:
            return
        left, failed = await leave_all(event.chat_id)
        out = f"👋 Left call: {len(left)}"
        if failed:
            out += "\n⚠️ " + ", ".join(failed[:5])
        await client.send_message(event.chat_id, out)
    
    @client.on(events.NewMessage(pattern=r"^-vol(?: (\d+))?$"))
    async def vol_cmd(event):
        if not is_authorized(event) or not first_seen(event) or not VOICE_OK:
            return
        vol = int(event.pattern_match.group(1) or MAX_VOLUME)
        vol = max(1, min(MAX_VOLUME, vol))
        n = await set_volume_all(event.chat_id, vol)
        tag = " (max output)" if vol == MAX_VOLUME else ""
        await respond(event, f"🔊 Output volume {vol}/{MAX_VOLUME}{tag} on {n} account(s)")
    
    @client.on(events.NewMessage(pattern=r"^-owner$"))
    async def owner_cmd(event):
        if not is_authorized(event):
            return
        is_global = is_global_owner(event.sender_id)
        if is_global:
            status = "👑 Global Owner"
        elif event.out or event.sender_id == state.local_owner_id:
            status = "👤 Local Owner"
        elif event.sender_id in state.owners:
            status = "👑 Local Owner (added)"
        else:
            status = "🔧 Sudo User"
        owner_list = sorted(state.owners)
        sudo_list = sorted(state.sudo_users)
        info = f"""
👑 **Owner Info**
Global Owners: `{sorted(GLOBAL_OWNER_IDS)}`
Local Owners: `{owner_list if owner_list else 'none'}`
Sudo Users: `{sudo_list if sudo_list else 'none'}`
Your Status: {status}
Session: `{state.session_name}`
Accounts: {len(accounts)}
Output Volume: `{chat_volume(state, event.chat_id)}/{MAX_VOLUME}`
Voice Engine: {'✅ ready' if state.call_app else '❌ off'}
        """
        await respond(event, info.strip())

# ============ BACKGROUND TASKS ============
async def haunt_task(client: TelegramClient, state: AccountState):
    while True:
        try:
            await asyncio.sleep(random.randint(180, 240))
            if not state.haunt_mode:
                continue
            now = time.time()
            targets = [cid for cid, ts in list(state.recent_chats.items()) if now - ts <= 300]
            for chat_id in targets:
                try:
                    await client.send_message(chat_id, "👻")
                    await asyncio.sleep(1)
                except errors.FloodWaitError as e:
                    await asyncio.sleep(e.seconds)
                except Exception as e:
                    print(f"⚠️ Haunt error: {e}")
        except Exception as e:
            print(f"⚠️ Haunt task error: {e}")
            await asyncio.sleep(30)

# ============ MAIN CLIENT RUNNER ============
async def run_client(session_name: str):
    session_path = get_session_path(session_name)
    client = TelegramClient(session_path, API_ID, API_HASH)
    
    state = AccountState(session_name=session_name)
    accounts[session_name] = state
    
    async with client:
        me = await client.get_me()
        state.local_owner_id = me.id
        state.client = client
        
        executor = CommandExecutor(client, state)
        
        print(f"✅ [{session_name}] Logged in as {me.first_name} (ID: {me.id})")
        print(f"   👑 Global Owners: {sorted(GLOBAL_OWNER_IDS)}")
        
        if VOICE_OK:
            try:
                app = PyTgCalls(client)
                await app.start()
                state.call_app = app
                print(f"📞 [{session_name}] Voice engine ready")
            except Exception as e:
                print(f"⚠️ [{session_name}] Voice engine failed: {e}")
        else:
            print(f"⚠️ [{session_name}] pytgcalls missing — call features off")
        
        create_handlers(client, state, executor)
        
        asyncio.create_task(haunt_task(client, state))
        
        await client.run_until_disconnected()
        
        if state.call_app:
            for cid in list(state.in_call):
                try:
                    await stop_play_loop(state, cid)
                    await state.call_app.leave_call(cid)
                except Exception:
                    pass
    
    print(f"🔴 [{session_name}] Disconnected")

async def run_client_with_reconnect(session_name: str):
    retry_delay = 5
    while True:
        try:
            print(f"🔌 [{session_name}] Connecting...")
            await run_client(session_name)
        except errors.AuthKeyDuplicatedError:
            print(f"❌ [{session_name}] Session conflict")
            break
        except KeyboardInterrupt:
            print(f"👋 [{session_name}] Stopped")
            break
        except Exception as e:
            print(f"⚠️ [{session_name}] Error: {e} - reconnecting in {retry_delay}s...")
            await asyncio.sleep(retry_delay)
            retry_delay = min(retry_delay * 2, 60)
        else:
            retry_delay = 5

# ============ CLI MAIN (pass --cli to run standalone CLI mode) ============
async def cli_main():
    print("\n" + "="*50)
    print("  MULTI-ACCOUNT USERBOT WITH GLOBAL CONTROL")
    print("="*50 + "\n")
    setup_global_owner()
    sessions = await setup_sessions()
    if not sessions:
        print("❌ No sessions configured. Exiting.")
        return
    await asyncio.gather(*[run_client_with_reconnect(s) for s in sessions])

if __name__ == "__main__" and "--cli" in sys.argv:
    try:
        asyncio.run(cli_main())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    sys.exit(0)


# ════════════════════════════════════════════════════════════════
#   HOSTER BOT CODE
# ════════════════════════════════════════════════════════════════

import logging
import threading
from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup, BotCommand
)
from telegram.ext import (
    Application, CommandHandler, MessageHandler, ConversationHandler,
    CallbackQueryHandler, ContextTypes, filters
)
from telegram.constants import ParseMode
from telethon.sessions import StringSession, SQLiteSession
from telethon.errors import (
    SessionPasswordNeededError, PhoneCodeExpiredError,
    PhoneCodeInvalidError, FloodWaitError
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

START_TIME = time.time()
MAX_ACCOUNTS_PER_USER = 3

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9242200548:AAEDxqYuullzTTLaHfx4MH0IwN5d0Mxny7U").strip()
OWNER_ID = int(os.environ.get("OWNER_ID", "7642402152") or 0)
SUPPORT_USERNAME = os.environ.get("SUPPORT_USERNAME", "@Admin").strip()
MAX_USERBOTS = int(os.environ.get("MAX_USERBOTS", "50") or 50)

TELEGRAM_API_ID: Optional[int] = API_ID
TELEGRAM_API_HASH: str = API_HASH
_API_CONFIG_PATH = os.path.join("data", "api_config.json")
_HOSTER_DB_PATH = os.path.join("data", "hoster_db.json")
os.makedirs("data", exist_ok=True)


def _normalize_api_id(raw) -> Optional[int]:
    if raw is None:
        return None
    s = str(raw).strip()
    return int(s) if s.isdigit() and int(s) > 0 else None


def _normalize_api_hash(raw) -> Optional[str]:
    if not raw:
        return None
    s = str(raw).strip()
    return s.lower() if len(s) >= 16 and re.fullmatch(r"[0-9a-fA-F]+", s) else None


def _api_ready() -> bool:
    return bool(TELEGRAM_API_ID and TELEGRAM_API_HASH)


def _masked_api_hash() -> str:
    if not TELEGRAM_API_HASH:
        return "not set"
    return "****" if len(TELEGRAM_API_HASH) <= 8 else f"{TELEGRAM_API_HASH[:4]}...{TELEGRAM_API_HASH[-4:]}"


def _sync_userbot_globals():
    global API_ID, API_HASH, GLOBAL_OWNER_ID
    if TELEGRAM_API_ID and TELEGRAM_API_HASH:
        API_ID = int(TELEGRAM_API_ID)
        API_HASH = str(TELEGRAM_API_HASH)
    if OWNER_ID:
        if GLOBAL_OWNER_ID in (None, 123456789):
            GLOBAL_OWNER_ID = OWNER_ID
        GLOBAL_OWNER_IDS.add(OWNER_ID)
    cfg = load_config()
    for oid in cfg.get("owner_ids") or []:
        GLOBAL_OWNER_IDS.add(int(oid))
    if cfg.get("owner_id"):
        GLOBAL_OWNER_IDS.add(int(cfg["owner_id"]))


def _load_api_profile():
    global TELEGRAM_API_ID, TELEGRAM_API_HASH
    if os.path.exists(_API_CONFIG_PATH):
        try:
            with open(_API_CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            aid = _normalize_api_id(cfg.get("api_id"))
            ahash = _normalize_api_hash(cfg.get("api_hash"))
            if aid and ahash:
                TELEGRAM_API_ID, TELEGRAM_API_HASH = aid, ahash
                _sync_userbot_globals()
                return
        except Exception as e:
            logger.warning(f"Failed to load {_API_CONFIG_PATH}: {e}")

    env_id = _normalize_api_id(os.environ.get("TELEGRAM_API_ID"))
    env_hash = _normalize_api_hash(os.environ.get("TELEGRAM_API_HASH"))
    if env_id and env_hash:
        TELEGRAM_API_ID, TELEGRAM_API_HASH = env_id, env_hash
    _sync_userbot_globals()


def _save_api_profile(api_id: int, api_hash: str):
    global TELEGRAM_API_ID, TELEGRAM_API_HASH
    TELEGRAM_API_ID = int(api_id)
    TELEGRAM_API_HASH = str(api_hash).strip()
    tmp = _API_CONFIG_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"api_id": TELEGRAM_API_ID, "api_hash": TELEGRAM_API_HASH}, f, indent=2)
    os.replace(tmp, _API_CONFIG_PATH)
    _sync_userbot_globals()


class _HosterDB:
    def __init__(self, path: str):
        self.path = path
        self._lock = threading.RLock()
        self._data = self._load()

    def _default(self) -> Dict:
        return {"users": {}, "sudo_users": [], "blocked_users": [], "welcome_video": None}

    def _load(self) -> Dict:
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    raw = json.load(f)
                base = self._default()
                base.update(raw)
                return base
            except Exception as e:
                logger.error(f"Hoster DB load error: {e}")
        return self._default()

    def _save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)
        os.replace(tmp, self.path)

    def user_exists(self, uid: int) -> bool:
        with self._lock:
            return str(uid) in self._data["users"]

    def save_user_meta(self, uid: int, meta: Dict):
        with self._lock:
            k = str(uid)
            if k not in self._data["users"]:
                self._data["users"][k] = {"accounts": []}
            self._data["users"][k].update(meta)
            self._save()

    def get_all_users(self) -> List[str]:
        with self._lock:
            return list(self._data["users"].keys())

    def user_count(self) -> int:
        with self._lock:
            return len(self._data["users"])

    def get_accounts(self, uid: int) -> List[Dict]:
        with self._lock:
            return list(self._data["users"].get(str(uid), {}).get("accounts", []))

    def get_account(self, uid: int, slot: int) -> Optional[Dict]:
        for a in self.get_accounts(uid):
            if a.get("slot") == slot:
                return a
        return None

    def add_account(self, uid: int, acct: Dict):
        with self._lock:
            k = str(uid)
            if k not in self._data["users"]:
                self._data["users"][k] = {"accounts": []}
            accts = [a for a in self._data["users"][k].get("accounts", []) if a.get("slot") != acct.get("slot")]
            accts.append(acct)
            accts.sort(key=lambda x: x.get("slot", 0))
            self._data["users"][k]["accounts"] = accts
            self._save()

    def remove_account(self, uid: int, slot: int):
        with self._lock:
            k = str(uid)
            if k in self._data["users"]:
                self._data["users"][k]["accounts"] = [
                    a for a in self._data["users"][k].get("accounts", []) if a.get("slot") != slot
                ]
                self._save()

    def hosted_count(self) -> int:
        with self._lock:
            return sum(
                sum(1 for a in u.get("accounts", []) if a.get("hosted"))
                for u in self._data["users"].values()
            )

    def is_sudo(self, uid: int, owner_id: int) -> bool:
        if uid == owner_id:
            return True
        with self._lock:
            return uid in self._data.get("sudo_users", [])

    def add_sudo(self, uid: int):
        with self._lock:
            if uid not in self._data["sudo_users"]:
                self._data["sudo_users"].append(uid)
                self._save()

    def remove_sudo(self, uid: int):
        with self._lock:
            if uid in self._data["sudo_users"]:
                self._data["sudo_users"].remove(uid)
                self._save()

    def get_sudo_users(self) -> List[int]:
        with self._lock:
            return list(self._data.get("sudo_users", []))

    def is_blocked(self, uid: int) -> bool:
        with self._lock:
            return uid in self._data.get("blocked_users", [])

    def block_user(self, uid: int):
        with self._lock:
            if uid not in self._data["blocked_users"]:
                self._data["blocked_users"].append(uid)
                self._save()

    def unblock_user(self, uid: int):
        with self._lock:
            if uid in self._data["blocked_users"]:
                self._data["blocked_users"].remove(uid)
                self._save()

    def get_blocked(self) -> List[int]:
        with self._lock:
            return list(self._data.get("blocked_users", []))

    def get_welcome_video(self) -> Optional[Dict]:
        with self._lock:
            return self._data.get("welcome_video")

    def set_welcome_video(self, video_meta: Dict):
        with self._lock:
            self._data["welcome_video"] = video_meta
            self._save()

    def remove_welcome_video(self):
        with self._lock:
            self._data["welcome_video"] = None
            self._save()


class _UserbotBridgeRunner:
    def __init__(self):
        self._loop = asyncio.new_event_loop()
        threading.Thread(target=self._run_loop, daemon=True).start()
        self._lock = threading.RLock()
        self._tasks: Dict[str, asyncio.Future] = {}
        self._started_at: Dict[str, float] = {}

    def _run_loop(self):
        asyncio.set_event_loop(self._loop)
        self._loop.run_forever()

    @staticmethod
    def _session_name(uid: int, slot: int) -> str:
        return f"u{uid}_s{slot}"

    def _write_sqlite_session(self, session_name: str, session_string: str):
        ensure_dirs()
        str_sess = StringSession(session_string)
        sqlite_sess = SQLiteSession(get_session_path(session_name))
        sqlite_sess.set_dc(str_sess.dc_id, str_sess.server_address, str_sess.port)
        sqlite_sess.auth_key = str_sess.auth_key
        sqlite_sess.save()
        sqlite_sess.close()

    def is_running(self, uid: int, slot: int) -> bool:
        sname = self._session_name(uid, slot)
        st = accounts.get(sname)
        with self._lock:
            fut = self._tasks.get(sname)
        return bool(fut and not fut.done() and st and st.client and st.client.is_connected())

    def get_uptime(self, uid: int, slot: int) -> str:
        with self._lock:
            ts = self._started_at.get(self._session_name(uid, slot))
        if not ts:
            return "0h 0m 0s"
        h, r = divmod(int(time.time() - ts), 3600)
        m, s = divmod(r, 60)
        return f"{h}h {m}m {s}s"

    def running_count(self) -> int:
        with self._lock:
            keys = list(self._tasks.keys())
        return sum(
            1 for sname in keys
            if accounts.get(sname) and accounts[sname].client and accounts[sname].client.is_connected()
        )

    def start_userbot(self, uid: int, slot: int, api_id, api_hash: str,
                      session_string: str, owner_id_str: str = "") -> bool:
        if not session_string:
            return False
        self.stop_userbot(uid, slot)
        _sync_userbot_globals()
        sname = self._session_name(uid, slot)
        try:
            self._write_sqlite_session(sname, session_string)
        except Exception as e:
            logger.error(f"[{sname}] Failed to write session file: {e}")
            return False

        fut = asyncio.run_coroutine_threadsafe(run_client_with_reconnect(sname), self._loop)
        with self._lock:
            self._tasks[sname] = fut
            self._started_at[sname] = time.time()

        for _ in range(50):
            st = accounts.get(sname)
            if st and st.client and st.client.is_connected() and st.local_owner_id:
                st.owners.add(int(uid))
                if owner_id_str and str(owner_id_str).isdigit():
                    st.owners.add(int(owner_id_str))
                return True
            if fut.done():
                return False
            time.sleep(0.2)
        return bool(accounts.get(sname) and accounts[sname].client and accounts[sname].client.is_connected())

    def stop_userbot(self, uid: int, slot: int):
        sname = self._session_name(uid, slot)
        with self._lock:
            fut = self._tasks.pop(sname, None)
            self._started_at.pop(sname, None)
        st = accounts.pop(sname, None)
        if st and st.client:
            try:
                asyncio.run_coroutine_threadsafe(st.client.disconnect(), self._loop)
            except Exception:
                pass
        if fut and not fut.done():
            self._loop.call_soon_threadsafe(fut.cancel)

    def restart_userbot(self, uid: int, slot: int, api_id, api_hash: str,
                        session_string: str, owner_id_str: str = "") -> bool:
        self.stop_userbot(uid, slot)
        time.sleep(0.3)
        return self.start_userbot(uid, slot, api_id, api_hash, session_string, owner_id_str)

    def stop_all_for_user(self, uid: int):
        for slot in range(MAX_ACCOUNTS_PER_USER + 2):
            self.stop_userbot(uid, slot)


db = _HosterDB(_HOSTER_DB_PATH)
runner = _UserbotBridgeRunner()
_load_api_profile()

ASK_PHONE, ASK_CODE, ASK_2FA = range(3)
pending_logins: dict = {}

# ════════════════════════════════════════════════════════════════
#   WEB DASHBOARD API + RENDER PORT BINDING
# ════════════════════════════════════════════════════════════════
import secrets as _secrets
from functools import wraps as _wraps

try:
    from flask import Flask as _Flask, request as _request, jsonify as _jsonify
    _FLASK_AVAILABLE = True
except ImportError:
    _FLASK_AVAILABLE = False

WEB_ADMIN_TOKEN = os.environ.get("ADMIN_API_TOKEN") or _secrets.token_urlsafe(24)
if not os.environ.get("ADMIN_API_TOKEN"):
    print(f"⚠️  ADMIN_API_TOKEN not set — generated a temporary one for this run:\n"
          f"    {WEB_ADMIN_TOKEN}\n"
          f"    Set ADMIN_API_TOKEN in your environment to keep it stable across restarts.")

web_pending: dict = {}
_telethon_loop = asyncio.new_event_loop()


def _run_telethon_loop():
    asyncio.set_event_loop(_telethon_loop)
    _telethon_loop.run_forever()


threading.Thread(target=_run_telethon_loop, daemon=True).start()


def _run_async(coro, timeout=30):
    future = asyncio.run_coroutine_threadsafe(coro, _telethon_loop)
    return future.result(timeout=timeout)


def _deploy_web_account(owner_id, phone, session_string):
    accounts_list = db.get_accounts(owner_id)
    existing = {a.get("slot") for a in accounts_list}
    slot = 0
    while slot in existing:
        slot += 1
    acct = {
        "slot": slot, "phone": phone, "name": f"Account {slot + 1}",
        "session_string": session_string, "hosted": True, "cmds": 0,
    }
    db.add_account(owner_id, acct)
    runner.start_userbot(owner_id, slot, TELEGRAM_API_ID, TELEGRAM_API_HASH, session_string, str(owner_id))
    return {
        "uid": owner_id, "slot": slot, "phone": phone, "name": acct["name"],
        "status": "running", "uptime": "0h 0m 0s", "cmds": 0,
    }


def _get_bind_port() -> int:
    # Render injects PORT (default 10000); fallback to WEB_PORT or 8081 locally
    raw = os.environ.get("PORT") or os.environ.get("WEB_PORT") or "8081"
    return int(raw)


if _FLASK_AVAILABLE:
    web_app = _Flask(__name__ + "_userbot_web")

    def _require_token(fn):
        @_wraps(fn)
        def _wrapped(*a, **kw):
            auth = _request.headers.get("Authorization", "")
            token = auth.split(" ", 1)[1] if auth.lower().startswith("bearer ") else _request.args.get("token", "")
            if not token or not _secrets.compare_digest(token, WEB_ADMIN_TOKEN):
                return _jsonify({"error": "unauthorized"}), 401
            return fn(*a, **kw)
        return _wrapped

    @web_app.after_request
    def _cors(resp):
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        resp.headers["Access-Control-Allow-Methods"] = "GET, POST, DELETE, OPTIONS"
        return resp

    @web_app.route("/")
    @web_app.route("/api/health")
    def _web_health():
        return _jsonify({"status": "ok", "api_ready": _api_ready(), "running": runner.running_count()})

    @web_app.route("/api/userbot/accounts")
    @_require_token
    def _list_accounts():
        out = []
        for uid_str in db.get_all_users():
            uid = int(uid_str)
            for acct in db.get_accounts(uid):
                slot = acct.get("slot", 0)
                out.append({
                    "uid": uid, "slot": slot,
                    "phone": acct.get("phone", "unknown"),
                    "name": acct.get("name", "Userbot"),
                    "status": "running" if runner.is_running(uid, slot) else "stopped",
                    "uptime": runner.get_uptime(uid, slot),
                    "cmds": acct.get("cmds", 0),
                })
        return _jsonify({"accounts": out})

    @web_app.route("/api/userbot/accounts/<int:uid>/<int:slot>/start", methods=["POST"])
    @_require_token
    def _start_account(uid, slot):
        acct = db.get_account(uid, slot)
        if not acct:
            return _jsonify({"error": "not found"}), 404
        ok = runner.start_userbot(uid, slot, TELEGRAM_API_ID, TELEGRAM_API_HASH,
                                   acct.get("session_string", ""), str(uid))
        return _jsonify({"ok": ok})

    @web_app.route("/api/userbot/accounts/<int:uid>/<int:slot>/stop", methods=["POST"])
    @_require_token
    def _stop_account(uid, slot):
        runner.stop_userbot(uid, slot)
        return _jsonify({"ok": True})

    @web_app.route("/api/userbot/accounts/<int:uid>/<int:slot>/restart", methods=["POST"])
    @_require_token
    def _restart_account(uid, slot):
        acct = db.get_account(uid, slot)
        if not acct:
            return _jsonify({"error": "not found"}), 404
        ok = runner.restart_userbot(uid, slot, TELEGRAM_API_ID, TELEGRAM_API_HASH,
                                     acct.get("session_string", ""), str(uid))
        return _jsonify({"ok": ok})

    @web_app.route("/api/userbot/accounts/<int:uid>/<int:slot>", methods=["DELETE"])
    @_require_token
    def _logout_account(uid, slot):
        runner.stop_userbot(uid, slot)
        db.remove_account(uid, slot)
        try:
            os.remove(get_session_path(f"u{uid}_s{slot}") + ".session")
        except OSError:
            pass
        return _jsonify({"ok": True})

    @web_app.route("/api/userbot/login/send_code", methods=["POST"])
    @_require_token
    def _login_send_code():
        data = _request.get_json(force=True, silent=True) or {}
        phone = (data.get("phone") or "").strip()
        owner_id = int(data.get("owner_id", OWNER_ID))
        if not phone:
            return _jsonify({"status": "error", "message": "phone required"}), 400
        if not _api_ready():
            return _jsonify({"status": "error",
                              "message": "Telegram API ID/hash not configured on the server (see /setapi)."}), 400
        try:
            async def _send():
                client = TelegramClient(StringSession(), TELEGRAM_API_ID, TELEGRAM_API_HASH)
                await client.connect()
                result = await client.send_code_request(phone)
                return client, result.phone_code_hash
            client, phone_code_hash = _run_async(_send())
            pending_id = _secrets.token_urlsafe(16)
            web_pending[pending_id] = {
                "client": client, "phone": phone,
                "phone_code_hash": phone_code_hash, "owner_id": owner_id,
            }
            return _jsonify({"status": "ok", "pending_id": pending_id})
        except FloodWaitError as e:
            return _jsonify({"status": "error", "message": f"Flood wait: try again in {e.seconds}s"}), 429
        except Exception as e:
            return _jsonify({"status": "error", "message": str(e)[:200]}), 400

    @web_app.route("/api/userbot/login/verify_code", methods=["POST"])
    @_require_token
    def _login_verify_code():
        data = _request.get_json(force=True, silent=True) or {}
        pending_id = data.get("pending_id")
        code = (data.get("code") or "").strip()
        pending = web_pending.get(pending_id)
        if not pending:
            return _jsonify({"status": "error", "message": "Session expired, start again."}), 400
        client = pending["client"]
        try:
            async def _verify():
                await client.sign_in(pending["phone"], code, phone_code_hash=pending["phone_code_hash"])
                return client.session.save()
            session_string = _run_async(_verify())
            web_pending.pop(pending_id, None)
            account = _deploy_web_account(pending["owner_id"], pending["phone"], session_string)
            return _jsonify({"status": "ok", "account": account})
        except SessionPasswordNeededError:
            return _jsonify({"status": "needs_2fa"})
        except PhoneCodeInvalidError:
            return _jsonify({"status": "error", "message": "Wrong code, try again."}), 400
        except PhoneCodeExpiredError:
            web_pending.pop(pending_id, None)
            return _jsonify({"status": "error", "message": "Code expired, request a new one."}), 400
        except Exception as e:
            return _jsonify({"status": "error", "message": str(e)[:200]}), 400

    @web_app.route("/api/userbot/login/verify_password", methods=["POST"])
    @_require_token
    def _login_verify_password():
        data = _request.get_json(force=True, silent=True) or {}
        pending_id = data.get("pending_id")
        password = data.get("password") or ""
        pending = web_pending.get(pending_id)
        if not pending:
            return _jsonify({"status": "error", "message": "Session expired, start again."}), 400
        client = pending["client"]
        try:
            async def _verify():
                await client.sign_in(password=password)
                return client.session.save()
            session_string = _run_async(_verify())
            web_pending.pop(pending_id, None)
            account = _deploy_web_account(pending["owner_id"], pending["phone"], session_string)
            return _jsonify({"status": "ok", "account": account})
        except Exception:
            return _jsonify({"status": "error", "message": "Wrong 2FA password"}), 400

    def start_web_api():
        port = _get_bind_port()
        t = threading.Thread(target=lambda: web_app.run(host="0.0.0.0", port=port), daemon=True)
        t.start()
        print(f"🌐 Userbot dashboard & Render health server listening on 0.0.0.0:{port}")
else:
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class _FallbackHealthHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = json.dumps({"status": "ok", "api_ready": _api_ready()}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    def start_web_api():
        port = _get_bind_port()
        srv = ThreadingHTTPServer(("0.0.0.0", port), _FallbackHealthHandler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        print(f"🌐 Render health server listening on 0.0.0.0:{port} (install flask for full dashboard API)")


# ════════════════════════════════════════════════════════════════════════════════
#   FONT STYLES & HELPERS
# ════════════════════════════════════════════════════════════════════════════════

def bold_serif(t: str) -> str:
    result = ""
    for c in t:
        if 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D400)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D41A)
        elif '0' <= c <= '9': result += chr(ord(c) - ord('0') + 0x1D7CE)
        else: result += c
    return result

def italic_serif(t: str) -> str:
    special = {'h': '𝒽', 'e': '𝑒', 'i': '𝑖', 'j': '𝑗'}
    result = ""
    for c in t:
        if c in special: result += special[c]
        elif 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D434)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D44E)
        else: result += c
    return result

def script(t: str) -> str:
    result = ""
    for c in t:
        if 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D4D0)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D4EA)
        else: result += c
    return result

def double_struck(t: str) -> str:
    special_map = {'C': 'ℂ', 'H': 'ℍ', 'N': 'ℕ', 'P': 'ℙ', 'Q': 'ℚ', 'R': 'ℝ', 'Z': 'ℤ'}
    result = ""
    for c in t:
        if c in special_map: result += special_map[c]
        elif 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D538)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D552)
        elif '0' <= c <= '9': result += chr(ord(c) - ord('0') + 0x1D7D8)
        else: result += c
    return result

def sans_bold(t: str) -> str:
    result = ""
    for c in t:
        if 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D5D4)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D5EE)
        elif '0' <= c <= '9': result += chr(ord(c) - ord('0') + 0x1D7EC)
        else: result += c
    return result

def mono(t: str) -> str:
    result = ""
    for c in t:
        if 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D670)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D68A)
        elif '0' <= c <= '9': result += chr(ord(c) - ord('0') + 0x1D7F6)
        else: result += c
    return result

def fraktur(t: str) -> str:
    special = {'C': 'ℭ', 'H': 'ℌ', 'I': 'ℑ', 'R': 'ℜ', 'Z': 'ℨ'}
    result = ""
    for c in t:
        if c in special: result += special[c]
        elif 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D504)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D51E)
        else: result += c
    return result

def bold_italic_serif(t: str) -> str:
    result = ""
    for c in t:
        if 'A' <= c <= 'Z': result += chr(ord(c) - ord('A') + 0x1D468)
        elif 'a' <= c <= 'z': result += chr(ord(c) - ord('a') + 0x1D482)
        else: result += c
    return result

DIV  = "━━━━━━━━━━━━━━━━━━━━━━━━━━"
DIV2 = "·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·͜·"
DIV3 = "⋯⋯⋯⋯⋯⋯⋯⋯⋯⋯⋯⋯⋯"
TOP  = "╔══════════════════════════╗"
BOT  = "╚══════════════════════════╝"
MID  = "╠══════════════════════════╣"


def is_owner(uid): return uid == OWNER_ID
def is_premium(uid): return is_owner(uid) or db.is_sudo(uid, OWNER_ID)

def uptime_str():
    e = int(time.time() - START_TIME)
    h, r = divmod(e, 3600); m, s = divmod(r, 60)
    return f"{h}h {m}m {s}s"

def _phone_label(acct: dict) -> str:
    phone = acct.get("phone", "")
    return phone if phone else f"Account #{acct.get('slot', 0) + 1}"

async def owner_only(update: Update) -> bool:
    if not is_owner(update.effective_user.id):
        await update.message.reply_text(
            f"{TOP}\n║  🔒  {bold_serif('Access Denied')}  🔒  ║\n{BOT}\n\n"
            f"{script('This command is restricted to')}\n👑 {sans_bold('Owners Only')}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return False
    return True

async def premium_only(update: Update) -> bool:
    if not is_premium(update.effective_user.id):
        await update.message.reply_text(
            f"🌟 {bold_serif('Premium Required')}\n\n"
            f"{script('This feature is for')}\n"
            f"👑 {sans_bold('Owners')} & {sans_bold('Premium Users')} {script('only')}\n\n"
            f"📩 {mono('Contact:')} {SUPPORT_USERNAME}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return False
    return True

async def check_blocked(update: Update) -> bool:
    if db.is_blocked(update.effective_user.id):
        await update.message.reply_text(
            f"🚫 {bold_serif('You have been Blocked')}\n\n"
            f"{script('Contact support to appeal.')}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return False
    return True

async def cleanup_pending(uid: int):
    data = pending_logins.pop(uid, None)
    if data and data.get("client"):
        try: await data["client"].disconnect()
        except: pass

async def animate_text(message, frames, parse_mode=ParseMode.MARKDOWN, delay=0.12):
    last = None
    for frame in frames:
        if frame == last:
            continue
        try:
            await message.edit_text(frame, parse_mode=parse_mode)
        except Exception:
            try:
                await message.edit_text(frame)
            except Exception:
                pass
        last = frame
        await asyncio.sleep(delay)

def _api_banner():
    if _api_ready():
        return (
            f"🔐 {sans_bold('API Profile')} : {script('Ready')}  "
            f"• {mono(str(TELEGRAM_API_ID))} • {mono(_masked_api_hash())}"
        )
    return f"⚠️ {bold_serif('API Profile Missing')} — {script('/setapi to configure')}"


# ════════════════════════════════════════════════════════════════════════════════
#   HOSTER BOT HANDLERS
# ════════════════════════════════════════════════════════════════════════════════

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    uid  = update.effective_user.id
    name = update.effective_user.first_name or "User"

    if not db.user_exists(uid):
        db.save_user_meta(uid, {"first_name": name, "joined_at": int(time.time())})

    accounts = db.get_accounts(uid)
    hosted   = [a for a in accounts if a.get("hosted")]
    running  = [a for a in hosted if runner.is_running(uid, a["slot"])]

    if hosted:
        status_line = (
            f"\n📱 {fraktur('Accounts')} : {mono(str(len(hosted)))} hosted  "
            f"| {mono(str(len(running)))} running"
        )
    else:
        status_line = f"\n⚪ {fraktur('Userbot')}: {italic_serif('Not hosted yet')}"

    keyboard = [
        [
            InlineKeyboardButton("🚀  𝗛𝗼𝘀𝘁 𝗠𝘆 𝗨𝘀𝗲𝗿𝗯𝗼𝘁  ✦", callback_data="host"),
            InlineKeyboardButton("📚  𝗖𝗼𝗺𝗺𝗮𝗻𝗱𝘀  ✦",        callback_data="commands"),
        ],
        [
            InlineKeyboardButton("📊  𝗟𝗶𝘃𝗲 𝗦𝘁𝗮𝘁𝘂𝘀  ✦",   callback_data="status"),
            InlineKeyboardButton("🗑️  𝗔𝗰𝗰𝗼𝘂𝗻𝘁𝘀  ✦",   callback_data="menu_logout"),
        ],
        [
            InlineKeyboardButton("📞  𝗦𝘂𝗽𝗽𝗼𝗿𝘁  ✦",          callback_data="support"),
            InlineKeyboardButton("💡  𝗛𝗲𝗹𝗽 & 𝗚𝘂𝗶𝗱𝗲  ✦", callback_data="help"),
        ],
    ]
    if is_owner(uid):
        keyboard.append([
            InlineKeyboardButton("📢  𝗕𝗿𝗼𝗮𝗱𝗰𝗮𝘀𝘁  ✦", callback_data="broadcast_menu"),
            InlineKeyboardButton("🔐  𝗔𝗣𝗜 𝗦𝗲𝘁𝘁𝗶𝗻𝗴𝘀  ✦", callback_data="api_settings"),
        ])

    live_state = (
        f"🟢 {sans_bold('ONLINE')}  •  {mono(str(len(running)))} running"
        if hosted else
        f"⚪ {sans_bold('READY')}  •  {italic_serif('No userbot hosted yet')}"
    )
    api_state = (
        f"🔐 {sans_bold('API')}  •  {script('Configured')}"
        if _api_ready() else
        f"🔐 {sans_bold('API')}  •  {script('Setup required')}"
    )

    text = (
        "╭──────────────────────────────╮\n"
        f"│   ✦  {double_struck('SID PREMIUM HOSTER')}  ✦   │\n"
        "├──────────────────────────────┤\n"
        f"│  👋 {bold_serif('Welcome')}, {bold_serif(name)}\n"
        f"│  ⚡ {sans_bold('Advance V6')}   •   🚀 {script('Fast & Secure')}\n"
        "╰──────────────────────────────╯\n\n"
        f"{DIV}\n"
        f"🧩 {bold_serif('CONTROL CENTER')}\n"
        f"{DIV}\n"
        f"{live_state}\n"
        f"{api_state}\n"
        f"📦 {sans_bold('Features')}  •  {mono('500+ Commands')}\n"
        f"⚔️ {sans_bold('Engine')}    •  {mono('20 Modes')}  •  {mono('1000+ Texts')}\n"
        f"🪪 {fraktur('Your ID')} • `{uid}`\n"
        f"{status_line}\n\n"
        "╭──────────────────────────────╮\n"
        f"│  ✨ {sans_bold('Choose your next action')}   │\n"
        f"│  {italic_serif('Fast access • Smooth control • Live status')} │\n"
        "╰──────────────────────────────╯"
    )

    welcome_video = db.get_welcome_video()
    if welcome_video:
        file_id = welcome_video.get("file_id")
        is_video_note = welcome_video.get("is_video_note", False)
        try:
            if is_video_note:
                await update.message.reply_video_note(
                    video_note=file_id, caption=text, parse_mode=ParseMode.MARKDOWN,
                    reply_markup=InlineKeyboardMarkup(keyboard),
                )
            else:
                await update.message.reply_video(
                    video=file_id, caption=text, parse_mode=ParseMode.MARKDOWN,
                    reply_markup=InlineKeyboardMarkup(keyboard),
                )
        except Exception as e:
            logger.error(f"Failed to send welcome video: {e}")
            await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(keyboard))
    else:
        intro = await update.message.reply_text(
            f"╭──────────────────────────────╮\n"
            f"│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n"
            f"╰──────────────────────────────╯\n\n"
            f"⏳ {sans_bold('Initializing secure control panel')}...",
            parse_mode=ParseMode.MARKDOWN,
        )
        await animate_text(
            intro,
            [
                f"╭──────────────────────────────╮\n│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n╰──────────────────────────────╯\n\n⚡ {sans_bold('Loading')} · `▱▱▱▱▱`",
                f"╭──────────────────────────────╮\n│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n╰──────────────────────────────╯\n\n⚡ {sans_bold('Loading')} · `▰▱▱▱▱`",
                f"╭──────────────────────────────╮\n│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n╰──────────────────────────────╯\n\n⚡ {sans_bold('Loading')} · `▰▰▰▱▱`",
                f"╭──────────────────────────────╮\n│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n╰──────────────────────────────╯\n\n⚡ {sans_bold('Loading')} · `▰▰▰▰▱`",
                f"╭──────────────────────────────╮\n│  ✦  {double_struck('SID PREMIUM HOSTER')}  ✦  │\n╰──────────────────────────────╯\n\n✅ {sans_bold('Control panel ready')} · `▰▰▰▰▰`",
            ],
            delay=0.10,
        )
        await asyncio.sleep(0.18)
        try:
            await intro.edit_text(text, parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(keyboard))
        except Exception:
            await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(keyboard))


API_SET_ID, API_SET_HASH = range(10, 12)

async def cmd_setapi_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update):
        return ConversationHandler.END
    if _api_ready():
        current = f"\n\n🧩 {sans_bold('Current')}: {mono(str(TELEGRAM_API_ID))}\n🔑 {sans_bold('Hash')}: {mono(_masked_api_hash())}"
    else:
        current = "\n\n⚠️ No API profile is configured yet."
    await update.message.reply_text(
        f"{TOP}\n║  🔐  {bold_serif('API Profile V6')}  🔐  ║\n{BOT}\n\n"
        f"{script('This saves the Telegram API ID and API hash on the server.')}{current}\n\n"
        f"1️⃣ {script('Send your Telegram API ID')}\n2️⃣ {script('Then send your Telegram API hash')}\n\n"
        f"🛡️ {italic_serif('Owner only • stored in data/api_config.json')}\n🚫 {italic_serif('Send /cancel to abort')}",
        parse_mode=ParseMode.MARKDOWN,
    )
    return API_SET_ID

async def cmd_setapi_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    api_id = _normalize_api_id(update.message.text.strip())
    if not api_id:
        await update.message.reply_text(f"❌ {bold_serif('Invalid API ID')}\n\n{script('Example')}: {mono('12345678')}", parse_mode=ParseMode.MARKDOWN)
        return API_SET_ID
    context.user_data["v6_api_id"] = api_id
    await update.message.reply_text(
        f"✅ {sans_bold('API ID accepted')}: {mono(str(api_id))}\n\n🔑 {script('Now send your Telegram API hash')}\n🚫 {italic_serif('Or send /cancel')}",
        parse_mode=ParseMode.MARKDOWN,
    )
    return API_SET_HASH

async def cmd_setapi_hash(update: Update, context: ContextTypes.DEFAULT_TYPE):
    api_hash = _normalize_api_hash(update.message.text.strip())
    api_id = _normalize_api_id(context.user_data.get("v6_api_id"))
    if not api_id:
        await update.message.reply_text(f"❌ {bold_serif('API setup state lost.')}\n\n{script('Please run /setapi again.')}", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END
    if not api_hash:
        await update.message.reply_text(f"❌ {bold_serif('Invalid API hash')}\n\n{script('Use the hash shown by Telegram at my.telegram.org')}", parse_mode=ParseMode.MARKDOWN)
        return API_SET_HASH
    msg = await update.message.reply_text(f"⏳ {bold_serif('Saving API Profile')}...\n{DIV2}")
    try:
        _save_api_profile(api_id, api_hash)
        context.user_data.pop("v6_api_id", None)
        await animate_text(msg, [
            f"🔐 {sans_bold('Encrypting profile state')}... 1/3",
            f"💾 {sans_bold('Saving API profile')}... 2/3",
            f"✅ {sans_bold('Applying runtime configuration')}... 3/3",
        ], delay=0.10)
        await msg.edit_text(
            f"{TOP}\n║  ✅  {bold_serif('API Profile Saved')}  ✅  ║\n{BOT}\n\n"
            f"🆔 {sans_bold('API ID')}   : {mono(str(TELEGRAM_API_ID))}\n"
            f"🔑 {sans_bold('API Hash')} : {mono(_masked_api_hash())}\n\n{_api_banner()}",
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception as e:
        context.user_data.pop("v6_api_id", None)
        await msg.edit_text(f"❌ {bold_serif('API Save Failed')}\n\n{mono(str(e)[:160])}", parse_mode=ParseMode.MARKDOWN)
    return ConversationHandler.END

async def cmd_apistatus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update):
        return
    await update.message.reply_text(
        f"{TOP}\n║  📡  {bold_serif('API Runtime Status')}  📡  ║\n{BOT}\n\n{_api_banner()}\n💾 {sans_bold('Config File')}: {mono('data/api_config.json')}",
        parse_mode=ParseMode.MARKDOWN,
    )

async def cmd_api_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.pop("v6_api_id", None)
    await update.message.reply_text(f"🚫 {bold_serif('API setup cancelled.')}")
    return ConversationHandler.END

async def cmd_setwelcomevideo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    reply = update.message.reply_to_message
    if not reply:
        await update.message.reply_text(f"📽️ {bold_serif('Set Welcome Video')}\n\n{script('Reply to a video or video note with')}\n{mono('/setwelcomevideo')}", parse_mode=ParseMode.MARKDOWN)
        return
    file_id = None
    is_video_note = False
    if reply.video:
        file_id = reply.video.file_id
    elif reply.video_note:
        file_id = reply.video_note.file_id
        is_video_note = True
    else:
        await update.message.reply_text(f"❌ {bold_serif('Reply must be a video or video note.')}", parse_mode=ParseMode.MARKDOWN)
        return
    db.set_welcome_video({"file_id": file_id, "is_video_note": is_video_note})
    await update.message.reply_text(f"✅ {bold_serif('Welcome video set successfully!')}", parse_mode=ParseMode.MARKDOWN)

async def cmd_removewelcomevideo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    if db.get_welcome_video() is None:
        await update.message.reply_text(f"⚠️ {italic_serif('No welcome video is currently set.')}", parse_mode=ParseMode.MARKDOWN)
        return
    db.remove_welcome_video()
    await update.message.reply_text(f"🗑️ {bold_serif('Welcome video removed.')}", parse_mode=ParseMode.MARKDOWN)

async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    text = (
        f"❓ {double_struck('Help')} & {double_struck('Commands')}\n{DIV}\n\n"
        f"🔹 {mono('/start')}       {script('Grand Welcome Screen')}\n"
        f"🔹 {mono('/help')}        {script('This Help Menu')}\n"
        f"🔹 {mono('/commands')}    {script('Userbot Features List')}\n"
        f"🔹 {mono('/host')}        {script('Add & Deploy Account')}\n"
        f"🔹 {mono('/myaccounts')}  {script('Manage All Accounts')}\n"
        f"🔹 {mono('/status')}      {script('Check All Userbots')}\n"
        f"🔹 {mono('/restart')}     {script('Restart Userbot')}\n"
        f"🔹 {mono('/logout')}      {script('Logout an Account')}\n"
        f"🔹 {mono('/support')}     {script('Contact Admin')}\n\n"
        f"{DIV}\n👑 {sans_bold('Owner')}: {mono('/setapi /apistatus /restartall /refresh /sudolist /setdp /block /unblock /blockeduser /stats /broadcast /setwelcomevideo /removewelcomevideo')}"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

async def cmd_commands(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    text = (
        f"⚡ {double_struck('SID Advance V6')} — {script('Userbot Features')}\n{DIV}\n\n"
        f"⚔️ {bold_serif('Spam Loops')}: {mono('-null -rebel -akshu -dipesh -marco -sid -arcons -rox')}\n"
        f"💥 {bold_serif('Fast Spam')}: {mono('-spam <text>  -rr <text>  -stop')}\n"
        f"👻 {bold_serif('Ghost')}: {mono('-haunt  -copycat  -ghost  -purge')}\n"
        f"🔇 {bold_serif('Chat Control')}: {mono('-mute -unmute -muteall -unmuteall -sp -safe -unsafe')}\n"
        f"🛡️ {bold_serif('Group')}: {mono('-admin -take -kick -ban -unban -pin -unpin')}\n"
        f"🎭 {bold_serif('Settings')}: {mono('-react -typing -afk -tag -forward -clone -back')}\n"
        f"📞 {bold_serif('Voice')}: {mono('-save <1-5> -slots -remove <1-5> -join -play <1-5> -vol <1-200> -leave')}\n"
        f"🔐 {bold_serif('Access')}: {mono('-menu -id -info -owner -addowner -rmowner -sudo -unsudo')}\n\n"
        f"{DIV}\n🚀 {script('Deploy Yours')} → /host"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

async def cmd_host_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.callback_query:
        await update.callback_query.answer()
        reply = update.callback_query.message.reply_text
    else:
        reply = update.message.reply_text

    if not await check_blocked(update): return ConversationHandler.END
    uid = update.effective_user.id

    accounts_list = db.get_accounts(uid)
    hosted = [a for a in accounts_list if a.get("hosted")]
    if len(hosted) >= MAX_ACCOUNTS_PER_USER:
        await reply(
            f"📱 {bold_serif('Account Limit Reached')}\n\n"
            f"{script('You already have')} {mono(str(len(hosted)))} {script('accounts hosted.')}\n"
            f"🗑️ {script('Logout an account first:')} /logout",
            parse_mode=ParseMode.MARKDOWN,
        )
        return ConversationHandler.END

    if db.hosted_count() >= MAX_USERBOTS and not is_premium(uid):
        await reply(f"😔 {sans_bold('Slots Full')} ({db.hosted_count()}/{MAX_USERBOTS})", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END

    await cleanup_pending(uid)

    if not _api_ready():
        await reply(f"🔐 {bold_serif('Telegram API Required')}\n\n👤 {script('Owner')}: run {mono('/setapi')} once.", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END

    extra = f"\n\n📱 {italic_serif('Account')} {mono(str(len(hosted)+1))} {italic_serif('of')} {mono(str(MAX_ACCOUNTS_PER_USER))}" if hosted else ""
    await reply(
        f"{TOP}\n║  🚀  {bold_serif('Deploy Your Userbot')}  🚀  ║\n{BOT}\n\n"
        f"📱 {sans_bold('Step 1 of 3')}\n{DIV3}\n{script('Enter your Telegram Phone Number')}\n\n"
        f"🌍 {fraktur('Format')}: {mono('+91XXXXXXXXXX')}{extra}\n\n🔴 {italic_serif('Send /cancel to abort')}",
        parse_mode=ParseMode.MARKDOWN,
    )
    return ASK_PHONE

async def host_got_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid   = update.effective_user.id
    phone = update.message.text.strip()
    digits = phone.replace("+", "").replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 7:
        await update.message.reply_text(f"❌ {bold_serif('Invalid Number')}: {mono('+91XXXXXXXXXX')}", parse_mode=ParseMode.MARKDOWN)
        return ASK_PHONE

    msg = await update.message.reply_text(f"⏳ {sans_bold('Preparing Telegram Login')}... 🔄")
    try:
        client = TelegramClient(StringSession(), TELEGRAM_API_ID, TELEGRAM_API_HASH)
        await client.connect()
        result = await client.send_code_request(phone)
        pending_logins[uid] = {"client": client, "phone": phone, "phone_code_hash": result.phone_code_hash}
        await msg.edit_text(
            f"{TOP}\n║  📨  {bold_serif('OTP Sent Successfully')}  📨  ║\n{BOT}\n\n"
            f"📱 {fraktur('Number')}: {mono(phone)}\n\n📩 {sans_bold('Step 2 of 3')}\n{DIV3}\n"
            f"{script('Enter the Login Code from your Telegram app')}\n💡 {mono('Example')}: {bold_serif('1 2 3 4 5')}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return ASK_CODE
    except FloodWaitError as e:
        await cleanup_pending(uid)
        await msg.edit_text(f"⏳ {sans_bold('Flood Wait!')} {mono(str(e.seconds) + 's')} baad try karo.")
        return ConversationHandler.END
    except Exception as e:
        await cleanup_pending(uid)
        await msg.edit_text(f"❌ {bold_serif('Error')}\n{mono(str(e)[:120])}\n\n{script('Try again:')} /host", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END

async def host_got_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid  = update.effective_user.id
    code = update.message.text.strip().replace(" ", "")
    pending = pending_logins.get(uid)
    if not pending:
        await update.message.reply_text(f"❌ {sans_bold('Session expired. Try /host again.')}")
        return ConversationHandler.END

    client: TelegramClient = pending["client"]
    msg = await update.message.reply_text(f"🔐 {sans_bold('Verifying OTP')}...")
    try:
        await client.sign_in(pending["phone"], code, phone_code_hash=pending["phone_code_hash"])
        session_string = client.session.save()
        await client.disconnect()
        pending_logins.pop(uid, None)
        await _deploy_userbot(update, context, uid, session_string, pending["phone"], msg)
        return ConversationHandler.END
    except SessionPasswordNeededError:
        await msg.edit_text(
            f"{TOP}\n║  🔒  {bold_serif('2FA Detected')}  🔒  ║\n{BOT}\n\n"
            f"🛡️ {sans_bold('Step 3 of 3')}\n{DIV3}\n🔑 {fraktur('Enter your 2FA Password')}:",
            parse_mode=ParseMode.MARKDOWN,
        )
        return ASK_2FA
    except PhoneCodeInvalidError:
        await msg.edit_text(f"❌ {bold_serif('Wrong Code!')} Dobara enter karo:", parse_mode=ParseMode.MARKDOWN)
        return ASK_CODE
    except PhoneCodeExpiredError:
        await cleanup_pending(uid)
        await msg.edit_text(f"⏳ {sans_bold('Code Expired!')} Dobara /host karo.", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END
    except Exception as e:
        await cleanup_pending(uid)
        await msg.edit_text(f"❌ {bold_serif('Error')}\n{mono(str(e)[:120])}\n\nDobara /host karo.", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END

async def host_got_2fa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid      = update.effective_user.id
    password = update.message.text.strip()
    pending  = pending_logins.get(uid)
    if not pending:
        await update.message.reply_text("❌ Session expire ho gayi. /host karo.")
        return ConversationHandler.END

    client: TelegramClient = pending["client"]
    phone: str = pending.get("phone", "")
    msg = await update.message.reply_text(f"🔐 {sans_bold('Verifying 2FA Password')}...")
    try:
        await client.sign_in(password=password)
        session_string = client.session.save()
        await client.disconnect()
        pending_logins.pop(uid, None)
        await _deploy_userbot(update, context, uid, session_string, phone, msg)
        return ConversationHandler.END
    except Exception as e:
        await cleanup_pending(uid)
        await msg.edit_text(f"❌ {bold_serif('Wrong 2FA Password')}\n{mono(str(e)[:120])}\n\nDobara /host karo.", parse_mode=ParseMode.MARKDOWN)
        return ConversationHandler.END

async def _deploy_userbot(update, context, uid, session_string, phone, msg):
    name = update.effective_user.first_name or "User"
    existing = {a.get("slot") for a in db.get_accounts(uid)}
    slot = 0
    while slot in existing:
        slot += 1
    acc_num = slot + 1

    await msg.edit_text(f"⏳ {double_struck('Deploying Account')} #{acc_num}... 🔄\n{DIV2}")
    ok = runner.start_userbot(uid, slot, str(TELEGRAM_API_ID), TELEGRAM_API_HASH, session_string, str(uid))
    if ok:
        db.save_user_meta(uid, {"first_name": name})
        db.add_account(uid, {
            "slot": slot, "session_string": session_string,
            "hosted": True, "hosted_at": int(time.time()), "phone": phone,
        })
        await msg.edit_text(
            f"{TOP}\n║  🎉  {bold_serif('Deploy Successful')}  🎉  ║\n{BOT}\n\n"
            f"✅ {sans_bold('Account')} : {mono('#' + str(acc_num))}\n"
            f"📱 {sans_bold('Phone')}   : {mono(phone if phone else 'N/A')}\n"
            f"⚡ {sans_bold('Version')} : {mono('SID Advance V6')}\n\n{DIV}\n"
            f"🔹 {italic_serif('Kisi bhi chat mein')} {mono('-menu')} {italic_serif('bhejo')}\n"
            f"🔹 /myaccounts {italic_serif('se sab accounts dekho')}",
            parse_mode=ParseMode.MARKDOWN,
        )
    else:
        await msg.edit_text(f"❌ {bold_serif('Deploy Failed')}\n\n📩 {sans_bold('Support')}: {SUPPORT_USERNAME}", parse_mode=ParseMode.MARKDOWN)

async def host_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await cleanup_pending(update.effective_user.id)
    await update.message.reply_text(f"🚫 {bold_serif('Login Cancelled')}\n\n{script('Use /host to try again anytime.')}")
    return ConversationHandler.END

async def cmd_broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update):
        return
    reply = update.message.reply_to_message
    text_arg = " ".join(context.args).strip()
    if not reply and not text_arg:
        await update.message.reply_text(f"📝 {script('Reply to any message with')} {mono('/broadcast')}", parse_mode=ParseMode.MARKDOWN)
        return
    users = [int(u) for u in db.get_all_users() if u.isdigit() and int(u) != OWNER_ID and not db.is_blocked(int(u))]
    if not users:
        await update.message.reply_text(f"⚠️ {bold_serif('No eligible users found.')}", parse_mode=ParseMode.MARKDOWN)
        return
    progress = await update.message.reply_text(f"📢 {bold_serif('Broadcast Starting')}... {mono(f'0/{len(users)}')}", parse_mode=ParseMode.MARKDOWN)
    sent = failed = 0
    for index, target_uid in enumerate(users, 1):
        try:
            if reply:
                await context.bot.copy_message(chat_id=target_uid, from_chat_id=update.effective_chat.id, message_id=reply.message_id)
            else:
                await context.bot.send_message(chat_id=target_uid, text=text_arg)
            sent += 1
        except Exception:
            failed += 1
        if index % 10 == 0 or index == len(users):
            try:
                await progress.edit_text(f"📢 {bold_serif('Broadcasting')}... {mono(f'{index}/{len(users)}')} (✅ {sent} | ❌ {failed})", parse_mode=ParseMode.MARKDOWN)
            except Exception:
                pass
    await progress.edit_text(
        f"{TOP}\n║  ✅  {bold_serif('Broadcast Complete')}  ✅  ║\n{BOT}\n\n"
        f"📨 {sans_bold('Sent')}: {mono(str(sent))}  ❌ {sans_bold('Failed')}: {mono(str(failed))}  👥 {sans_bold('Total')}: {mono(str(len(users)))}",
        parse_mode=ParseMode.MARKDOWN,
    )

async def cmd_myaccounts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    uid = update.effective_user.id
    hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
    if not hosted:
        await update.message.reply_text(
            f"📱 {bold_serif('No Accounts Hosted Yet')}\n\n{script('Get started with /host')}",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🚀 Host My First Userbot", callback_data="host")]]),
        )
        return
    lines, keyboard = [], []
    for acct in hosted:
        slot = acct.get("slot", 0)
        alive = runner.is_running(uid, slot)
        up_str = f"  ⏱️ {runner.get_uptime(uid, slot)}" if alive else ""
        lines.append(f"{'🟢' if alive else '🔴'} {bold_serif('Acc #' + str(slot+1))} — {mono(_phone_label(acct))}{up_str}")
        row = [
            InlineKeyboardButton(f"🔄 Restart #{slot+1}", callback_data=f"restart_acc_{slot}")
            if alive else InlineKeyboardButton(f"▶️ Start #{slot+1}", callback_data=f"start_acc_{slot}"),
            InlineKeyboardButton(f"🗑️ Logout #{slot+1}", callback_data=f"logout_acc_{slot}"),
        ]
        keyboard.append(row)
    if len(hosted) < MAX_ACCOUNTS_PER_USER:
        keyboard.append([InlineKeyboardButton("➕ Add Another Account", callback_data="add_acc")])
    await update.message.reply_text(
        f"{TOP}\n║  📱  {double_struck('My Accounts')} ({len(hosted)}/{MAX_ACCOUNTS_PER_USER})  📱  ║\n{BOT}\n\n" + "\n".join(lines),
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    uid = update.effective_user.id
    hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
    if not hosted:
        await update.message.reply_text(f"❌ {bold_serif('No Userbot Found')}\n\n{script('Deploy one using')} /host", parse_mode=ParseMode.MARKDOWN)
        return
    import datetime
    lines = []
    for acct in hosted:
        slot = acct.get("slot", 0)
        alive = runner.is_running(uid, slot)
        hosted_at = acct.get("hosted_at", 0)
        since = datetime.datetime.fromtimestamp(hosted_at).strftime("%d %b %Y  %H:%M") if hosted_at else "—"
        lines.append(
            f"{'🟢' if alive else '🔴'} {sans_bold('Account #' + str(slot+1))} — {mono(_phone_label(acct))}\n"
            f"   ⏱️ {mono(runner.get_uptime(uid, slot) if alive else '—')}   📅 {mono(since)}"
        )
    await update.message.reply_text(
        f"{TOP}\n║  📊  {double_struck('Userbot Status')}  📊  ║\n{BOT}\n\n" + "\n\n".join(lines),
        parse_mode=ParseMode.MARKDOWN,
    )

async def cmd_restart(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    uid = update.effective_user.id
    hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
    if not hosted:
        await update.message.reply_text(f"❌ {bold_serif('No Userbot Found.')} {script('Use /host first.')}", parse_mode=ParseMode.MARKDOWN)
        return
    if len(hosted) == 1:
        acct = hosted[0]
        msg = await update.message.reply_text(f"🔄 {sans_bold('Restarting Account')} #{acct['slot']+1}...")
        ok = runner.restart_userbot(uid, acct["slot"], str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct.get("session_string", ""), str(uid))
        await msg.edit_text(f"✅ {double_struck('Restarted')}! Test with {mono('-menu')}" if ok else f"❌ {bold_serif('Restart Failed')}", parse_mode=ParseMode.MARKDOWN)
        return
    kb = [[InlineKeyboardButton(f"🔄 Restart #{a['slot']+1} — {_phone_label(a)}", callback_data=f"restart_acc_{a['slot']}")] for a in hosted]
    kb.append([InlineKeyboardButton("❌ Cancel", callback_data="cancel_action")])
    await update.message.reply_text(f"🔄 {bold_serif('Which account to restart?')}", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(kb))

async def cmd_logout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    uid = update.effective_user.id
    hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
    if not hosted:
        await update.message.reply_text(f"❌ {italic_serif('Koi active userbot nahi hai.')}")
        return
    if len(hosted) == 1:
        acct = hosted[0]
        kb = [[
            InlineKeyboardButton("✅ Haan, Logout Karo", callback_data=f"confirm_logout_{acct['slot']}"),
            InlineKeyboardButton("❌ Cancel", callback_data="cancel_action"),
        ]]
        await update.message.reply_text(
            f"⚠️ {bold_serif('Logout Confirmation')}\n\n📱 {sans_bold('Account')} : {mono(_phone_label(acct))}",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup(kb),
        )
        return
    kb = [[InlineKeyboardButton(f"🗑️ Logout #{a['slot']+1} — {_phone_label(a)}", callback_data=f"logout_acc_{a['slot']}")] for a in hosted]
    kb.append([InlineKeyboardButton("❌ Cancel", callback_data="cancel_action")])
    await update.message.reply_text(f"🗑️ {bold_serif('Kaunsa Account Logout Karna Hai?')}", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(kb))

async def _do_logout(uid, slot):
    runner.stop_userbot(uid, slot)
    db.remove_account(uid, slot)
    shutil.rmtree(f"data/sessions/{uid}/{slot}", ignore_errors=True)
    try:
        os.remove(get_session_path(f"u{uid}_s{slot}") + ".session")
    except OSError:
        pass

async def cmd_support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update): return
    await update.message.reply_text(f"{TOP}\n║  📞  {double_struck('Support Center')}  📞  ║\n{BOT}\n\n👤 {sans_bold('Admin')}: {SUPPORT_USERNAME}", parse_mode=ParseMode.MARKDOWN)

async def cmd_supportraid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await check_blocked(update) or not await premium_only(update): return
    target = " ".join(context.args) if context.args else None
    if not target:
        await update.message.reply_text(f"📌 {sans_bold('Usage')}: {mono('/supportraid @username')}", parse_mode=ParseMode.MARKDOWN)
        return
    await update.message.reply_text(f"{TOP}\n║  ⚔️  {bold_serif('Support Raid Launched')}  ⚔️  ║\n{BOT}\n\n🎯 {sans_bold('Target')}: {mono(target)}", parse_mode=ParseMode.MARKDOWN)

async def cmd_restartall(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    msg = await update.message.reply_text(f"🔄 {sans_bold('Restarting All Userbots')}...")
    count = 0
    for uid_str in db.get_all_users():
        uid = int(uid_str)
        if db.is_blocked(uid): continue
        for acct in db.get_accounts(uid):
            if acct.get("hosted") and acct.get("session_string"):
                if runner.restart_userbot(uid, acct["slot"], str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct["session_string"], uid_str):
                    count += 1
    await msg.edit_text(f"✅ {double_struck('Restart Complete')}: {mono(str(count))} {script('userbots')}", parse_mode=ParseMode.MARKDOWN)

async def cmd_refresh(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    await update.message.reply_text(
        f"🔁 {bold_serif('Bot State Refreshed')}\n\n🟢 {sans_bold('Running')}: {mono(str(runner.running_count()))} | 📦 {sans_bold('Total')}: {mono(str(db.hosted_count()))} | 🕒 {mono(uptime_str())}",
        parse_mode=ParseMode.MARKDOWN,
    )

async def cmd_sudolist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    args = context.args
    if args and args[0] == "add" and len(args) > 1 and args[1].isdigit():
        db.add_sudo(int(args[1]))
        await update.message.reply_text(f"✅ {mono(args[1])} {script('added to Sudo Users.')}", parse_mode=ParseMode.MARKDOWN)
        return
    if args and args[0] == "del" and len(args) > 1 and args[1].isdigit():
        db.remove_sudo(int(args[1]))
        await update.message.reply_text(f"✅ {mono(args[1])} {script('removed from Sudo Users.')}", parse_mode=ParseMode.MARKDOWN)
        return
    sudos = db.get_sudo_users()
    lines = "\n".join(f"  👑 {mono(str(u))}" for u in sudos) if sudos else "  None"
    await update.message.reply_text(f"{TOP}\n║  👑  {double_struck('Sudo Users')} ({len(sudos)})  👑  ║\n{BOT}\n\n{lines}", parse_mode=ParseMode.MARKDOWN)

async def cmd_setdp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    if not update.message.reply_to_message or not update.message.reply_to_message.photo:
        await update.message.reply_text(f"📸 {script('Kisi photo ko reply karo.')}")
        return
    file = await context.bot.get_file(update.message.reply_to_message.photo[-1].file_id)
    data = await file.download_as_bytearray()
    from io import BytesIO
    try:
        await context.bot.set_my_profile_photo(BytesIO(bytes(data)))
        await update.message.reply_text(f"✅ {bold_serif('Display Photo Updated')}!")
    except Exception as e:
        await update.message.reply_text(f"❌ {sans_bold('Failed')}: {mono(str(e)[:80])}", parse_mode=ParseMode.MARKDOWN)

async def cmd_block(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text(f"📌 {sans_bold('Usage')}: {mono('/block <user_id>')}", parse_mode=ParseMode.MARKDOWN)
        return
    target = int(context.args[0])
    if target == OWNER_ID:
        await update.message.reply_text(f"❌ {italic_serif('Owner ko block nahi kar sakte.')}")
        return
    db.block_user(target)
    runner.stop_all_for_user(target)
    await update.message.reply_text(f"🚫 {bold_serif('User Blocked')}: {mono(str(target))}", parse_mode=ParseMode.MARKDOWN)

async def cmd_unblock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text(f"📌 {sans_bold('Usage')}: {mono('/unblock <user_id>')}", parse_mode=ParseMode.MARKDOWN)
        return
    db.unblock_user(int(context.args[0]))
    await update.message.reply_text(f"✅ {bold_serif('User Unblocked')}: {mono(context.args[0])}", parse_mode=ParseMode.MARKDOWN)

async def cmd_blockeduser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    blocked = db.get_blocked()
    if not blocked:
        await update.message.reply_text(f"✅ {script('No blocked users.')}")
        return
    await update.message.reply_text(f"{TOP}\n║  🚫  {double_struck('Blocked Users')} ({len(blocked)})  🚫  ║\n{BOT}\n\n" + "\n".join(f"  🚫 {mono(str(u))}" for u in blocked), parse_mode=ParseMode.MARKDOWN)

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    hosted = db.hosted_count()
    running = runner.running_count()
    await update.message.reply_text(
        f"{TOP}\n║  📊  {double_struck('Bot Statistics')}  📊  ║\n{BOT}\n\n"
        f"👥 {sans_bold('Total Users')}    : {double_struck(str(db.user_count()))}\n"
        f"🚀 {sans_bold('Hosted Accounts')}: {double_struck(str(hosted))}\n"
        f"🟢 {sans_bold('Running')}        : {double_struck(str(running))}\n"
        f"🔴 {sans_bold('Stopped')}        : {double_struck(str(hosted - running))}\n"
        f"🚫 {sans_bold('Blocked')}        : {double_struck(str(len(db.get_blocked())))}\n"
        f"👑 {sans_bold('Sudo Users')}     : {double_struck(str(len(db.get_sudo_users())))}\n"
        f"{DIV}\n🕒 {sans_bold('Bot Uptime')} : {mono(uptime_str())}",
        parse_mode=ParseMode.MARKDOWN,
    )

async def cmd_secretfunction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await owner_only(update): return
    await update.message.reply_text(
        f"{TOP}\n║  🔐  {bold_serif('Secret Commands')}  🔐  ║\n{BOT}\n\n"
        f"🔺 {mono('/setapi')} | {mono('/apistatus')}\n"
        f"🔺 {mono('/sudolist add/del <uid>')} | {mono('/block <uid>')} | {mono('/unblock <uid>')}\n"
        f"🔺 {mono('/restartall')} | {mono('/refresh')} | {mono('/stats')} | {mono('/setdp')}\n"
        f"🔺 {mono('/blockeduser')} | {mono('/broadcast')} | {mono('/setwelcomevideo')} | {mono('/removewelcomevideo')}",
        parse_mode=ParseMode.MARKDOWN,
    )

async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    uid = update.effective_user.id
    data = query.data

    if data == "cancel_action":
        await query.message.edit_text(f"🚫 {italic_serif('Cancelled.')}")
        return
    if data == "api_settings":
        if not is_owner(uid): return
        kb = [[InlineKeyboardButton("📡 API Status", callback_data="api_status"), InlineKeyboardButton("❌ Close", callback_data="cancel_action")]]
        await query.message.reply_text(f"{_api_banner()}\n\n{script('Use /setapi to change credentials.')}", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(kb))
        return
    if data == "api_status":
        if not is_owner(uid): return
        await query.message.reply_text(f"{_api_banner()}\n💾 {mono('data/api_config.json')}", parse_mode=ParseMode.MARKDOWN)
        return
    if data == "broadcast_menu":
        if not is_owner(uid): return
        await query.message.reply_text(f"📢 {script('Reply to any message with')} {mono('/broadcast')}", parse_mode=ParseMode.MARKDOWN)
        return
    if data == "commands":
        await query.message.reply_text(
            f"⚡ {double_struck('SID Advance V6')} — {script('Commands')}\n{DIV}\n"
            f"📢 {mono('-null -rebel -akshu -dipesh -marco -sid -arcons -rox')}\n"
            f"💥 {mono('-spam <text>  -rr <text>  -stop')}\n"
            f"👻 {mono('-haunt -copycat -ghost -purge')}\n"
            f"🔇 {mono('-mute -unmute -muteall -unmuteall -sp -safe -unsafe')}\n"
            f"🛡️ {mono('-admin -take -kick -ban -unban -pin -unpin')}\n"
            f"🎭 {mono('-react -typing -afk -tag -forward -clone -back')}\n"
            f"📞 {mono('-save -slots -remove -join -play -vol -leave')}\n"
            f"🔹 Send {mono('-menu')} in any chat • /host",
            parse_mode=ParseMode.MARKDOWN,
        )
        return
    if data == "status":
        hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
        if not hosted:
            await query.message.reply_text(f"❌ {bold_serif('No Userbot Hosted')}\n\n{script('Use /host to deploy.')}", parse_mode=ParseMode.MARKDOWN)
            return
        lines = [
            f"{'🟢' if runner.is_running(uid, a['slot']) else '🔴'} {sans_bold('Acc #' + str(a['slot']+1))} — {mono(_phone_label(a))} ({runner.get_uptime(uid, a['slot']) if runner.is_running(uid, a['slot']) else 'stopped'})"
            for a in hosted
        ]
        await query.message.reply_text(f"{TOP}\n║  📊  {double_struck('Userbot Status')}  📊  ║\n{BOT}\n\n" + "\n".join(lines), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_logout":
        hosted = [a for a in db.get_accounts(uid) if a.get("hosted")]
        if not hosted:
            await query.message.reply_text(f"❌ {italic_serif('Koi active userbot nahi hai.')}")
            return
        kb = [[InlineKeyboardButton(f"🗑️ Logout #{a['slot']+1} — {_phone_label(a)}", callback_data=f"logout_acc_{a['slot']}")] for a in hosted]
        kb.append([InlineKeyboardButton("❌ Cancel", callback_data="cancel_action")])
        await query.message.reply_text(f"🗑️ {bold_serif('Select Account to Logout')}", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(kb))
        return
    if data == "support":
        await query.message.reply_text(f"📞 {sans_bold('Bot Owner')}: {SUPPORT_USERNAME}", parse_mode=ParseMode.MARKDOWN)
        return
    if data == "help":
        await query.message.reply_text(
            f"📖 {bold_serif('QUICK GUIDE')}\n\n"
            f"1️⃣ /host {script('bhejo aur apna number (+91XXXXXXXXXX) daalo')}\n"
            f"2️⃣ {script('OTP spaces ke saath bhejo')} ({mono('1 2 3 4 5')})\n"
            f"3️⃣ {script('2FA password ho toh enter karo')}\n"
            f"4️⃣ {script('Login hote hi userbot start ho jayega — kisi bhi chat mein')} {mono('-menu')} {script('bhejo!')}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return
    if data.startswith("restart_acc_"):
        slot = int(data.split("_")[-1])
        acct = db.get_account(uid, slot)
        if not acct: return
        msg = await query.message.reply_text(f"🔄 {sans_bold('Restarting Account')} #{slot+1}...")
        ok = runner.restart_userbot(uid, slot, str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct.get("session_string", ""), str(uid))
        await msg.edit_text(f"✅ {double_struck('Account #' + str(slot+1) + ' Restarted')}! Test with {mono('-menu')}" if ok else f"❌ {bold_serif('Restart Failed')}", parse_mode=ParseMode.MARKDOWN)
        return
    if data.startswith("start_acc_"):
        slot = int(data.split("_")[-1])
        acct = db.get_account(uid, slot)
        if not acct: return
        msg = await query.message.reply_text(f"▶️ {sans_bold('Starting Account')} #{slot+1}...")
        ok = runner.start_userbot(uid, slot, str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct.get("session_string", ""), str(uid))
        await msg.edit_text(f"✅ {double_struck('Account #' + str(slot+1) + ' Started')}! Test with {mono('-menu')}" if ok else f"❌ {bold_serif('Start Failed')}", parse_mode=ParseMode.MARKDOWN)
        return
    if data.startswith("logout_acc_"):
        slot = int(data.split("_")[-1])
        acct = db.get_account(uid, slot)
        if not acct: return
        kb = [[InlineKeyboardButton("✅ Haan, Logout Karo", callback_data=f"confirm_logout_{slot}"), InlineKeyboardButton("❌ Cancel", callback_data="cancel_action")]]
        await query.message.reply_text(f"⚠️ {bold_serif('Logout Confirmation')}\n\n📱 {sans_bold('Account')} #{slot+1}: {mono(_phone_label(acct))}", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup(kb))
        return
    if data.startswith("confirm_logout_"):
        slot = int(data.split("_")[-1])
        acct = db.get_account(uid, slot)
        phone = _phone_label(acct) if acct else f"#{slot+1}"
        await _do_logout(uid, slot)
        await query.message.edit_text(f"👋 {bold_serif('Logged Out')}: {mono(phone)}\n\n🚀 Re-deploy anytime: /host", parse_mode=ParseMode.MARKDOWN)
        return
    if data == "add_acc":
        await query.message.reply_text(f"🚀 {script('Send')} /host {script('to start the login flow.')}", parse_mode=ParseMode.MARKDOWN)

async def auto_health_check(context: ContextTypes.DEFAULT_TYPE):
    for uid_str in db.get_all_users():
        uid = int(uid_str)
        if db.is_blocked(uid): continue
        for acct in db.get_accounts(uid):
            if acct.get("hosted") and acct.get("session_string") and not runner.is_running(uid, acct["slot"]):
                runner.start_userbot(uid, acct["slot"], str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct["session_string"], uid_str)

async def post_init(application: Application):
    _load_api_profile()
    await application.bot.set_my_commands([
        BotCommand("start", "Grand Welcome"),
        BotCommand("help", "All Commands"),
        BotCommand("commands", "Userbot Features"),
        BotCommand("host", "Add & Deploy Account"),
        BotCommand("myaccounts", "Manage All Accounts"),
        BotCommand("status", "Check Userbot Status"),
        BotCommand("restart", "Restart Userbot"),
        BotCommand("logout", "Logout an Account"),
        BotCommand("support", "Get Support"),
        BotCommand("supportraid", "Pro Raid (Premium)"),
        BotCommand("restartall", "Restart All (Owner)"),
        BotCommand("refresh", "Refresh State (Owner)"),
        BotCommand("sudolist", "Sudo Users (Owner)"),
        BotCommand("setdp", "Set Display Photo (Owner)"),
        BotCommand("block", "Block User (Owner)"),
        BotCommand("unblock", "Unblock User (Owner)"),
        BotCommand("blockeduser", "Blocked List (Owner)"),
        BotCommand("stats", "Bot Statistics (Owner)"),
        BotCommand("secretfunction", "Secret Commands (Owner)"),
        BotCommand("setwelcomevideo", "Set Welcome Video (Owner)"),
        BotCommand("removewelcomevideo", "Remove Welcome Video (Owner)"),
        BotCommand("broadcast", "Broadcast Message (Owner)"),
        BotCommand("setapi", "Set Telegram API (Owner)"),
        BotCommand("apistatus", "Show API Status (Owner)"),
    ])
    count = 0
    for uid_str in db.get_all_users():
        uid = int(uid_str)
        if db.is_blocked(uid): continue
        for acct in db.get_accounts(uid):
            if acct.get("hosted") and acct.get("session_string"):
                if runner.start_userbot(uid, acct["slot"], str(TELEGRAM_API_ID), TELEGRAM_API_HASH, acct["session_string"], uid_str):
                    count += 1
    logger.info(f"[STARTUP] Auto-started {count} userbots.")

def main():
    if not BOT_TOKEN: raise ValueError("BOT_TOKEN not set!")
    if not OWNER_ID:  raise ValueError("OWNER_ID not set!")

    _sync_userbot_globals()
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()

    host_conv = ConversationHandler(
        entry_points=[
            CommandHandler("host", cmd_host_start),
            CallbackQueryHandler(cmd_host_start, pattern="^host$"),
        ],
        states={
            ASK_PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, host_got_phone)],
            ASK_CODE:  [MessageHandler(filters.TEXT & ~filters.COMMAND, host_got_code)],
            ASK_2FA:   [MessageHandler(filters.TEXT & ~filters.COMMAND, host_got_2fa)],
        },
        fallbacks=[CommandHandler("cancel", host_cancel)],
        allow_reentry=True,
    )

    api_conv = ConversationHandler(
        entry_points=[CommandHandler("setapi", cmd_setapi_start)],
        states={
            API_SET_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, cmd_setapi_id)],
            API_SET_HASH: [MessageHandler(filters.TEXT & ~filters.COMMAND, cmd_setapi_hash)],
        },
        fallbacks=[CommandHandler("cancel", cmd_api_cancel)],
        allow_reentry=True,
    )

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("commands", cmd_commands))
    app.add_handler(host_conv)
    app.add_handler(CommandHandler("myaccounts", cmd_myaccounts))
    app.add_handler(CommandHandler("status", cmd_status))
    app.add_handler(CommandHandler("restart", cmd_restart))
    app.add_handler(CommandHandler("logout", cmd_logout))
    app.add_handler(CommandHandler("support", cmd_support))
    app.add_handler(CommandHandler("supportraid", cmd_supportraid))
    app.add_handler(CommandHandler("restartall", cmd_restartall))
    app.add_handler(CommandHandler("refresh", cmd_refresh))
    app.add_handler(CommandHandler("sudolist", cmd_sudolist))
    app.add_handler(CommandHandler("setdp", cmd_setdp))
    app.add_handler(CommandHandler("block", cmd_block))
    app.add_handler(CommandHandler("unblock", cmd_unblock))
    app.add_handler(CommandHandler("blockeduser", cmd_blockeduser))
    app.add_handler(CommandHandler("stats", cmd_stats))
    app.add_handler(CommandHandler("secretfunction", cmd_secretfunction))
    app.add_handler(CommandHandler("setwelcomevideo", cmd_setwelcomevideo))
    app.add_handler(CommandHandler("removewelcomevideo", cmd_removewelcomevideo))
    app.add_handler(api_conv)
    app.add_handler(CommandHandler("apistatus", cmd_apistatus))
    app.add_handler(CommandHandler("broadcast", cmd_broadcast))
    app.add_handler(CallbackQueryHandler(callback_handler))

    if app.job_queue:
        app.job_queue.run_repeating(auto_health_check, interval=300, first=60)

    logger.info("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    logger.info("🤖  SID Premium Hoster Bot STARTED!")
    logger.info(f"👑  Owner ID: {OWNER_ID}")
    logger.info("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    start_web_api()
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
