"""
Small helper for clean Components V2 messages (containers instead of embeds).
"""

from __future__ import annotations

import discord

import config


def card(
    title: str,
    body: str,
    *,
    footer: str | None = None,
    buttons: list[tuple[str, str]] | None = None,
    thumbnail: str | None = None,
) -> discord.ui.LayoutView:
    """Build a simple container message.

    title     – heading at the top
    body      – main text (markdown works)
    footer    – small grey text at the bottom
    buttons   – list of (label, url) link buttons
    thumbnail – image URL shown next to the text
    """
    view = discord.ui.LayoutView(timeout=None)

    header = discord.ui.TextDisplay(f"## {title}")
    content = discord.ui.TextDisplay(body)

    container = discord.ui.Container(accent_colour=discord.Colour(config.ACCENT_COLOR))

    if thumbnail:
        container.add_item(
            discord.ui.Section(header, content, accessory=discord.ui.Thumbnail(thumbnail))
        )
    else:
        container.add_item(header)
        container.add_item(discord.ui.Separator())
        container.add_item(content)

    if footer:
        container.add_item(discord.ui.Separator())
        container.add_item(discord.ui.TextDisplay(f"-# {footer}"))

    if buttons:
        row = discord.ui.ActionRow()
        for label, url in buttons[:5]:
            row.add_item(discord.ui.Button(label=label, url=url))
        container.add_item(row)

    view.add_item(container)
    return view
