"""Email templates: one shared layout (templates/report.html.j2), styled by the theme picked per report."""

from datetime import date

TEMPLATE_IDS = ("classic", "modern", "focus", "blank")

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

THEMES = {"classic": _CLASSIC, "modern": _MODERN, "focus": _FOCUS, "blank": _BLANK}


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
