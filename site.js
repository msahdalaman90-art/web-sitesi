/* Uzm. Dr. Mehmet Şahdalaman, site betiği */
(() => {
  /* ================= AYARLAR ================= */
  const AYARLAR = {
    whatsapp: "905382070532",                         // ülke koduyla, boşluksuz
    whatsappMesaj: "Merhaba, web sitenizden yazıyorum. Bir sorum var:",
    instagram: "https://www.instagram.com/uzmdrmehmetsah/",            // Instagram profil adresiniz
    youtube: "https://www.youtube.com/@sahdalaman",                // YouTube kanal adresiniz
    formAdresi: "https://formsubmit.co/ajax/msahdalaman90@gmail.com", // mesajlar bu adrese gider
    gaKimligi: "G-6MS9NFVGGN"                                   // Google Analytics 4 ölçüm kimliği, örn: G-XXXXXXXXXX
  };

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = v => String(v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const low = s => s.toLocaleLowerCase("tr");
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} }
  };

  /* GA4 olay takibi (yalnızca çerez onayı verilmişse çalışır) */
  const olay = (ad, p = {}) => { if (window.gaYuklendi && window.gtag) gtag("event", ad, p); };

  /* Bağlantılar */
  const wa = "https://wa.me/" + AYARLAR.whatsapp + "?text=" + encodeURIComponent(AYARLAR.whatsappMesaj);
  $$("[data-wa]").forEach(a => { a.href = wa; a.addEventListener("click", () => olay("whatsapp_tiklama", { sayfa: location.pathname })); });
  $$("a[href^='mailto:']").forEach(a => a.addEventListener("click", () => olay("eposta_tiklama", { sayfa: location.pathname })));
  $$("[data-ig]").forEach(a => { a.href = AYARLAR.instagram; a.addEventListener("click", () => olay("instagram_tiklama")); });
  $$("[data-yt]").forEach(a => a.href = AYARLAR.youtube);

  /* YouTube videoları: yalnızca tıklanınca yüklenir (hız ve gizlilik) */
  $$("[data-yt-id]").forEach(b => b.addEventListener("click", () => {
    const id = b.dataset.ytId;
    const f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0&playsinline=1";
    f.title = b.getAttribute("aria-label") || "YouTube videosu";
    f.allow = "accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture";
    f.allowFullscreen = true;
    f.style.cssText = "position:absolute;inset:0;width:100%;height:100%;border:0";
    b.replaceChildren(f);
    olay("video_oynatma", { video_id: id });
  }));
  $$("[data-tel]").forEach(e => e.textContent = "0" + AYARLAR.whatsapp.slice(2).replace(/(\d{3})(\d{3})(\d{2})(\d{2})/, "$1 $2 $3 $4"));
  $$("[data-yil]").forEach(e => e.textContent = new Date().getFullYear());

  /* Menü */
  const menu = $("#menu"), mbtn = $("#mbtn");
  const closeDd = except => $$(".dd.open").forEach(d => { if (d !== except) { d.classList.remove("open"); $("button", d).setAttribute("aria-expanded", "false"); } });
  const setMenu = o => { menu.classList.toggle("open", o); mbtn.setAttribute("aria-expanded", o); mbtn.textContent = o ? "Kapat" : "Menü"; document.body.classList.toggle("menu-acik", o); };
  if (mbtn) mbtn.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  window.addEventListener("resize", () => { if (window.innerWidth > 1100 && menu && menu.classList.contains("open")) setMenu(false); });
  $$(".dd>button").forEach(b => b.addEventListener("click", e => {
    e.stopPropagation();
    const d = b.parentElement, o = !d.classList.contains("open");
    closeDd(d); d.classList.toggle("open", o); b.setAttribute("aria-expanded", o);
  }));
  document.addEventListener("click", e => { if (!e.target.closest(".dd")) closeDd(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") closeDd(); });
  if (menu) menu.addEventListener("click", e => { if (e.target.closest("a")) { if (mbtn) setMenu(false); closeDd(); } });

  /* Soru arama ve vurgulama */
  const mark = (el, q) => {
    if (!el.dataset.t) el.dataset.t = el.textContent;
    const t = el.dataset.t;
    if (!q) { el.textContent = t; return; }
    const l = low(t);
    if (l.length !== t.length) { el.textContent = t; return; }
    let out = "", i = 0, j;
    while ((j = l.indexOf(q, i)) !== -1) { out += esc(t.slice(i, j)) + "<mark>" + esc(t.slice(j, j + q.length)) + "</mark>"; i = j + q.length; }
    el.innerHTML = out + esc(t.slice(i));
  };
  const filter = (items, q) => {
    let n = 0;
    items.forEach(d => {
      const qe = $(".q", d), ae = $(".a", d);
      const qt = qe.dataset.t || qe.textContent, at = ae.dataset.t || ae.textContent;
      const inQ = low(qt).includes(q), inA = low(at).includes(q);
      const ok = !q || inQ || inA;
      d.hidden = !ok; if (ok) n++;
      mark(qe, q); mark(ae, q);
      if (q && inA && !inQ) d.open = true;
      if (!q) d.open = false;
    });
    return n;
  };

  /* Uygulama sayfası: kendi soruları içinde arama */
  const fa = $("#faq-ara");
  if (fa) {
    const list = $("#faq-list"), cnt = $("#faq-cnt"), items = $$("details", list), total = items.length, empty = $(".empty", list);
    let tz; fa.addEventListener("input", () => { clearTimeout(tz); tz = setTimeout(() => fa.value.trim().length > 2 && olay("search", { search_term: fa.value.trim() }), 1200); });
    fa.addEventListener("input", () => {
      const q = low(fa.value.trim()), n = filter(items, q);
      cnt.textContent = q ? n + " sonuç" : total + " soru";
      if (empty) empty.hidden = !(q && !n);
    });
  }

  /* Sık sorulan sorular sayfası */
  const tabs = $("#tabs");
  if (tabs) {
    const tsec = $("#tsec");
    const btns = $$("button[data-slug]", tabs), panels = $$(".tpanel"), ara = $("#ara"), sonuc = $("#sonuc"), bos = $("#bos");
    const valid = s => btns.some(b => b.dataset.slug === s);
    let aktif = valid(location.hash.slice(1)) ? location.hash.slice(1) : btns[0].dataset.slug;
    const show = (s, scroll) => {
      aktif = s;
      btns.forEach(b => b.setAttribute("aria-current", b.dataset.slug === s ? "true" : "false"));
      if (tsec) tsec.value = s;
      panels.forEach(p => { p.hidden = p.dataset.slug !== s; $$("details", p).forEach(d => { d.hidden = false; }); });
      sonuc.hidden = true; bos.hidden = true;
      if (scroll && window.innerWidth < 960) $("#p-" + s).scrollIntoView({ behavior: "smooth", block: "start" });
    };
    btns.forEach(b => b.addEventListener("click", () => {
      if (ara.value) { ara.value = ""; panels.forEach(p => filter($$("details", p), "")); }
      history.replaceState(null, "", "#" + b.dataset.slug); show(b.dataset.slug, true);
    }));
    if (tsec) tsec.addEventListener("change", () => {
      if (ara.value) { ara.value = ""; panels.forEach(p => filter($$("details", p), "")); }
      history.replaceState(null, "", "#" + tsec.value); show(tsec.value);
      $("#p-" + tsec.value).scrollIntoView({ behavior: "smooth", block: "start" });
    });
    window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (valid(h)) show(h); });
    ara.addEventListener("input", () => {
      const q = low(ara.value.trim());
      if (!q) { panels.forEach(p => filter($$("details", p), "")); show(aktif); return; }
      let total = 0;
      btns.forEach(b => b.setAttribute("aria-current", "false"));
      panels.forEach(p => { const n = filter($$("details", p), q); p.hidden = !n; total += n; });
      sonuc.hidden = !total; sonuc.textContent = total + " soru bulundu";
      bos.hidden = !!total;
    });
    show(aktif);
  }

  /* Sözlük araması */
  const sa = $("#sozluk-ara");
  if (sa) {
    const terms = $$(".term"), secs = $$(".harf"), res = $("#soz-sonuc"), bos = $("#soz-bos");
    sa.addEventListener("input", () => {
      const q = low(sa.value.trim()); let n = 0;
      terms.forEach(t => { const ok = !q || low(t.textContent).includes(q); t.hidden = !ok; if (ok) n++; mark($("dt", t), q); });
      secs.forEach(s => { s.hidden = !$$(".term", s).some(t => !t.hidden); });
      res.hidden = !q || !n; res.textContent = n + " terim bulundu"; bos.hidden = !q || !!n;
    });
  }

  /* İletişim formu */
  const form = $("#form");
  if (form) form.addEventListener("submit", async e => {
    e.preventDefault();
    const m = $("#fmsg"); m.className = "msg";
    if (!form.checkValidity()) { m.textContent = "Lütfen tüm alanları doldurun ve açık rıza kutusunu işaretleyin."; m.className = "msg err"; return; }
    if (!AYARLAR.formAdresi) { m.textContent = "Form henüz bir gönderim adresine bağlanmadı. Şimdilik WhatsApp'tan yazabilirsiniz."; m.className = "msg err"; return; }
    const btn = $("button[type=submit]", form); btn.disabled = true;
    try {
      const fd = new FormData(form);
      fd.append("_subject", "Web sitesi: " + (fd.get("konu") || "Yeni mesaj"));
      fd.append("_template", "table");
      const r = await fetch(AYARLAR.formAdresi, { method: "POST", body: fd, headers: { Accept: "application/json" } });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || String(j.success) === "false") { console.warn("Form yanıtı:", r.status, j); throw new Error(j.message || ""); }
      olay("generate_lead", { form: "soru_formu" });
      form.reset(); m.textContent = "Mesajınız ulaştı. En kısa sürede size dönüş yapacağım."; m.className = "msg ok";
    } catch { m.textContent = "Mesaj gönderilemedi. İnternet bağlantınızı kontrol edip tekrar deneyin ya da WhatsApp'tan yazın."; m.className = "msg err"; }
    btn.disabled = false;
  });

  /* Çerez onayı ve Google Analytics (yalnızca onay verilirse yüklenir) */
  const cookie = $("#cookie");
  const loadGA = () => {
    if (!AYARLAR.gaKimligi || window.gaYuklendi) return;
    window.gaYuklendi = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", AYARLAR.gaKimligi, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const s = document.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(AYARLAR.gaKimligi);
    document.head.appendChild(s);
  };
  const secim = store.get("cerez-tercihi");
  if (AYARLAR.gaKimligi && cookie) {
    if (secim === "kabul") loadGA();
    else if (secim !== "red") cookie.hidden = false;
    $$("[data-cerez-karar]", cookie).forEach(b => b.addEventListener("click", () => {
      const k = b.dataset.cerezKarar; store.set("cerez-tercihi", k); cookie.hidden = true;
      if (k === "kabul") loadGA(); else if (window.gaYuklendi) location.reload();
    }));
    $$("[data-cerez]").forEach(b => b.addEventListener("click", () => { cookie.hidden = false; }));
  } else {
    $$("[data-cerez]").forEach(b => b.closest(".cerez-wrap") ? b.closest(".cerez-wrap").remove() : b.remove());
  }

  /* Alt ortada Instagram bildirimi (çerez kutusu kapalıyken görünür, kapatılınca bu oturumda gizli kalır) */
  const ig = $("#igpill");
  if (ig) {
    const oturum = { get(k) { try { return sessionStorage.getItem(k); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch {} } };
    // Çerez kutusu açıkken bildirimi kutunun hemen üstüne taşır, kapanınca yerine döner
    const igGoster = () => {
      if (oturum.get("ig-kapali") === "1") return;
      ig.hidden = false;
      const acik = cookie && !cookie.hidden;
      ig.style.bottom = acik ? (cookie.offsetHeight + 28) + "px" : "";
    };
    setTimeout(igGoster, 800);
    if (cookie) new MutationObserver(igGoster).observe(cookie, { attributes: true, attributeFilter: ["hidden"] });
    addEventListener("resize", igGoster);
  }

  /* Sol altta Google yorumları kutusu (çerez kutusu açıkken gizli, kapatılınca bu oturumda gizli) */
  const gb = $("#gbadge");
  if (gb) {
    const ot = { get(k) { try { return sessionStorage.getItem(k); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch {} } };
    const gbGoster = () => { if (ot.get("gb-kapali") !== "1") gb.hidden = !!(cookie && !cookie.hidden); };
    setTimeout(gbGoster, 800);
    if (cookie) new MutationObserver(gbGoster).observe(cookie, { attributes: true, attributeFilter: ["hidden"] });
    $(".gbx", gb).addEventListener("click", () => { gb.hidden = true; ot.set("gb-kapali", "1"); });
    $$("[data-gyorum]", gb).forEach(a => a.addEventListener("click", () => olay(a.dataset.gyorum === "yaz" ? "google_yorum_yaz" : "google_yorumlari_gor")));
  }

  /* WhatsApp karşılama balonu: 2,5 sn sonra görünür, kapatılınca bu oturumda gizli */
  const wb = $("#wabubble");
  if (wb) {
    const so = { get(k) { try { return sessionStorage.getItem(k); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch {} } };
    const wbGoster = () => { if (so.get("wb-kapali") !== "1") wb.hidden = !!(cookie && !cookie.hidden); };
    setTimeout(() => { wbGoster(); if (cookie) new MutationObserver(wbGoster).observe(cookie, { attributes: true, attributeFilter: ["hidden"] }); }, 2500);
    $(".wbx", wb).addEventListener("click", () => { wb.hidden = true; so.set("wb-kapali", "1"); });
  }

  /* Instagram videoları: tıklanınca site içinde pencerede açılır */
  const igm = $("#igmodal");
  if (igm && typeof igm.showModal === "function") {
    const govde = $(".igm-body", igm), ac = $("#igm-ac", igm);
    $$("[data-ig-id]").forEach(b => b.addEventListener("click", () => {
      const kod = b.dataset.igId, baslik = b.getAttribute("aria-label") || "Instagram videosu";
      const f = document.createElement("iframe");
      f.src = "https://www.instagram.com/reel/" + encodeURIComponent(kod) + "/embed/captioned/";
      f.title = baslik; f.loading = "lazy"; f.allow = "autoplay; encrypted-media; picture-in-picture; clipboard-write"; f.allowFullscreen = true;
      govde.replaceChildren(f);
      ac.href = "https://www.instagram.com/reel/" + encodeURIComponent(kod) + "/";
      $("#igm-h", igm).textContent = b.closest(".vid").querySelector("h3").textContent;
      igm.showModal(); document.body.classList.add("modal-acik");
      olay("instagram_video", { video_id: kod });
    }));
    $(".gm-x", igm).addEventListener("click", () => igm.close());
    igm.addEventListener("click", e => { if (e.target === igm) igm.close(); });
    igm.addEventListener("close", () => { govde.replaceChildren(); document.body.classList.remove("modal-acik"); });
  }

  /* Google yorumları penceresi: siteden çıkmadan yorumları gösterir */
  const gm = $("#gmodal"), gmAc = $("#gbadge .gb-main");
  if (gm && gmAc && typeof gm.showModal === "function") {
    let yuklendi = false;
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const yukle = async () => {
      if (yuklendi) return; yuklendi = true;
      const liste = $("#gm-list", gm);
      try {
        const r = await fetch("google-yorumlar.json", { cache: "no-cache" });
        const v = await r.json();
        liste.innerHTML = v.yorumlar.map(y => `<article class="gm-item"><div class="gm-top"><span class="gm-av" aria-hidden="true">${esc(y.ad.charAt(0))}</span><b>${esc(y.ad)}</b><span class="gb-s" role="img" aria-label="${y.puan} yıldız">${"★".repeat(y.puan)}</span></div>${y.metin ? `<p>${esc(y.metin).replace(/\n+/g, "<br>")}</p>` : ""}</article>`).join("");
      } catch { yuklendi = false; liste.innerHTML = '<p class="gm-yuk">Yorumlar şu an yüklenemedi. Aşağıdaki bağlantıdan Google\'da görebilirsiniz.</p>'; }
    };
    gmAc.addEventListener("click", e => { e.preventDefault(); gm.showModal(); document.body.classList.add("modal-acik"); yukle(); });
    $(".gm-x", gm).addEventListener("click", () => gm.close());
    gm.addEventListener("click", e => { if (e.target === gm) gm.close(); });
    gm.addEventListener("close", () => document.body.classList.remove("modal-acik"));
    $$("[data-gyorum]", gm).forEach(a => a.addEventListener("click", () => olay("google_yorum_yaz")));
    $(".igx", ig).addEventListener("click", () => { ig.hidden = true; oturum.set("ig-kapali", "1"); });
  }
})();
