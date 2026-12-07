(function () {
  "use strict";

  var STOPS = [
    {
      id: "1", left: 34.01, top: 80.91, label: "Prizemni sloj",
      tag: "Poučna točka 1",
      title: "Prizemni sloj šume",
      text: "<p>Najniži kat šume čine proljetnice, mahovine i paprati. Zakonom su zaštićene šumska ciklama, sitnocvjetni kukurijek, bijela šumarica, visibaba i šafran.</p><p>Ispod lišća žive stonoga i kopneni rak babura. Stonoga se hrani trulim lišćem i pomaže u stvaranju tla, a u opasnosti se sklupča u loptu.</p>"
    },
    {
      id: "2", left: 38.50, top: 75.80, label: "Granit",
      tag: "Poučna točka 2",
      title: "Moslavački granit",
      text: "<p>Granit je kisela, intruzivna magmatska stijena. Grade ga kvarc, kiseli plagioklas, mikroklin i biotit, a javljaju se i andaluzit te silimanit.</p><p>Moslavački pluton je klinasta ploča debela 4–5 km koja tone prema jugozapadu. Nastao je skrućivanjem magme u dubljim dijelovima kore prije oko 83 milijuna godina.</p>"
    },
    {
      id: "3", left: 44.64, top: 68.02, label: "Strukture",
      tag: "Poučna točka 3",
      title: "Strukture Zemljine kore",
      text: "<p>Stijene se pod naprezanjem ponašaju elastično, krto ili plastično. Krtim lomom nastaju pukotine i rasjedi, a plastičnom deformacijom bore i folijacije.</p><p>Moslavački kraj čini pet tektonskih jedinica, a najznačajnije strukture su Moslavačka gora i Savska potolina. Najmlađi rasjedi pružaju se sjever–jug.</p>"
    },
    {
      id: "4", left: 53.40, top: 62.90, label: "Samostan",
      tag: "Poučna točka 4",
      title: "Samostan Blažene Djevice Marije",
      text: "<p>U klancu Kamenjače, pod Garić-gradom, nalazi se jedan od najstarijih pavlinskih samostana u Hrvatskoj. Prvi pisani spomeni datiraju iz 1257. i 1260. godine.</p><p>Samostan je djelovao do 16. stoljeća, kada su ga redovnici zbog osmanske opasnosti napustili i preselili se u Lepoglavu. Istraživanja traju od 2009. godine.</p>"
    },
    {
      id: "5", left: 59.13, top: 52.72, label: "Grmlje",
      tag: "Poučna točka 5",
      title: "Sloj grmlja u šumi",
      text: "<p>U sloju grmlja rastu lijeska, brekinja, drijen, kupina te zaštićene božikovina i veprina. Veprina ima filokladije — proširene stabljike koje izgledaju kao listovi.</p><p>Ovdje obitavaju kuna bjelica, jelenak, srna, divlja svinja, jazavac i mnogi glodavci. Kuna se vješto penje po drveću i voli zalaziti u naselja.</p>"
    },
    {
      id: "6", left: 60.24, top: 39.63, label: "Drveće",
      tag: "Poučna točka 6",
      title: "Sloj drveća u šumi",
      text: "<p>Krošnje grade bukva, grab, pitomi kesten, hrast kitnjak, hrast lužnjak i bagrem. Bukva ima glatku sivu koru, a grab ispucaniju i oštro nazubljen list.</p><p>Odrasla stabla hrane i sklanjaju ptice pjevice, djetliće, šojke i grabljivice. Crna žuna gnijezdi se u dupljama starih hrastova.</p><p>Na sjevernoj, vlažnijoj strani debla raste više mahovine — zato je nazivaju prirodnim kompasom. U ovom dijelu šume vrijedi zastati i osluškivati: crna roda i crna žuna rijetke su, strogo zaštićene ptice starih šuma.</p>"
    },
    {
      id: "7", left: 59.13, top: 25.27, label: "Geodinamika",
      tag: "Poučna točka 7",
      title: "Geodinamika Zemlje",
      text: "<p>Hrvatska se nalazi u seizmički aktivnom dijelu Sredozemlja zbog kretanja Afričke ploče prema Euroazijskoj. Napetost se prenosi prema Panonskom bazenu.</p><p>Na vrhu Humke nalazi se seizmološka postaja. Potresi se mjere magnitudom (Richter) i intenzitetom (MCS), a razlika od jedne magnitude znači oko 30 puta više energije.</p>"
    },
    {
      id: "8", left: 55.80, top: 68.80, label: "Vis",
      tag: "Poučna točka 8 · vidikovac",
      title: "Vis · 437 m",
      text: "<p>Poučna točka na drugom istaknutom vrhu gore, s vidikovcem i pogledom prema okolnim naseljima i ravnicama. Do njega vode planinarski putovi koji se spajaju sa stazom Crkveni jarak.</p>"
    },
    {
      short: "H", id: "humka", left: 59.97, top: 20.16, label: "Humka", extra: true,
      tag: "Vrh",
      title: "Humka · 488 m",
      text: "<p>Najviši vrh Moslavačke gore. S vrha se pruža pogled na cijeli kraj, a ovdje je i seizmološka postaja.</p><p>Oznaka vrha dio je planinarske infrastrukture; staza se na Humku nastavlja na planinarske putove.</p>"
    },
    {
      short: "J", id: "jezero", left: 25.60, top: 74.98, label: "Jezero", extra: true,
      tag: "Ulaz",
      title: "Jezero Mikleuška",
      text: "<p>Glavni ulaz na stazu je uz jezero Mikleuška i južnije od njega. Jezero je dobar orijentir i mjesto za početak ili kraj šetnje.</p>"
    },
    {
      short: "Z", id: "zakloniste", left: 40.40, top: 70.50, label: "Zaklonište", extra: true,
      tag: "Zaklonište",
      title: "Zaklonište uz stazu",
      text: "<p>Označeno zaklonište uz stazu — dobro mjesto za kratki predah po kiši ili vjetru. Opremu i smeće odnesi sa sobom.</p>"
    }
  ];

  var hotspotLayer = document.getElementById("map-hotspots");
  var list = document.getElementById("stop-list");
  var content = document.getElementById("stop-content");
  if (!hotspotLayer || !content) return;

  STOPS.forEach(function (s) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "map-hotspot" + (s.extra ? " map-hotspot--extra" : "");
    btn.style.left = s.left + "%";
    btn.style.top = s.top + "%";
    btn.setAttribute("data-stop", s.id);
    btn.setAttribute("aria-label", s.title);
    btn.textContent = s.extra ? s.short : s.id;
    btn.addEventListener("click", function () { select(s.id); });
    hotspotLayer.appendChild(btn);
  });

  STOPS.forEach(function (s) {
    var li = document.createElement("li");
    var b = document.createElement("button");
    b.type = "button";
    b.textContent = s.extra ? s.short : s.id;
    b.setAttribute("aria-label", s.title);
    b.setAttribute("data-list", s.id);
    b.addEventListener("click", function () { select(s.id); });
    li.appendChild(b);
    li.style.listStyle = "none";
    list.appendChild(li);
  });

  function select(id) {
    var s = STOPS.find(function (x) { return x.id === id; }) || STOPS[0];
    content.innerHTML =
      '<span class="stop-info__num">' + (s.extra ? "◆" : s.id) + "</span>" +
      '<p class="eyebrow" style="margin:.4rem 0 .3rem">' + s.tag + "</p>" +
      "<h3>" + s.title + "</h3>" + s.text;
    document.querySelectorAll(".map-hotspot").forEach(function (d) {
      d.classList.toggle("is-active", d.getAttribute("data-stop") === s.id);
    });
    document.querySelectorAll("[data-list]").forEach(function (b) {
      b.classList.toggle("is-active", b.getAttribute("data-list") === s.id);
    });
  }

  select("1");

  function centerMapOnMobile() {
    var scroller = document.querySelector(".map-scroll");
    if (!scroller || !window.matchMedia("(max-width: 760px)").matches) return;
    scroller.scrollLeft = Math.max(0, (scroller.scrollWidth - scroller.clientWidth) * 0.45);
  }
  window.addEventListener("load", centerMapOnMobile);
})();
