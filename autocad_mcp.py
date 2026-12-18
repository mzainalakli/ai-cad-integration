"""MCP server sederhana untuk mengendalikan AutoCAD lewat COM (Windows saja).

Syarat: AutoCAD penuh (bukan LT) sedang terbuka dengan satu gambar aktif.
Jalankan lewat Claude Code / Claude desktop, bukan manual.
"""
import pythoncom
import win32com.client
from mcp.server.fastmcp import FastMCP

pythoncom.CoInitialize()
mcp = FastMCP("autocad")


def _doc():
    app = win32com.client.Dispatch("AutoCAD.Application")
    return app.ActiveDocument


def _pt(x: float, y: float, z: float = 0.0):
    return win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, (x, y, z))


@mcp.tool()
def draw_line(x1: float, y1: float, x2: float, y2: float) -> str:
    """Gambar garis di model space."""
    _doc().ModelSpace.AddLine(_pt(x1, y1), _pt(x2, y2))
    return "Garis dibuat"


@mcp.tool()
def draw_circle(cx: float, cy: float, radius: float) -> str:
    """Gambar lingkaran dengan pusat (cx, cy) dan jari-jari radius."""
    _doc().ModelSpace.AddCircle(_pt(cx, cy), radius)
    return "Lingkaran dibuat"


@mcp.tool()
def draw_rectangle(x: float, y: float, width: float, height: float) -> str:
    """Gambar persegi panjang dengan sudut kiri bawah (x, y)."""
    ms = _doc().ModelSpace
    pts = [
        (x, y), (x + width, y), (x + width, y + height), (x, y + height),
    ]
    flat = [c for p in pts for c in p]
    poly = ms.AddLightWeightPolyline(
        win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, flat))
    poly.Closed = True
    return "Persegi panjang dibuat"


@mcp.tool()
def add_text(x: float, y: float, text: str, height: float = 2.5) -> str:
    """Tambahkan teks satu baris."""
    _doc().ModelSpace.AddText(text, _pt(x, y), height)
    return "Teks ditambahkan"


@mcp.tool()
def list_layers() -> list[str]:
    """Daftar nama layer pada gambar aktif."""
    layers = _doc().Layers
    return [layers.Item(i).Name for i in range(layers.Count)]


@mcp.tool()
def create_layer(name: str, color_index: int = 7) -> str:
    """Buat layer baru dengan warna ACI (1-255)."""
    layer = _doc().Layers.Add(name)
    layer.Color = color_index
    return f"Layer '{name}' dibuat"


@mcp.tool()
def get_entities(limit: int = 50) -> list[dict]:
    """Baca ringkasan entitas di model space (jenis dan layer)."""
    ms = _doc().ModelSpace
    out = []
    for i in range(min(ms.Count, limit)):
        e = ms.Item(i)
        out.append({"type": e.ObjectName, "layer": e.Layer})
    return out


@mcp.tool()
def save_document() -> str:
    """Simpan gambar aktif."""
    _doc().Save()
    return "Gambar disimpan"


@mcp.tool()
def run_command(command: str) -> str:
    """Kirim perintah AutoCAD ke command line (akhiri otomatis dengan Enter).

    Contoh: "_.CIRCLE 0,0 50". Gunakan awalan "_." agar tidak tergantung bahasa.
    """
    _doc().SendCommand(command + "\n")
    return f"Perintah dikirim: {command}"


@mcp.tool()
def run_script(path: str) -> str:
    """Jalankan file .scr (path lengkap Windows) di gambar aktif."""
    import os
    if not os.path.isfile(path):
        return f"File tidak ditemukan: {path}"
    _doc().SendCommand(f'_.SCRIPT "{path}"\n')
    return f"Script dijalankan: {path}"


if __name__ == "__main__":
    mcp.run()
