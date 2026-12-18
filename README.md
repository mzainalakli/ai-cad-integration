# ai-cad-integration

MCP server Python yang menghubungkan Claude dengan AutoCAD lewat COM.

## Syarat

- Windows 10/11 dengan AutoCAD penuh (bukan LT), sudah terbuka dengan satu gambar aktif
- Python 3.10+ (centang "Add Python to PATH" saat instal)

## Pasang

```
pip install -r requirements.txt
```

## Daftarkan ke Claude Code

```
claude mcp add autocad -- python C:\path\ke\autocad_mcp.py
claude mcp list
```

Lalu minta, misalnya: "gambar persegi 100x50 di AutoCAD".

## Tool yang tersedia

`draw_line`, `draw_circle`, `draw_rectangle`, `add_text`, `list_layers`,
`create_layer`, `get_entities`, `save_document`, `run_command`, `run_script`

## Catatan

- Belum diuji pada AutoCAD sungguhan. Uji dulu pada salinan file gambar.
- Server hanya berjalan lokal di komputer Anda.
