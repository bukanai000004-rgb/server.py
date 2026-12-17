import os
from mcp.server import MCPServer

mcp = MCPServer(
    "Ayishh AI Creative",
    instructions="Suite kreatif AI oleh Ayishh dengan 6 modul. Jawab dalam bahasa pengguna.",
)


@mcp.tool()
def caption(produk: str, platform: str = "Instagram", nada: str = "santai") -> str:
    """Buat caption media sosial."""
    return f"Tulis 3 caption {platform} bernada {nada} untuk: {produk}. Sertakan hook dan ajakan bertindak."


@mcp.tool()
def skrip_video(topik: str, saat: int = 30) -> str:
    """Buat skrip video pendek."""
    return f"Tulis skrip video {saat} saat tentang: {topik}. Susun ikut hook, isi, ajakan bertindak, dengan arahan visual."


@mcp.tool()
def prompt_imej(idea: str, gaya: str = "fotografi produk") -> str:
    """Buat prompt untuk penjana imej."""
    return f"Tulis prompt imej terperinci dalam bahasa Inggeris, gaya {gaya}, untuk: {idea}. Nyatakan subjek, cahaya, komposisi dan warna."


@mcp.tool()
def hashtag(topik: str, bilangan: int = 15) -> str:
    """Cadangkan hashtag."""
    return f"Cadangkan {bilangan} hashtag untuk: {topik}. Campurkan yang umum dan khusus."


@mcp.tool()
def copy_iklan(produk: str, sasaran: str) -> str:
    """Buat ayat iklan."""
    return f"Tulis 3 versi iklan untuk {produk}, sasaran: {sasaran}. Setiap satu ada tajuk, isi dan ajakan bertindak. Jangan reka testimoni atau dakwaan."


@mcp.tool()
def kalendar_konten(niche: str, hari: int = 7) -> str:
    """Rancang jadual konten."""
    return f"Rancang kalendar konten {hari} hari untuk niche: {niche}. Setiap hari ada tema, format dan hook."


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        stateless_http=True,
    )
