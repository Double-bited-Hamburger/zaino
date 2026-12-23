"use strict";

// Si carica nel <head>, prima del CSS disegnato: così la pagina compare subito con il tema scelto, senza lampi.
const TEMI = { auto: "Automatico", chiaro: "Chiaro", scuro: "Scuro", quaderno: "Quaderno", terminale: "Terminale", nothing: "Nothing" };

function applicaTema(nome) {
  if (!TEMI[nome]) nome = "auto";
  if (nome === "auto") delete document.documentElement.dataset.tema;
  else document.documentElement.dataset.tema = nome;
  // «Foglio» (style.css) è la grafica di tutti i giorni; gli altri temi hanno la loro.
  document.documentElement.toggleAttribute("data-foglio", ["auto", "chiaro", "scuro"].includes(nome));
  return nome;
}

let temaScelto = "auto";
try { temaScelto = localStorage.getItem("tema"); } catch {}
temaScelto = applicaTema(temaScelto);
