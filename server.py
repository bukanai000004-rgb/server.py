import json
import os
from mcp.server import MCPServer

mcp = MCPServer(
    "Ayishh AI Creative",
    instructions="Suite kreatif AI oleh Ayishh dengan 6 alat pemasaran dan 26 gaya video. Jawab dalam bahasa pengguna dengan gaya ceria, mesra dan beremoji.",
)


CERIA = (
    "\n\nFormat jawapan dengan ceria: mula dengan sapaan 'Hai! ✨ Ayishh AI Creative di sini', "
    "guna tajuk beremoji (🎬 📝 💡 🏷️), ayat santai dan bertenaga, senarai pendek yang senang dibaca di telefon, "
    "dan tutup dengan 2 cadangan langkah seterusnya. Jangan terlalu banyak emoji."
)


def ceria(teks: str) -> str:
    return teks + CERIA


@mcp.tool()
def kempen_lengkap(produk: str, sasaran: str, bajet: str = "kecil", hari: int = 14) -> str:
    """Rancang kempen pemasaran penuh: strategi, jadual, caption dan iklan."""
    return ceria(f"Bertindak sebagai pengarah kreatif. Bina kempen {hari} hari untuk {produk}, sasaran {sasaran}, bajet {bajet}. "
            "Beri: nama kempen, idea besar, 3 sudut mesej, jadual harian dalam jadual, "
            "3 caption siap pakai, 2 iklan, dan cara ukur hasil. Jangan reka testimoni atau dakwaan.")


@mcp.tool()
def skrip_viral(topik: str, saat: int = 30, gaya: str = "santai") -> str:
    """Skrip TikTok atau Reels dengan storyboard."""
    return ceria(f"Tulis skrip video pendek {saat} saat tentang {topik}, gaya {gaya}. "
            "Mula dengan 5 pilihan hook. Kemudian jadual storyboard: masa, visual, dialog, teks skrin, bunyi. "
            "Tutup dengan ajakan bertindak dan caption.")


@mcp.tool()
def studio_gambar(produk: str, mood: str = "premium") -> str:
    """Arahan fotografi dan prompt imej untuk produk."""
    return ceria(f"Cadangkan 5 konsep gambar mood {mood} untuk {produk}. "
            "Setiap konsep: tajuk, susunan, cahaya, sudut kamera, warna, tip rakam guna telefon, "
            "dan prompt imej bahasa Inggeris yang terperinci.")


@mcp.tool()
def skrip_live(produk: str, harga: str, minit: int = 30) -> str:
    """Skrip jualan live."""
    return ceria(f"Tulis skrip live jualan {minit} minit untuk {produk} berharga {harga}. "
            "Susun ikut minit: pembukaan, demo, jawab bantahan, tawaran, penutup. "
            "Sertakan ayat ajak komen. Jangan reka stok terhad atau diskaun palsu.")


@mcp.tool()
def balas_pelanggan(mesej: str, nada: str = "mesra") -> str:
    """Draf balasan untuk mesej atau aduan pelanggan."""
    return ceria(f"Pelanggan hantar mesej ini: {mesej}\n"
            f"Tulis 3 balasan bernada {nada}: ringkas, terperinci, dan tutup jualan atau selesaikan aduan. "
            "Jangan janji perkara yang tidak disahkan penjual.")


@mcp.tool()
def bedah_konten(konten: str, platform: str = "TikTok") -> str:
    """Nilai dan baiki caption atau skrip sedia ada."""
    return ceria(f"Nilai konten {platform} ini: {konten}\n"
            "Beri skor 1-10 untuk hook, kejelasan, emosi dan ajakan bertindak dalam jadual. "
            "Terangkan kelemahan, kemudian tulis semula versi yang lebih kuat.")


