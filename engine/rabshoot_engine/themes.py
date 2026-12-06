"""Email templates: one shared layout (templates/report.html.j2), styled by the theme picked per report."""

from datetime import date

TEMPLATE_IDS = ("classic", "modern", "focus", "blank", "bold", "amber", "purple", "navy")

_CLASSIC = {
    "logo": True,
    "page_bg": "#EEF0F5", "text": "#1F2330", "strong": "#0A0B10", "muted": "#6B7385",
    "header_bg": "#0A0B10", "header_title": "#FFFFFF", "header_sub": "#9AA3B2",
    "bar": "background:#2F7BFF;background-image:linear-gradient(90deg,#2F7BFF,#8B5CF6);",
    "bar_height": 4,
    # stats: "cards" | "solid" | "table" | "none"
    "stats": "cards", "stat_colors": ("#2F7BFF", "#10B981", "#7C3AED", "#F59E0B"),
    "stat_bg": "#F5F7FB",
    # heading: "bar" | "band" | "rule"
    "heading": "bar", "heading_colors": ("#2F7BFF", "#7C3AED", "#10B981", "#F59E0B"),
    "link": "#1F5FD6", "link_decoration": "none",
    "gitlab_badge": "background:#FCE9E1;color:#C2410C;",
    "github_badge": "background:#E8ECF3;color:#24292F;",
    "major_badge": "background:#FFF4E5;color:#B45309;",
    "code_bg": "#F0F2F7", "added": "#10B981", "removed": "#DC2626", "error": "#DC2626",
    "reply_line": "#D5D9E3",
    "footer": "background:#F5F7FB;border-top:1px solid #E4E7EE;color:#8A92A6;",
    "brand": "#2F7BFF",
    # layout: header "left" | "center"; heading "bar" | "band" | "rule" | "center" | "plain"
    "header": "left", "title_size": 21, "title_weight": 700, "header_pad": "22px 28px", "logo_bg": "",
    "stats_band": "", "stats_pad": "22px 28px 8px", "stat_text": "#FFFFFF", "stat_radius": 12,
    "radius": 12, "card_border": "", "page_pad": "24px 12px",
    "footer_align": "left", "footer_italic": False,
}

_MODERN = {
    **_CLASSIC,
    "page_bg": "#F5F3FF", "strong": "#1E1B4B",
    "header_bg": "#EEF2FF", "header_title": "#1E1B4B", "header_sub": "#4F46E5",
    "bar": "background:#6366F1;background-image:linear-gradient(90deg,#6366F1,#EC4899);",
    "bar_height": 6,
    "stats": "solid", "stat_colors": ("#4F46E5", "#0F766E", "#BE185D", "#C2410C"),
    "heading": "band", "heading_colors": ("#4F46E5", "#BE185D", "#0F766E", "#C2410C"),
    "stat_bg": "#F5F3FF", "link": "#4F46E5", "code_bg": "#EEF2FF", "reply_line": "#C7D2FE",
    "footer": "background:#EEF2FF;border-top:1px solid #E0E7FF;color:#6B7385;",
    "brand": "#4F46E5",
}

# The classic look without the row of summary numbers.
_FOCUS = {**_CLASSIC, "stats": "none"}

# No colors and no logo: black text, thin grey lines.
_BLANK = {
    **_CLASSIC,
    "logo": False,
    "page_bg": "#FFFFFF", "text": "#111111", "strong": "#000000", "muted": "#555555",
    "header_bg": "#FFFFFF", "header_title": "#000000", "header_sub": "#555555",
    "bar": "background:#CCCCCC;", "bar_height": 1,
    "stats": "table", "stat_colors": ("#000000",) * 4, "stat_bg": "#FFFFFF",
    "heading": "rule", "heading_colors": ("#000000",) * 4,
    "link": "#000000", "link_decoration": "underline",
    "gitlab_badge": "border:1px solid #999999;color:#000000;",
    "github_badge": "border:1px solid #999999;color:#000000;",
    "major_badge": "border:1px solid #000000;color:#000000;",
    "code_bg": "#F2F2F2", "added": "#111111", "removed": "#111111", "error": "#000000",
    "reply_line": "#CCCCCC",
    "footer": "border-top:1px solid #CCCCCC;color:#555555;",
    "brand": "#000000",
}

# Big solid header, numbers on a grey band, dark footer.
_BOLD = {
    **_CLASSIC,
    "page_bg": "#F4F4F4", "header": "center", "header_bg": "#2A3FCF", "header_title": "#FFFFFF",
    "header_sub": "#DCE1FF", "title_size": 38, "title_weight": 800, "header_pad": "34px 28px 40px",
    "bar_height": 0, "logo_bg": "#FFFFFF",
    "stats": "cards", "stats_band": "#F7F7F7", "stats_pad": "24px 28px", "stat_bg": "#FFFFFF",
    "stat_colors": ("#2A3FCF",) * 4, "heading": "bar", "heading_colors": ("#2A3FCF",) * 4,
    "link": "#2A3FCF", "code_bg": "#EEF0FF", "reply_line": "#C9D0FF",
    "footer": "background:#333333;color:#C8C8C8;", "footer_align": "center", "brand": "#FFFFFF",
    "radius": 0, "page_pad": "0",
}

