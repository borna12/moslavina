(function () {
  "use strict";

  var STOPS = [
    {
      id: "1", x: 168, y: 378, label: "Glavni ulaz", major: true,
      tag: "Poučna točka 1 · glavni ulaz",
      title: "Čovjek, geologija i živi svijet",
      text: "<p>Zapadni, glavni ulaz na stazu i početak obilaska. Kroz drvene portale ulazi se u šumu, a tri infopanela uvode u tri glavne teme: čovjeka i prirodu, geologiju te floru i faunu.</p><p>Paneli su zamišljeni kao početak priče o tome kako su se kroz vrijeme mijenjali krajolik, stijene i život u šumi. Piknik zona (točka 11) nalazi se odmah uz ulaz.</p>"
    },
    {
      id: "2", x: 215, y: 345, label: "Turski stol",
      tag: "Poučna točka 2 · arheologija",
      title: "Gradište Turski stol",
      text: "<p>Staza prolazi rubom zaštićenog arheološkog nalazišta. Gradište je visinska utvrda u tlocrtu osmice, s dva kružna uzvišenja opasana opkopima i dvostrukim zemljanim bedemom.</p><p>Veći humak ima promjer oko 60 m, a manji je ovalni, 10 × 7 m. Nalazište je zaštićeno kulturno dobro i na njemu se ne izvode radovi — panel stoji u rubnoj zoni.</p>"
    },
    {
      id: "3", x: 270, y: 320, label: "Panonski bazen",
      tag: "Poučna točka 3 · geologija",
      title: "Panonski bazen",
      text: "<p>Panel objašnjava krajolik prije otprilike pet milijuna godina, kada je ovdje bio Panonski bazen. Staza leži na jugoistočnim obroncima Moslavačke gore, na neogenskim i kvartarnim stijenama.</p><p>Sam masiv gore, sjeverozapadno od staze, izdanak je kristalne podloge bazena — magmatskih i metamorfnih stijena.</p>"
    },
    {
      id: "4", x: 315, y: 275, label: "Visibaba",
      tag: "Poučna točka 4 · flora",
      title: "Visibaba",
      text: "<p>Visibaba je jedna od najranijih proljetnica i znak da se šuma budi. Panel je posvećen njezinu životnom ciklusu, staništu i zaštiti.</p><p>Proljetnice cvjetaju prije nego što krošnje dobiju lišće, pa iskorištavaju svjetlost koja tada dopire do šumskog tla.</p>"
    },
    {
      id: "5", x: 365, y: 240, label: "Luda gljiva",
      tag: "Poučna točka 5 · gljive",
      title: "Luda gljiva",
      text: "<p>Gljive nisu biljke: hrane se raspadnutom tvari i povezuju šumsko tlo. Panel objašnjava njihovu ulogu u razgradnji i u mreži života pod zemljom.</p><p>Neke su jestive, neke otrovne, a mnoge su važne za zdravlje šume. U prirodi gljive promatraj, ali ne beri bez sigurnog znanja.</p>"
    },
    {
      id: "6", x: 430, y: 205, label: "Odmorište", major: true,
      tag: "Poučna točka 6 · istočni ulaz",
      title: "Lastin rep, zemljokliz i ekologija",
      text: "<p>Istočni sporedni ulaz i odmorište s klupama i stolom. Dva panela govore o lastinu repu, zemljoklizu, ekologiji i jelenu.</p><p>Lastin rep je leptir kojemu su potrebni otvoreni travnjaci i rubovi šume, a zemljokliz podsjeća da se tlo na padinama može pokrenuti. Ovdje je dobro zastati i pogledati šumu kao sustav povezanih staništa.</p>"
    },
    {
      id: "7", x: 485, y: 245, label: "Park-šuma",
      tag: "Poučna točka 7 · zaštita",
      title: "Park-šuma",
      text: "<p>Panel predstavlja park-šumu Ciglenica–Šanci, zaštićeni krajolik oko Kutine. Park-šuma nije samo šuma za proizvodnju drva — ona je prostor rekreacije, zaštite tla i vode te stanište mnogih vrsta.</p><p>Upravo zato staza prolazi postojećim putem i prilagođava se stablima, umjesto da ih uklanja.</p>"
    },
    {
      id: "8", x: 520, y: 300, label: "Crno zlato",
      tag: "Poučna točka 8 · gospodarstvo",
      title: "Crno zlato",
      text: "<p>„Crno zlato“ je nafta — jedno od najprepoznatljivijih gospodarskih obilježja kutinskog kraja. Panel povezuje geologiju Panonskog bazena s nalazištima i poviješću crpljenja.</p><p>Nafta se u ovom dijelu Hrvatske veže uz duboke sedimentne slojeve, pa priča o stijenama postaje i priča o ljudima koji su ovdje radili.</p>"
    },
    {
      id: "9", x: 500, y: 356, label: "Voda", major: true,
      tag: "Poučna točka 9 · križanje",
      title: "Voda",
      text: "<p>Križanje više smjerova staza i glavna veza poučne staze s parcelom bazena. Panel je posvećen vodi — potocima, kiši i vlazi koja oblikuje šumsko tlo i drži život u njemu.</p><p>Voda u šumi ne teče samo po površini: dio se zadržava u tlu i lišću, a dio hrani izvore i potoke u podnožju gore.</p>"
    },
    {
      id: "10", x: 580, y: 390, label: "Moslavačka gora",
      tag: "Poučna točka 10 · pogled",
      title: "Moslavačka gora",
      text: "<p>Završni panel vraća pogled na Moslavačku goru, čiji su jugoistočni obronci dom ove staze. Gora je izdanak kristalne podloge Panonskog bazena, a oko nje su sedimenti i ravnice.</p><p>S ovog dijela staze krajolik se čita u slojevima: šuma, tlo, stijene i voda — isto ono što staza otkriva korak po korak.</p>"
    },
    {
      id: "11", x: 96, y: 406, label: "Piknik livada", major: true,
      tag: "Poučna točka 11 · piknik zona",
      title: "Piknik livada i karta staze",
      text: "<p>Piknik zona uz glavni ulaz. Ovdje su stolovi, klupe i koševi za smeće te reljefno-taktilna topografska karta „Tajne moslavačke šume“ na kojoj se vide trasa staze i raspored poučnih točaka.</p><p>To je dobro mjesto za predah prije ili nakon obilaska, ali staza službeno počinje na glavnom ulazu (točka 1), nekoliko koraka istočno.</p>"
    }
  ];

  var mapStops = document.getElementById("turski-stops");
  var list = document.getElementById("turski-stop-list");
  var content = document.getElementById("turski-stop-content");
  if (!mapStops || !content) return;

  STOPS.forEach(function (s) {
    var g = document.createElementNS("http://www.w3.org/2000/svg", "g");
    g.setAttribute("class", "stop-dot");
    g.setAttribute("data-stop", s.id);
    g.setAttribute("tabindex", "0");
    g.setAttribute("role", "button");
    g.setAttribute("aria-label", s.title);
    g.innerHTML =
      '<circle cx="' + s.x + '" cy="' + s.y + '" r="' + (s.major ? 15 : 13) + '" fill="' + (s.major ? "#f0cd8a" : "#f8f4e9") + '" stroke="#b3542f" stroke-width="2.2"/>' +
      '<text x="' + s.x + '" y="' + (s.y + 4.5) + '" text-anchor="middle" font-family="Inter, sans-serif" font-size="' + (s.id.length > 1 ? 11 : 12) + '" font-weight="700" fill="#173327">' + s.id + "</text>";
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
    b.textContent = s.id;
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
      '<span class="stop-info__num">' + s.id + "</span>" +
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