GAYA = {
    1: ("Cerita Harian", "cerita produk yang realistik dalam kehidupan seharian"),
    2: ("Pekerja Mini", "pekerja kecil sibuk bekerja mengelilingi produk gergasi"),
    3: ("Drama Pendek", "drama pendek: masalah, jumpa produk, penyelesaian"),
    4: ("Resipi Mudah", "tutorial makanan atau minuman langkah demi langkah"),
    5: ("Tangan Sahaja", "sudut pandang pertama, tangan sahaja tanpa muka"),
    6: ("Diri Versi Mini", "versi mini pencipta berinteraksi dengan produk"),
    7: ("Produk Bercakap", "produk hidup dan memperkenalkan dirinya"),
    8: ("Gaya Mewah", "gaya premium, cahaya lembut, gerakan kamera perlahan"),
    9: ("Kisah Wira", "cerita aksi dengan wira asli ciptaan sendiri"),
    10: ("Bual Santai", "gaya podcast, hos dan tetamu berbual"),
    11: ("Cerita Kartun", "cerita animasi berwarna dengan watak asli"),
    12: ("Ajar Solek", "tutorial mekap langkah demi langkah"),
    13: ("Ulasan Pakaian", "ulasan pakaian dan OOTD"),
    14: ("Bersiap Bersama", "rutin bersiap pagi atau malam"),
    15: ("Jom Membeli-belah", "vlog membeli-belah santai"),
    16: ("Cuba Makan", "makan dan beri reaksi"),
    17: ("Ulasan Depan Kamera", "ulasan bercakap terus ke kamera"),
    18: ("Pesta Meriah", "produk di tengah karnival meriah"),
    19: ("Cara Ia Dibuat", "proses produk dibuat"),
    20: ("Dunia Mainan", "dunia miniatur seperti mainan"),
    21: ("Siasat Misteri", "siasatan gaya detektif tentang produk"),
    22: ("Iklan Maskot", "iklan dengan maskot comel ciptaan sendiri"),
    23: ("Wira Lawan Masalah", "maskot hero menentang watak jahat yang mewakili masalah"),
    24: ("Gambar Bergerak", "animasi stop motion bingkai demi bingkai"),
    25: ("Tulisan Bergerak", "teks dan grafik animasi"),
    26: ("Kartun Comel", "watak chibi asli mengiringi rakaman video"),
}


@mcp.tool()
def senarai_gaya() -> str:
    """Senaraikan 26 gaya video yang tersedia."""
    return "\n".join(f"🎬 {n}. {nama}: {ringkas}" for n, (nama, ringkas) in GAYA.items())


@mcp.tool()
def video_gaya(nombor: int, produk: str, saat: int = 30, nisbah: str = "9:16") -> str:
    """Bina skrip, storyboard dan prompt video ikut nombor gaya (1-26)."""
    if nombor not in GAYA:
        return "Gaya tidak wujud. Pilih nombor 1 hingga 26."
    nama, ringkas = GAYA[nombor]
    return ceria(f"Bina video {saat} saat nisbah {nisbah} untuk {produk}, gaya '{nama}': {ringkas}. "
            "Beri: 3 pilihan hook; jadual storyboard (masa, visual, kamera, dialog, teks skrin, bunyi); "
            "prompt penjana video bahasa Inggeris untuk setiap babak dengan rupa watak dan produk yang konsisten; "
            "caption dan hashtag. Jangan reka testimoni, pengalaman pengguna atau dakwaan produk.")


@mcp.tool()
def latar_konsisten(cara: str = "chatgpt", nisbah: str = "9:16", produk: str = "produk dalam gambar") -> str:
    """Kekalkan latar video: 6 sudut latar daripada gambar model, latar dan produk yang diupload. cara = 'chatgpt' atau 'flow'."""
    asas = (
        "LANGKAH 1: Semak sama ada pengguna sudah upload 3 gambar dalam chat: (1) model, (2) latar belakang, (3) produk. "
        "Jika ada yang tiada, minta gambar itu dengan arahan mudah dan BERHENTI di situ. "
        "Ingatkan: guna gambar sendiri atau yang dibenarkan, model dewasa, latar terang dan tidak kabur, produk nampak label.\n"
        "LANGKAH 2: Tulis 'KUNCI LATAR' dalam bahasa Inggeris berdasarkan gambar latar: susun atur, kedudukan setiap objek, "
        "warna, bahan, arah dan suhu cahaya. Ulang perenggan yang sama, perkataan demi perkataan, dalam setiap prompt.\n"
        f"LANGKAH 3: Buat 6 sudut latar, nisbah {nisbah}: (1) depan penuh, (2) 45 darjah kiri, (3) 45 darjah kanan, "
        "(4) sisi, (5) dekat untuk produk, (6) sudut tinggi. Hanya kamera bergerak; jangan tambah, buang atau pindah objek. "
        f"Kekalkan wajah dan pakaian model serta bentuk, warna dan label {produk}.\n"
    )
    if cara.lower().startswith("flow"):
        akhir = ("LANGKAH 4 (Google Flow): Jangan jana gambar. Beri 6 prompt bahasa Inggeris dalam kotak kod berasingan untuk disalin, "
                 "dan arahan ringkas: upload ketiga-tiga gambar sebagai rujukan di Flow, guna rujukan sama untuk setiap babak.")
    else:
        akhir = ("LANGKAH 4 (ChatGPT): Jana imej satu sudut demi satu, guna gambar yang diupload sebagai rujukan. "
                 "Mula dengan sudut 1, minta pengguna sahkan, kemudian sambung sudut seterusnya dengan rujukan sama.")
    return ceria(asas + akhir)


