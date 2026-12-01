import discord
from discord.ext import commands

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────
BOT_TOKEN = "MTU2NzYzOTY0OTQ5NTgxMDA3OA.GLz8X_.kk3NMYNmmsVFB4-MpP7opikk0axCNnEtiF-Jk0"

BANNER_URL = (
    "https://cdn.discordapp.com/attachments/1533821938206638192/"
    "1576934761342173277/1796040910322-thdu.png"
    "?ex=6b0eba71&is=6b0d68f1&hm=20697e2cd12bcdef904312a537f41c27442ac7c586058149260a0fbd8e6b3c7c"
)

# ─────────────────────────────────────────────
#  BOT SETUP
# ─────────────────────────────────────────────
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# ─────────────────────────────────────────────
#  STORED CONFIG  (set via !con)
# ─────────────────────────────────────────────
panel_config: dict = {
    "panel_channel_id": None,
    "guild_id": None,
}


# ─────────────────────────────────────────────
#  BUTTON RESPONSES  (ephemeral — only sender sees)
# ─────────────────────────────────────────────
HOW_TO_JOIN_TEXT = """**Follow these steps to register your team:**

➤ **Team Name:** Write your team name.
➤ **Player Tags:** Tag all 4 players.
➤ **Drop Location:** Select and mention your drop.

Make sure all details are correct before submitting!

— **FTT ESPORTS**"""

WHY_PLAY_TEXT = (
    "𝗪𝗘'𝗩𝗘 𝗕𝗨𝗜𝗟𝗧 𝗢𝗡𝗘 𝗢𝗙 𝗧𝗛𝗘 𝗧𝗢𝗨𝗚𝗛𝗘𝗦𝗧 𝗟𝗢𝗕𝗕𝗜𝗘𝗦 𝗜𝗡 𝗧𝗛𝗘 𝗖𝗢𝗠𝗠𝗨𝗡𝗜𝗧𝗬, "
    "𝗪𝗛𝗘𝗥𝗘 𝗘𝗩𝗘𝗥𝗬 𝗠𝗔𝗧𝗖𝗛 𝗜𝗦 𝗖𝗢𝗠𝗣𝗘𝗧𝗜𝗧𝗜𝗩𝗘 𝗔𝗡𝗗 𝗘𝗩𝗘𝗥𝗬 𝗧𝗘𝗔𝗠 𝗙𝗜𝗚𝗛𝗧𝗦 𝗙𝗢𝗥 𝗧𝗛𝗘𝗜𝗥 𝗣𝗟𝗔𝗖𝗘."
)

SCHEDULE_TEXT = (
    "𝗦𝗖𝗥𝗜𝗠 𝗦𝗖𝗛𝗘𝗗𝗨𝗟𝗘 & 𝗧𝗜𝗠𝗜𝗡𝗚𝗦\n\n"
    "𝗦𝗣𝗘𝗖𝗜𝗔𝗟 𝗦𝗖𝗥𝗜𝗠𝗦: 𝟭–𝟯 𝗣𝗠 & 𝟯–𝟱 𝗣𝗠 | 𝗠𝗢𝗡𝗗𝗔𝗬 𝗧𝗢 𝗪𝗘𝗗𝗡𝗘𝗦𝗗𝗔𝗬 𝗢𝗡𝗟𝗬\n"
    "𝗦𝗨𝗣𝗥𝗘𝗠𝗘 𝗦𝗖𝗥𝗜𝗠𝗦: 𝟳–𝟵 𝗣𝗠 & 𝟵–𝟭𝟭 𝗣𝗠 | 𝗠𝗢𝗡𝗗𝗔𝗬 𝗧𝗢 𝗪𝗘𝗗𝗡𝗘𝗦𝗗𝗔𝗬 𝗢𝗡𝗟𝗬\n"
    "𝗣𝗥𝗢 𝗦𝗖𝗥𝗜𝗠𝗦: 𝟳–𝟭𝟭 𝗣𝗠 | 𝗧𝗛𝗨𝗥𝗦𝗗𝗔𝗬 𝗧𝗢 𝗦𝗔𝗧𝗨𝗥𝗗𝗔𝗬 𝗢𝗡𝗟𝗬"
)

