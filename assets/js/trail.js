(function () {
  "use strict";

  var STOPS = [
    {
      id: "1", x: 196, y: 356, label: "Prizemni sloj",
      tag: "Poučna točka 1",
      title: "Prizemni sloj šume",
      text: "<p>Najniži kat šume čine proljetnice, mahovine i paprati. Zakonom su zaštićene šumska ciklama, sitnocvjetni kukurijek, bijela šumarica, visibaba i šafran.</p><p>Ispod lišća žive stonoga i kopneni rak babura. Stonoga se hrani trulim lišćem i pomaže u stvaranju tla, a u opasnosti se sklupča u loptu.</p>"
    },
    {
      id: "2", x: 240, y: 310, label: "Granit",
      tag: "Poučna točka 2",
      title: "Moslavački granit",
      text: "<p>Granit je kisela, intruzivna magmatska stijena. Grade ga kvarc, kiseli plagioklas, mikroklin i biotit, a javljaju se i andaluzit te silimanit.</p><p>Moslavački pluton je klinasta ploča debela 4–5 km koja tone prema jugozapadu. Nastao je skrućivanjem magme u dubljim dijelovima kore prije oko 83 milijuna godina.</p>"
    },
    {
      id: "3", x: 284, y: 266, label: "Strukture",
      tag: "Poučna točka 3",
      title: "Strukture Zemljine kore",
      text: "<p>Stijene se pod naprezanjem ponašaju elastično, krto ili plastično. Krtim lomom nastaju pukotine i rasjedi, a plastičnom deformacijom bore i folijacije.</p><p>Moslavački kraj čini pet tektonskih jedinica, a najznačajnije strukture su Moslavačka gora i Savska potolina. Najmlađi rasjedi pružaju se sjever–jug.</p>"
    },
    {
      id: "4", x: 330, y: 216, label: "Samostan",
      tag: "Poučna točka 4",
      title: "Samostan Blažene Djevice Marije",
      text: "<p>U klancu Kamenjače, pod Garić-gradom, nalazi se jedan od najstarijih pavlinskih samostana u Hrvatskoj. Prvi pisani spomeni datiraju iz 1257. i 1260. godine.</p><p>Samostan je djelovao do 16. stoljeća, kada su ga redovnici zbog osmanske opasnosti napustili i preselili se u Lepoglavu. Istraživanja traju od 2009. godine.</p>"
    },
    {
      id: "5", x: 368, y: 170, label: "Grmlje",
      tag: "Poučna točka 5",
      title: "Sloj grmlja u šumi",
      text: "<p>U sloju grmlja rastu lijeska, brekinja, drijen, kupina te zaštićene božikovina i veprina. Veprina ima filokladije — proširene stabljike koje izgledaju kao listovi.</p><p>Ovdje obitavaju kuna bjelica, jelenak, srna, divlja svinja, jazavac i mnogi glodavci. Kuna se vješto penje po drveću i voli zalaziti u naselja.</p>"
    },
    {
      id: "6", x: 400, y: 132, label: "Drveće",
      tag: "Poučna točka 6",
      title: "Sloj drveća u šumi",
      text: "<p>Krošnje grade bukva, grab, pitomi kesten, hrast kitnjak, hrast lužnjak i bagrem. Bukva ima glatku sivu koru, a grab ispucaniju i oštro nazubljen list.</p><p>Odrasla stabla hrane i sklanjaju ptice pjevice, djetliće, šojke i grabljivice. Crna žuna gnijezdi se u dupljama starih hrastova.</p>"
    },
    {
      id: "7", x: 452, y: 164, label: "Drveće 2",
      tag: "Poučna točka 7",
      title: "Mahovina i sjever",
      text: "<p>Na vlažnijoj i hladnijoj, sjevernoj strani debla ima više mahovine. Zato je nazivaju prirodnim kompasom — ali u gustoj šumi bolje je imati i pravi kompas.</p><p>U ovom dijelu šume vrijedi zastati i osluškivati: crna roda i crna žuna rijetke su, strogo zaštićene ptice starih šuma.</p>"
    },
    {
      id: "8", x: 470, y: 218, label: "Geodinamika",
      tag: "Poučna točka 8",
      title: "Geodinamika Zemlje",
      text: "<p>Hrvatska se nalazi u seizmički aktivnom dijelu Sredozemlja zbog kretanja Afričke ploče prema Euroazijskoj. Napetost se prenosi prema Panonskom bazenu.</p><p>Na vrhu Humke nalazi se seizmološka postaja. Potresi se mjere magnitudom (Richter) i intenzitetom (MCS), a razlika od jedne magnitude znači oko 30 puta više energije.</p>"
    },
    {
      short: "H", id: "humka", x: 434, y: 94, label: "Humka", extra: true,
      tag: "Vrh",
      title: "Humka · 488 m",
      text: "<p>Najviši vrh Moslavačke gore. S vrha se pruža pogled na cijeli kraj, a ovdje je i seizmološka postaja.</p><p>Oznaka vrha dio je planinarske infrastrukture; staza se na Humku nastavlja na planinarske putove.</p>"
    },
    {
      short: "V", id: "vis", x: 600, y: 222, label: "Vis", extra: true,
      tag: "Vidikovac",
      title: "Vis · 437 m",
      text: "<p>Drugi istaknuti vrh gore, s vidikovcem i pogledom prema okolnim naseljima i ravnicama. Do njega vode planinarski putovi koji se spajaju sa stazom Crkveni jarak.</p>"
    },
    {
      short: "J", id: "jezero", x: 118, y: 432, label: "Jezero", extra: true,
      tag: "Ulaz",
      title: "Jezero Mikleuška",
      text: "<p>Glavni ulaz na stazu je uz jezero Mikleuška i južnije od njega. Jezero je dobar orijentir i mjesto za početak ili kraj šetnje.</p>"
    },
    {
      short: "S", id: "slap", x: 392, y: 310, label: "Slap", extra: true,
      tag: "Odmorište",
      title: "Odmorište kod slapa",
      text: "<p>Mjesto za predah uz potok Kamenjača. Voda neumorno oblikuje kristalno stijenje — u sukobu potoka i stijene, na dugi rok pobjeđuje potok.</p>"
    }
  ];

  var mapStops = document.getElementById("map-stops");
  var list = document.getElementById("stop-list");
  var content = document.getElementById("stop-content");
  if (!mapStops || !content) return;

  STOPS.forEach(function (s) {
    var g = document.createElementNS("http://www.w3.org/2000/svg", "g");
    g.setAttribute("class", "stop-dot");
    g.setAttribute("data-stop", s.id);
    g.setAttribute("tabindex", "0");
    g.setAttribute("role", "button");
    g.setAttribute("aria-label", s.title);
    g.innerHTML =
      '<circle cx="' + s.x + '" cy="' + s.y + '" r="' + (s.extra ? 13 : 15) + '" fill="' + (s.extra ? "#f0cd8a" : "#f8f4e9") + '" stroke="#b3542f" stroke-width="2.2"/>' +
      '<text x="' + s.x + '" y="' + (s.y + 4.5) + '" text-anchor="middle" font-family="Inter, sans-serif" font-size="' + (s.extra ? 10 : 12) + '" font-weight="700" fill="#173327">' + (s.extra ? s.short : s.id) + "</text>";
    g.addEventListener("click", function () { select(s.id); });
    g.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(s.id); }
    });
    mapStops.appendChild(g);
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
    document.querySelectorAll(".stop-dot").forEach(function (d) {
      d.classList.toggle("is-active", d.getAttribute("data-stop") === s.id);
    });
    document.querySelectorAll("[data-list]").forEach(function (b) {
      b.classList.toggle("is-active", b.getAttribute("data-list") === s.id);
    });
  }

  select("1");
})();
