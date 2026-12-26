(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); };
  var $$ = function (s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); };

  // Dar ekranda bölüm listesi kapalı başlar, seçince kapanır.
  var menu = $("#menu"), dar = window.matchMedia("(max-width:940px)");
  function menuAyar() { menu.open = !dar.matches; }
  menuAyar();
  dar.addEventListener("change", menuAyar);
  menu.addEventListener("click", function (e) { if (e.target.closest("a") && dar.matches) menu.open = false; });

  // Bulunulan bölümü menüde işaretle.
  var baglar = {};
  $$("nav a").forEach(function (a) { baglar[a.getAttribute("href").slice(1)] = a; });
  var gozcu = new IntersectionObserver(function (g) {
    g.forEach(function (x) {
      if (!x.isIntersecting) return;
      $$("nav a.etkin").forEach(function (a) { a.classList.remove("etkin"); a.removeAttribute("aria-current"); });
      var a = baglar[x.target.id];
      a.classList.add("etkin"); a.setAttribute("aria-current", "true");
    });
  }, { rootMargin: "-15% 0px -75% 0px" });
  $$("main>section").forEach(function (s) { gozcu.observe(s); });

  // Zorunlu süre hesabı (çok tehlikeli sınıf).
  function saat(dk) {
    var s = Math.floor(dk / 60), d = Math.round(dk % 60);
    return s + " saat" + (d ? " " + d + " dk" : "");
  }
  function hesapla() {
    var n = Math.floor(Number($("#kisi").value)), h = $("#hesap-sonuc");
    if (!(n >= 10 && n <= 5000)) { h.innerHTML = "<div><dt>Uyarı</dt><dd>10 ile 5000 arasında bir sayı yazın</dd></div>"; return; }
    var dsp = n < 50 ? 10 : n < 250 ? 15 : 20;
    var tem = n <= 50 ? 1 : n <= 100 ? 2 : n <= 500 ? 3 : n <= 1000 ? 4 : n <= 2000 ? 5 : 6;
    var s = [
      ["İşyeri hekimi (ayda en az)", n >= 750 ? "Her 750 kişiye 1 tam gün hekim" : saat(n * 15)],
      ["Diğer sağlık personeli (ayda en az)", saat(n * dsp)],
      ["İş güvenliği uzmanı (ayda en az)", n >= 250 ? "Her 250 kişiye 1 tam gün uzman" : saat(n * 40)],
      ["Çalışan temsilcisi", tem + " kişi"],
      ["İSG kurulu", n >= 50 ? "Zorunlu, ayda bir" : "Zorunlu değil"],
      ["Haftalık tarama yükü (46 hafta)", "Yaklaşık " + Math.ceil(n / 46) + " kişi"]
    ];
    h.innerHTML = s.map(function (x) { return "<div><dt>" + x[0] + "</dt><dd>" + x[1] + "</dd></div>"; }).join("");
  }
  $("#kisi").addEventListener("input", hesapla);
  hesapla();

  function bildir(m) {
    var b = $("#bildirim"); b.textContent = m; b.classList.add("ac");
    clearTimeout(bildir.z); bildir.z = setTimeout(function () { b.classList.remove("ac"); }, 2200);
  }

  // Yalnız bir bölümü yazdır: kopyası #baski içine alınır.
  function temizle() { document.body.classList.remove("tek"); $("#baski").textContent = ""; }
  window.addEventListener("afterprint", temizle);
  function kopyala(id) {
    var k = $("#" + id), t = k.innerText;
    function eski() {
      var r = document.createRange(), s = getSelection(); r.selectNodeContents(k); s.removeAllRanges(); s.addRange(r);
      var o = document.execCommand("copy"); s.removeAllRanges(); bildir(o ? "Metin kopyalandı" : "Kopyalanamadı; metni seçip Ctrl+C yapın");
    }
    if (navigator.clipboard && window.ClipboardItem) {
      navigator.clipboard.write([new ClipboardItem({
        "text/html": new Blob([k.innerHTML], { type: "text/html" }), "text/plain": new Blob([t], { type: "text/plain" })
      })]).then(function () { bildir("Metin kopyalandı"); }, eski);
    } else eski();
  }
  document.addEventListener("click", function (e) {
    var y = e.target.closest("[data-yazdir]"), c = e.target.closest("[data-kopyala]");
    if (y) {
      temizle();
      var k = $("#" + y.dataset.yazdir).cloneNode(true);
      k.removeAttribute("id"); $("#baski").appendChild(k); document.body.classList.add("tek"); window.print();
    } else if (c) kopyala(c.dataset.kopyala);
  });
  $("#hepsi").addEventListener("click", function () { temizle(); window.print(); });
})();
