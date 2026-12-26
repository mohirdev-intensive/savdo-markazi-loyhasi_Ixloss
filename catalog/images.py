"""Checks for the store photo that an administrator uploads (PRD F6).

Only JPEG, PNG and WebP are accepted, judged by the first bytes of the file
and not by the file name or the type the browser claims. SVG is refused on
purpose: it can carry scripts. The photo is later served with the type found
here and with `X-Content-Type-Options: nosniff`.

The check looks at the file header only; it does not prove the picture can be
decoded. That is enough for safety (the browser gets an image type and never
runs the bytes as a page) and is a known limit.
"""

from django.core.exceptions import ValidationError

MAX_PHOTO_BYTES = 500 * 1024  # ASSUMPTION, docs/decisions.md (images in the database)


def sniff_image_type(data: bytes) -> str:
    """Return the MIME type from the file header, or "" when it is not allowed."""
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    return ""


def read_photo(upload) -> tuple[bytes, str]:
    """Return (bytes, mime type) of an uploaded photo or raise ValidationError."""
    if upload.size > MAX_PHOTO_BYTES:
        raise ValidationError(
            "Rasm hajmi %(kb)s KB dan oshmasligi kerak.", params={"kb": MAX_PHOTO_BYTES // 1024}
        )
    data = upload.read()
    mime_type = sniff_image_type(data)
    if not mime_type:
        raise ValidationError("Faqat JPEG, PNG yoki WebP rasm yuklash mumkin.")
    return data, mime_type
