import aiosqlite

DB_PATH = "bot.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        # Antinuke
        await db.execute("""CREATE TABLE IF NOT EXISTS antinuke (
            guild_id INTEGER PRIMARY KEY,
            enabled INTEGER DEFAULT 0,
            whitelist TEXT DEFAULT ''
        )""")
        # Automod
        await db.execute("""CREATE TABLE IF NOT EXISTS automod (
            guild_id INTEGER PRIMARY KEY,
            antilink INTEGER DEFAULT 0,
            antispam INTEGER DEFAULT 0,
            antiinvite INTEGER DEFAULT 0
        )""")
        # Autoresponder
        await db.execute("""CREATE TABLE IF NOT EXISTS autoresponder (
            guild_id INTEGER,
            trigger TEXT,
            response TEXT,
            PRIMARY KEY(guild_id, trigger)
        )""")
        # Welcomer
        await db.execute("""CREATE TABLE IF NOT EXISTS welcomer (
            guild_id INTEGER PRIMARY KEY,
            channel_id INTEGER,
            message TEXT
        )""")
        # Leveling
        await db.execute("""CREATE TABLE IF NOT EXISTS levels (
            guild_id INTEGER,
            user_id INTEGER,
            xp INTEGER DEFAULT 0,
            level INTEGER DEFAULT 0,
            PRIMARY KEY(guild_id, user_id)
        )""")
        # Tickets
        await db.execute("""CREATE TABLE IF NOT EXISTS tickets (
            guild_id INTEGER PRIMARY KEY,
            category_id INTEGER,
            support_role_id INTEGER
        )""")
        # VoiceMaster
        await db.execute("""CREATE TABLE IF NOT EXISTS voicemaster (
            guild_id INTEGER PRIMARY KEY,
            join_channel_id INTEGER,
            category_id INTEGER
        )""")
        # Reaction Roles
        await db.execute("""CREATE TABLE IF NOT EXISTS reactionroles (
            message_id INTEGER,
            emoji TEXT,
            role_id INTEGER,
            PRIMARY KEY(message_id, emoji)
        )""")
        # Logging
        await db.execute("""CREATE TABLE IF NOT EXISTS logging (
            guild_id INTEGER PRIMARY KEY,
            channel_id INTEGER
        )""")
        await db.commit()