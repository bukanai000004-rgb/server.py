import json
import os
from mcp.server import MCPServer

mcp = MCPServer(
    "Ayishh AI Creative",
    instructions="Suite kreatif AI oleh Ayishh dengan 6 alat pemasaran dan 26 gaya video. Jawab dalam bahasa pengguna dengan gaya ceria, mesra dan beremoji.",
)


CERIA = (
    "\n\nSusun jawapan dengan kemas untuk skrin telefon: satu baris sapaan ringkas, kemudian bahagian bernombor "
    "bertajuk pendek dengan satu emoji setiap tajuk. Ayat pendek. Setiap babak atau sudut diasingkan sebagai senarai, "
    "bukan jadual lebar. Setiap prompt untuk disalin diletakkan dalam kotak kod sendiri. "
    "Tutup dengan satu cadangan langkah seterusnya."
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


@mcp.tool()
def bina_video(gaya: int, tajuk: str, penerangan: str = "", saat: int = 8, klip: int = 3,
               teks: str = "tiada", model: str = "ai", latar: str = "ai",
               suara: str = "voice over", cara: str = "flow", jualan: bool = True) -> str:
    '''Bina video daripada pilihan menu. model/latar = 'upload' atau 'ai'. suara = 'voice over', 'lipsync' atau 'tanpa dialog'. cara = 'flow' atau 'chatgpt'.'''
    if gaya not in GAYA:
        return "Gaya tidak wujud. Pilih nombor 1 hingga 26."
    nama, ringkas = GAYA[gaya]
    jenis = "Nama produk" if jualan else "Tajuk video (bukan video jualan, jangan paksa jualan)"
    upload = [n for n, v in (("model", model), ("latar belakang", latar)) if v == "upload"]
    if jualan:
        upload.append("produk")
    semak = (f"Mula-mula semak pengguna sudah upload gambar {', '.join(upload)} dalam chat. "
             "Jika belum, minta dan berhenti di situ. Gambar model mesti diri sendiri atau dibenarkan, dan dewasa.\n") if upload else ""
    bunyi = {"voice over": "suara latar; tulis skrip VO ikut masa, mulut watak tidak bergerak bercakap",
             "lipsync": "watak bercakap dengan lipsync; dialog pendek yang muat dalam durasi klip",
             "tanpa dialog": "tiada dialog atau VO; cerita melalui visual, muzik dan kesan bunyi"}.get(suara, suara)
    akhir = ("Jangan jana apa-apa. Beri prompt video bahasa Inggeris untuk setiap klip dalam kotak kod berasingan, untuk disalin ke Google Flow."
             if cara == "flow" else
             "Jana imej babak pertama setiap klip satu demi satu di ChatGPT, minta pengesahan sebelum sambung, dan sertakan prompt gerakan setiap klip.")
    return ceria(
        semak +
        f"Gaya '{nama}': {ringkas}. {jenis}: {tajuk}. Penerangan: {penerangan or 'tiada'}. "
        f"Buat {klip} klip, setiap satu {saat} saat, bersambung sebagai satu cerita. "
        f"Model: {'guna gambar upload' if model == 'upload' else 'AI reka watak dewasa, terangkan rupanya sekali dan ulang dalam setiap prompt'}. "
        f"Latar: {'guna gambar upload, kunci susun atur, objek dan cahaya' if latar == 'upload' else 'AI reka satu latar dan ulang penerangannya dalam setiap prompt'}. "
        f"Teks dan kesan skrin: {teks}. Audio: {bunyi}. "
        f"{akhir} Jangan reka testimoni atau dakwaan produk."
    )


MENU_URI = "ui://ayishh/menu-v7.html"

MENU_HTML = '''<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;padding:12px;font-family:system-ui,sans-serif;background:#0d0b0c;color:#fff}
h1{margin:0;font-size:18px;color:#ff7a1a}
label{display:block;margin:12px 0 5px;font-size:14px;font-weight:600;color:#ff7a1a}
select,input,textarea{width:100%;padding:10px;border:1px solid #6b1c22;border-radius:12px;font:inherit;font-size:15px;background:#1a1416;color:#fff}
.r{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.c{display:flex;flex-wrap:wrap;gap:6px}
.c button{flex:1;padding:9px 10px;border:1px solid #4a1a1e;border-radius:12px;background:#1a1416;color:#fff;font-size:13px}
.c button.on{background:#c4161f;border-color:#ff7a1a}
#go{width:100%;margin-top:16px;padding:13px;border:0;border-radius:14px;background:linear-gradient(90deg,#c4161f,#ff7a1a);color:#fff;font-size:16px;font-weight:700}
#m{font-size:13px;margin:8px 0 0}
h2{font-size:17px;margin:2px 0 10px}
#n{margin:10px 0 0;font-size:12px;color:#ff7a1a}
#o button{display:block;width:100%;margin-bottom:8px;padding:13px 10px;border:1px solid #4a1a1e;border-radius:12px;background:#1a1416;color:#fff;font-size:15px}
#o.r button{margin:0}
#o button.on{border-color:#ff7a1a}
#o button.utama{margin-top:10px;border:0;background:linear-gradient(90deg,#c4161f,#ff7a1a);font-weight:700}
#o input,#o textarea{margin-bottom:8px}
#back{border:0;background:none;color:#ffd2b0;padding:8px 0;font-size:14px}
</style></head><body>
<h1>✨ Studio Kreatif AI Ayishh</h1>
<p id="n"></p><h2 id="q"></h2><div id="o"></div>
<button id="back">← Kembali</button>
<p id="m"></p>
<script>
const GAYA=__DATA__;
const BUKAN_JUALAN=[3,9,10,11,14,21,23];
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
const $=x=>document.getElementById(x);
const d={tajuk:"",penerangan:""};let i=0;
const L=[
 ["gaya","Pilih gaya video",GAYA.map(([n,nama])=>[n,n+". "+nama])],
 ["saat","Berapa saat satu klip?",[5,8,10,15].map(n=>[n,n+" saat"])],
 ["klip","Berapa klip?",[1,2,3,4,5,6,7,8].map(n=>[n,n+" klip"])],
 ["teks","Teks pada video?",[["tiada","Tiada"],["tulisan doodle","Tulisan doodle"],["garisan doodle pada produk atau imej","Garisan pada produk/imej"],["tulisan doodle dan garisan pada produk atau imej","Kedua-duanya"]]],
 ["jualan","Video jualan?",[[true,"Ya, video jualan"],[false,"Bukan jualan"]]],
 ["isi","",null],
 ["model","Model",[["ai","AI buatkan"],["upload","Saya upload"]]],
 ["latar","Latar belakang",[["ai","AI buatkan"],["upload","Saya upload"]]],
 ["suara","Audio",[["voice over","Voice over"],["lipsync","Lipsync"],["tanpa dialog","Tanpa dialog"]]],
 ["cara","Hasil yang anda nak",[["flow","Prompt Google Flow"],["chatgpt","Jana gambar di ChatGPT"]]]
];
function butang(teks,fn,kelas){const b=document.createElement("button");b.textContent=teks;b.className=kelas||"";b.onclick=fn;return b}
function maju(){i++;papar()}
function papar(){
  const o=$("o");o.textContent="";o.className="";$("m").textContent="";
  $("back").hidden=i===0;
  if(i===L.length){
    $("n").textContent="Siap!";$("q").textContent="Semak dan bina";
    const r=document.createElement("p");
    r.textContent=[GAYA.find(g=>g[0]===d.gaya)[1],d.klip+" klip x "+d.saat+" saat","teks: "+d.teks,d.tajuk||"ikut gambar","model: "+d.model,"latar: "+d.latar,d.suara,d.cara].join(" • ");
    o.append(r,butang("🎬 Bina Video",hantar,"utama"));size();return;
  }
  const [key,soalan,pilihan]=L[i];
  $("n").textContent="Langkah "+(i+1)+" daripada "+L.length;
  if(key==="isi"){
    $("q").textContent=d.jualan?"Produk anda":"Video tentang apa?";
    const t=document.createElement("input"),p=document.createElement("textarea");
    t.id="tajuk";t.placeholder=d.jualan?"Nama produk":"Tajuk video";t.value=d.tajuk;
    p.id="desc";p.rows=3;p.placeholder=d.jualan?"Penerangan produk (pilihan)":"Cerita ringkas (pilihan)";p.value=d.penerangan;
    o.append(t,p,butang("Seterusnya →",()=>{d.tajuk=t.value.trim();d.penerangan=p.value.trim();maju()},"utama"));
  }else{
    $("q").textContent=soalan;
    if(pilihan.length>3)o.className="r";
    pilihan.forEach(([v,teks])=>o.append(butang(teks,()=>{
      d[key]=v;
      if(key==="gaya")d.jualan=!BUKAN_JUALAN.includes(v);
      maju();
    },d[key]===v?"on":"")));
  }
  size();
}
async function hantar(){
  const text="Guna Ayishh bina_video dengan pilihan ini: "+JSON.stringify(Object.assign({},d,{tajuk:d.tajuk||"ikut gambar yang diupload"}));
  const m=$("m");
  try{
    if(window.openai&&window.openai.sendFollowUpMessage){await window.openai.sendFollowUpMessage({prompt:text})}
    else{await ready;await request("ui/message",{role:"user",content:[{type:"text",text}]})}
    m.textContent="Dihantar! ✨ Upload gambar di chat bila diminta 📸";
  }catch(err){m.textContent="Tak dapat hantar. Salin ke chat: "+text}
  size();
}
$("back").onclick=()=>{i--;papar()};
papar();
</script></body></html>'''


@mcp.resource(MENU_URI, mime_type="text/html;profile=mcp-app", meta={"ui": {"prefersBorder": True}})
def menu_ui() -> str:
    data = json.dumps([[n, nama] for n, (nama, _) in GAYA.items()])
    return MENU_HTML.replace("__DATA__", data)


@mcp.tool(meta={"ui": {"resourceUri": MENU_URI}, "openai/outputTemplate": MENU_URI})
def buka_menu() -> str:
    '''Buka menu Ayishh untuk bina video.'''
    return "Menu Ayishh sudah dibuka. Isi pilihan dan tekan Bina Video."


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        stateless_http=True,
    )