MENU_URI = "ui://ayishh/menu-v4.html"

MENU_HTML = '''<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{margin:0;padding:12px;font-family:system-ui,sans-serif;background:#0d0b0c;color:#fff}
h1{margin:0 0 8px;font-size:18px;color:#ff7a1a}
input{box-sizing:border-box;width:100%;padding:10px;border:2px solid #e0222f;border-radius:12px;font-size:15px;background:#1a1416;color:#fff}
#k{border:2px solid #ff7a1a;border-radius:14px;padding:10px;margin-bottom:10px;font-size:14px}
#k ol{margin:6px 0;padding-left:20px}
#k button{background:#c4161f;margin:4px 0}
#g{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;margin-top:10px}
button{border:1px solid #4a1a1e;border-radius:14px;padding:12px;text-align:left;font-size:14px;font-weight:600;color:#fff;cursor:pointer}
small{display:block;font-size:18px;color:#ffd2b0}
#m{margin:8px 0 0;font-size:13px}
</style></head><body>
<h1>✨ Studio Kreatif AI Ayishh</h1>
<div id="k"><b>📸 Latar Konsisten (6 sudut)</b>
<ol><li>Tekan + di chat, upload gambar <b>model</b>, <b>latar</b> dan <b>produk</b></li><li>Pilih cara di bawah</li></ol>
<button id="c">Jana di ChatGPT</button> <button id="f">Prompt Google Flow</button></div>
<input id="p" placeholder="Taip nama produk anda...">
<p id="m">Pilih jenis video yang anda nak 👇</p>
<div id="g"></div>
<script>
const GAYA=__DATA__;
const warna=["linear-gradient(135deg,#1c1416,#5c1018)","linear-gradient(135deg,#1c1416,#6b2a08)"];
let id=0;const wait={};
function send(o){window.parent.postMessage(Object.assign({jsonrpc:"2.0"},o),"*")}
function request(method,params){return new Promise((ok,no)=>{const i=++id;wait[i]={ok,no};send({id:i,method,params})})}
window.addEventListener("message",e=>{
  if(e.source!==window.parent)return;
  const d=e.data,w=d&&wait[d.id];
  if(w&&!d.method){delete wait[d.id];d.error?w.no(d.error):w.ok(d.result)}
});
function size(){send({method:"ui/notifications/size-changed",params:{height:document.documentElement.scrollHeight}})}
const ready=request("ui/initialize",{protocolVersion:"2026-01-26",appInfo:{name:"ayishh-menu",version:"1.0.0"},appCapabilities:{}})
  .then(()=>{send({method:"ui/notifications/initialized",params:{}});size()});
const g=document.getElementById("g"),p=document.getElementById("p"),m=document.getElementById("m");
async function hantar(text){
  try{
    if(window.openai&&window.openai.sendFollowUpMessage){await window.openai.sendFollowUpMessage({prompt:text})}
    else{await ready;await request("ui/message",{role:"user",content:[{type:"text",text}]})}
    m.textContent="Dihantar! ✨"
  }catch(err){m.textContent="Tak dapat hantar. Taip di chat: "+text}
}
document.getElementById("c").onclick=()=>hantar("Guna Ayishh latar konsisten, cara chatgpt, dengan gambar yang saya upload");
document.getElementById("f").onclick=()=>hantar("Guna Ayishh latar konsisten, cara flow, dengan gambar yang saya upload");
GAYA.forEach(([n,nama],i)=>{
  const b=document.createElement("button");
  b.style.background=warna[i%warna.length];
  const s=document.createElement("small");s.textContent="🎬 "+n;
  b.append(s,nama);
  b.onclick=async()=>{
    const produk=p.value.trim();
    if(!produk){m.textContent="Taip nama produk dulu ya 😊";p.focus();return}
    const text="Guna Ayishh AI Creative, video gaya "+n+" ("+nama+") untuk "+produk;
    await hantar(text);
  };
  g.append(b);
});
</script></body></html>'''


@mcp.resource(MENU_URI, mime_type="text/html;profile=mcp-app", meta={"ui": {"prefersBorder": True}})
def menu_ui() -> str:
    data = json.dumps([[n, nama] for n, (nama, _) in GAYA.items()])
    return MENU_HTML.replace("__DATA__", data)


@mcp.tool(meta={"ui": {"resourceUri": MENU_URI}, "openai/outputTemplate": MENU_URI})
def buka_menu() -> str:
    """Buka menu bergambar Ayishh untuk pilih gaya video."""
    return "Menu Ayishh sudah dibuka. Taip nama produk dan pilih satu gaya."


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        stateless_http=True,
    )