# Yellow header, yellow number buttons, centered section titles.
_AMBER = {
    **_CLASSIC,
    "page_bg": "#F1F1F1", "header": "center", "header_bg": "#FFC83D", "header_title": "#1A1A1A",
    "header_sub": "#4A3B00", "title_size": 26, "title_weight": 800, "header_pad": "26px 28px",
    "bar_height": 0, "logo_bg": "#FFFFFF",
    "stats": "solid", "stat_colors": ("#FFC83D",) * 4, "stat_text": "#1A1A1A", "stat_radius": 4,
    "stats_pad": "22px 28px 4px",
    "heading": "center", "heading_colors": ("#1A1A1A",) * 4, "strong": "#1A1A1A",
    "link": "#1A1A1A", "link_decoration": "underline", "code_bg": "#FFF3CF", "reply_line": "#FFE29A",
    "major_badge": "background:#FFC83D;color:#1A1A1A;",
    "footer": "background:#FFFFFF;border-top:1px solid #E5E5E5;color:#555555;", "brand": "#1A1A1A",
    "radius": 0,
}

# Deep purple banner, plain black text, the numbers as one quiet line.
_PURPLE = {
    **_CLASSIC,
    "logo": False, "page_bg": "#FFFFFF", "text": "#111111", "strong": "#111111",
    "header": "center", "header_bg": "#43187D", "header_title": "#FFFFFF", "header_sub": "#E6D8FF",
    "title_size": 30, "title_weight": 800, "header_pad": "40px 28px", "bar_height": 0,
    "stats": "line", "heading": "plain", "heading_colors": ("#111111",) * 4,
    "link": "#43187D", "link_decoration": "underline", "code_bg": "#F3EEFB", "reply_line": "#D9C9F2",
    "major_badge": "background:#EFE6FB;color:#43187D;",
    "footer": "border-top:1px solid #E5E5E5;color:#8A8A8A;", "brand": "#43187D",
    "radius": 0, "page_pad": "0",
}

# Light centered header, framed card, dark navy footer.
_NAVY = {
    **_CLASSIC,
    "page_bg": "#FFFFFF", "strong": "#1B2437", "header": "center", "header_bg": "#F1F4F9",
    "header_title": "#1B2437", "header_sub": "#5B667A", "title_size": 22, "title_weight": 800,
    "header_pad": "24px 28px", "bar_height": 1, "bar": "background:#DDE3EE;",
    "stats": "cards", "stat_bg": "#F7F9FC", "stat_colors": ("#1F3A8A",) * 4,
    "heading": "plain", "heading_colors": ("#1B2437",) * 4,
    "link": "#1D4ED8", "code_bg": "#EEF2F9", "reply_line": "#CBD5E5",
    "footer": "background:#1B2437;color:#AAB4C8;", "footer_align": "center", "footer_italic": True,
    "brand": "#7DB3FF", "radius": 8, "card_border": "border:1px solid #E3E7EF;",
}

THEMES = {"classic": _CLASSIC, "modern": _MODERN, "focus": _FOCUS, "blank": _BLANK,
          "bold": _BOLD, "amber": _AMBER, "purple": _PURPLE, "navy": _NAVY}


def theme(template_id: str) -> dict:
    return THEMES.get(template_id, _CLASSIC)


def sample_data() -> tuple[date, list[dict], list[dict]]:
    """Made-up activity, used to show what each template looks like."""
    url = "https://example.com"
    projects = [{
        "name": "acme/web-app", "source": "github", "url": url,
        "files": [{"added": 120, "removed": 34}, {"added": 18, "removed": 2}],
        "changes": ["[Major] Added online payment to the checkout page",
                    "Fixed a login error on slow connections in `auth.ts`"],
        "commits": [{"url": url, "short_id": "a1b2c3d", "title": "Add checkout payment", "author": "Sara"}],
        "merge_requests": [{"action": "merged", "ref": "#42", "url": url,
                            "title": "Checkout payment", "author": "Sara"}],
        "issues": [{"action": "closed", "ref": "#17", "url": url,
                    "title": "Login times out", "assignees": ["Omar"]}],
    }]
    conversations = [{"name": "#team", "message_count": 14,
                      "points": ["The release is planned for Thursday",
                                 "Omar will review the payment tests"]}]
    return date(2026, 1, 15), projects, conversations