ROADMAP_TEXT = (
    "𝗦𝗣𝗘𝗖𝗜𝗔𝗟 𝗦𝗖𝗥𝗜𝗠𝗦: 𝗧𝗢𝗣 𝟮 𝗧𝗘𝗔𝗠𝗦 𝗙𝗥𝗢𝗠 𝗘𝗔𝗖𝗛 𝗦𝗘𝗧 𝗘𝗔𝗥𝗡 𝗔 𝗦𝗟𝗢𝗧 𝗜𝗡 𝗦𝗨𝗣𝗥𝗘𝗠𝗘 𝗦𝗖𝗥𝗜𝗠𝗦!\n\n"
    "𝗦𝗨𝗣𝗥𝗘𝗠𝗘 𝗦𝗖𝗥𝗜𝗠𝗦: 𝗧𝗛𝗘 𝗧𝗢𝗣 𝟭 𝗧𝗘𝗔𝗠 𝗙𝗥𝗢𝗠 𝗘𝗔𝗖𝗛 𝗦𝗘𝗧 𝗘𝗔𝗥𝗡𝗦 𝗔 𝗦𝗟𝗢𝗧 𝗜𝗡 𝗣𝗥𝗢 𝗦𝗖𝗥𝗜𝗠𝗦!\n\n"
    "𝗣𝗥𝗢 𝗦𝗖𝗥𝗜𝗠𝗦: 𝗢𝗨𝗥 𝗕𝗘𝗦𝗧 𝗟𝗢𝗕𝗕𝗬, 𝗪𝗛𝗘𝗥𝗘 𝗧𝗛𝗘 𝗧𝗢𝗣 𝗧𝗘𝗔𝗠𝗦 𝗖𝗢𝗠𝗣𝗘𝗧𝗘! "
    "𝗧𝗘𝗔𝗠𝗦 𝗠𝗔𝗬 𝗔𝗟𝗦𝗢 𝗘𝗔𝗥𝗡 𝗜𝗡𝗩𝗜𝗧𝗘𝗗 𝗦𝗟𝗢𝗧𝗦 𝗔𝗦 𝗔 𝗣𝗘𝗥𝗞 𝗙𝗢𝗥 𝗧𝗛𝗘𝗜𝗥 𝗣𝗘𝗥𝗙𝗢𝗥𝗠𝗔𝗡𝗖𝗘!"
)

POINTS_TEXT = (
    "𝗕𝗚𝗜𝗦 𝗣𝗢𝗜𝗡𝗧 𝗦𝗬𝗦𝗧𝗘𝗠\n\n"
    "𝟭𝗦𝗧 – 𝟭𝟬 𝗣𝗧𝗦\n"
    "𝟮𝗡𝗗 – 𝟲 𝗣𝗧𝗦\n"
    "𝟯𝗥𝗗 – 𝟱 𝗣𝗧𝗦\n"
    "𝟰𝗧𝗛 – 𝟰 𝗣𝗧𝗦\n"
    "𝟱𝗧𝗛 – 𝟯 𝗣𝗧𝗦\n"
    "𝟲𝗧𝗛 – 𝟮 𝗣𝗧𝗦\n"
    "𝟳𝗧𝗛–𝟴𝗧𝗛 – 𝟭 𝗣𝗧\n"
    "𝟵𝗧𝗛–𝟭𝟲𝗧𝗛 – 𝟬 𝗣𝗧𝗦\n\n"
    "𝗘𝗔𝗖𝗛 𝗞𝗜𝗟𝗟 – 𝟭 𝗣𝗧"
)


# ─────────────────────────────────────────────
#  HELPER: build the panel embed
# ─────────────────────────────────────────────
def build_panel_embed() -> discord.Embed:
    embed = discord.Embed(color=0xFFD700)
    embed.set_image(url=BANNER_URL)
    return embed


# ─────────────────────────────────────────────
#  PERSISTENT VIEW  (survives bot restart)
# ─────────────────────────────────────────────
class RoadmapView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="🧑💻 How To Join",
        style=discord.ButtonStyle.secondary,
        custom_id="btn_how_to_join",
    )
    async def how_to_join(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(HOW_TO_JOIN_TEXT, ephemeral=True)

    @discord.ui.button(
        label="👻 Why Should Play?",
        style=discord.ButtonStyle.secondary,
        custom_id="btn_why_play",
    )
    async def why_play(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(WHY_PLAY_TEXT, ephemeral=True)

    @discord.ui.button(
        label="📋 Schedule",
        style=discord.ButtonStyle.secondary,
        custom_id="btn_schedule",
    )
    async def schedule(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(SCHEDULE_TEXT, ephemeral=True)

    @discord.ui.button(
        label="🏆 Roadmap",
        style=discord.ButtonStyle.secondary,
        custom_id="btn_roadmap",
    )
    async def roadmap(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(ROADMAP_TEXT, ephemeral=True)

    @discord.ui.button(
        label="🏅 Point System",
        style=discord.ButtonStyle.secondary,
        custom_id="btn_points",
    )
    async def points(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(POINTS_TEXT, ephemeral=True)


# ─────────────────────────────────────────────
#  CONFIGURE MODAL
# ─────────────────────────────────────────────
class ConfigModal(discord.ui.Modal, title="FTT Panel Config"):
    channel_id = discord.ui.TextInput(
        label="Panel Channel ID",
        placeholder="Paste the channel ID where panel will be posted",
        required=True,
        max_length=25,
    )

    def __init__(self, guild: discord.Guild):
        super().__init__()
        self.guild = guild

    async def on_submit(self, interaction: discord.Interaction):
        raw = self.channel_id.value.strip()
        if not raw.isdigit():
            await interaction.response.send_message(
                "❌ Invalid channel ID — numbers only.", ephemeral=True
            )
            return

        channel = self.guild.get_channel(int(raw))
        if channel is None:
            await interaction.response.send_message(
                "❌ Channel not found in this server.", ephemeral=True
            )
            return

        panel_config["panel_channel_id"] = int(raw)
        await interaction.response.send_message(
            f"✅ Panel channel set to {channel.mention}.\nUse `!panel` or the **Post Panel** button to send the roadmap panel.",
            ephemeral=True,
        )


# ─────────────────────────────────────────────
#  CONTROL PANEL VIEW  (shown after !con, sent in DM)
# ─────────────────────────────────────────────
class AdminPanelView(discord.ui.View):
    def __init__(self, guild: discord.Guild):
        super().__init__(timeout=300)
        self.guild = guild

    @discord.ui.button(label="⚙️ Set Panel Channel", style=discord.ButtonStyle.blurple)
    async def set_channel(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ConfigModal(self.guild))

    @discord.ui.button(label="📤 Post Panel", style=discord.ButtonStyle.green)
    async def post_panel(self, interaction: discord.Interaction, button: discord.ui.Button):
        ch_id = panel_config.get("panel_channel_id")
        if ch_id is None:
            await interaction.response.send_message(
                "❌ No panel channel set. Use **Set Panel Channel** first.", ephemeral=True
            )
            return

        channel = self.guild.get_channel(ch_id)
        if channel is None:
            await interaction.response.send_message(
                "❌ Stored channel not found. Re-configure.", ephemeral=True
            )
            return

        await interaction.response.defer(ephemeral=True)
        try:
            await channel.send(embed=build_panel_embed(), view=RoadmapView())
        except discord.Forbidden:
            await interaction.followup.send(
                f"❌ I can't send messages in {channel.mention}.", ephemeral=True
            )
            return
        await interaction.followup.send(f"✅ Panel posted in {channel.mention}.", ephemeral=True)

    @discord.ui.button(label="🗑️ Delete Last Panel", style=discord.ButtonStyle.red)
    async def delete_panel(self, interaction: discord.Interaction, button: discord.ui.Button):
        ch_id = panel_config.get("panel_channel_id")
        if ch_id is None:
            await interaction.response.send_message("❌ No panel channel configured.", ephemeral=True)
            return

        channel = self.guild.get_channel(ch_id)
        if channel is None:
            await interaction.response.send_message("❌ Channel not found.", ephemeral=True)
            return

        await interaction.response.defer(ephemeral=True)
        deleted = False
        async for msg in channel.history(limit=50):
            if msg.author == bot.user and msg.embeds:
                await msg.delete()
                deleted = True
                break

        if deleted:
            await interaction.followup.send("✅ Last panel message deleted.", ephemeral=True)
        else:
            await interaction.followup.send("❌ No panel message found in that channel.", ephemeral=True)


# ─────────────────────────────────────────────
#  COMMANDS
# ─────────────────────────────────────────────
@bot.command(name="con")
async def admin_console(ctx: commands.Context):
    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.NotFound):
        pass

    if ctx.guild is None:
        await ctx.send("❌ Use this command inside a server.")
        return

    # remember the server so the DM panel can find channels
    panel_config["guild_id"] = ctx.guild.id

    embed = discord.Embed(
        title="🛠️ FTT Control Panel",
        description=(
            "**Controls for the FTT Esports Roadmap Panel.**\n\n"
            "• **Set Panel Channel** — configure which channel receives the panel\n"
            "• **Post Panel** — send the roadmap embed with all buttons\n"
            "• **Delete Last Panel** — remove the last posted panel from the channel\n\n"
            "Tip: you can also use `!panel` or `!panel #channel` directly in the server."
        ),
        color=0xFFD700,
    )
    embed.set_footer(text=f"Opened by {ctx.author.display_name}")

    try:
        await ctx.author.send(embed=embed, view=AdminPanelView(ctx.guild))
    except discord.Forbidden:
        await ctx.send(
            "❌ I couldn't DM you. Enable DMs from server members and try again.",
            delete_after=8,
        )


@bot.command(name="panel")
async def post_panel_cmd(ctx: commands.Context, channel: discord.TextChannel = None):
    """
    !panel            -> posts in the channel set via !con, else the current channel
    !panel #channel   -> posts in the mentioned channel
    """
    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.NotFound):
        pass

    if ctx.guild is None:
        await ctx.send("❌ Use this command inside a server.")
        return

    # target priority: mentioned channel > configured channel > current channel
    target = channel
    if target is None and panel_config.get("panel_channel_id"):
        target = ctx.guild.get_channel(panel_config["panel_channel_id"])
    if target is None:
        target = ctx.channel

    try:
        await target.send(embed=build_panel_embed(), view=RoadmapView())
    except discord.Forbidden:
        await ctx.send(f"❌ I can't send messages in {target.mention}.", delete_after=5)
        return

    await ctx.send(f"✅ Panel posted in {target.mention}.", delete_after=5)


# ─────────────────────────────────────────────
#  STARTUP
# ─────────────────────────────────────────────
@bot.event
async def on_ready():
    bot.add_view(RoadmapView())  # re-register persistent view on restart
    print(f"[FTT BOT] Logged in as {bot.user} (ID: {bot.user.id})")
    print("[FTT BOT] Ready. Use !con for the control panel or !panel to post the roadmap.")


# ─────────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────────
bot.run(BOT_TOKEN)
