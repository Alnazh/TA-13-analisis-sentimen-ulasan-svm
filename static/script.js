const MAX_HISTORY = 5;
const METER_RANGE = 2;

const byId = (id) => document.getElementById(id);

function createElement(tag, text = "", className = "") {
  const element = document.createElement(tag);
  element.textContent = text;
  element.className = className;
  return element;
}

function createBar(name, value, max, unit) {
  const bar = createElement("div", "", "bar");
  const caption = createElement("span");
  caption.append(createElement("b", name), `${value.toLocaleString("id-ID")}${unit}`);
  const fill = createElement("i");
  fill.style.width = `${(value / max) * 100}%`;
  bar.append(caption, fill);
  return bar;
}

function showPage() {
  const pages = [...document.querySelectorAll(".page")];
  const current = pages.find((page) => `#${page.id}` === location.hash) ?? pages[0];
  pages.forEach((page) => (page.hidden = page !== current));
  document.querySelectorAll("nav a").forEach((link) => {
    link.classList.toggle("active", link.hash === `#${current.id}`);
  });
  window.scrollTo(0, 0);
}

function showResult({ label, score, steps, words }) {
  const clamped = Math.max(-METER_RANGE, Math.min(METER_RANGE, score));
  byId("result").className = `box ${label}`;
  byId("face").src = `/static/img/${label}.svg`;
  byId("label").textContent = `Sentimen ${label}`;
  byId("note").textContent = `Skor ${score.toLocaleString("id-ID")}. Makin jauh dari nol, makin tegas.`;
  byId("needle").style.left = `${50 + (clamped / METER_RANGE) * 50}%`;

  byId("words").replaceChildren(...words.map(({ word, value }) => {
    const tone = value > 0 ? "up" : value < 0 ? "down" : "";
    return createElement("li", `${word} (${value > 0 ? "+" : ""}${value.toLocaleString("id-ID")})`, tone);
  }));
  byId("steps").replaceChildren(...steps.map(([name, text]) => {
    const item = createElement("li");
    item.append(createElement("b", name), text);
    return item;
  }));
  byId("detail").hidden = false;
}

function addHistory(review, label) {
  const item = createElement("li");
  item.append(createElement("span", review), createElement("b", label));
  byId("history").prepend(item);
  if (byId("history").children.length > MAX_HISTORY) byId("history").lastElementChild.remove();
  byId("history-box").hidden = false;
}

function showError(message) {
  byId("error").textContent = message;
  byId("error").hidden = false;
}

async function checkSentiment(event) {
  event.preventDefault();
  const review = byId("review").value.trim();
  byId("error").hidden = true;
  byId("submit").disabled = true;

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ review }),
    });
    const data = await response.json();
    if (!response.ok) return showError(data.error);
    showResult(data);
    addHistory(review, data.label);
  } catch {
    showError("Server tidak bisa dihubungi. Pastikan aplikasi masih berjalan.");
  } finally {
    byId("submit").disabled = false;
  }
}

async function showStats() {
  const response = await fetch("/static/stats.json");
  const stats = await response.json();
  const total = stats.positif.total + stats.negatif.total;

  Object.entries(stats).forEach(([name, { total: count, top }]) => {
    const part = createElement("div", `${count} ${name}`, name === "positif" ? "green" : "pink");
    part.style.width = `${(count / total) * 100}%`;
    byId("split").append(part);
    byId(`top-${name}`).append(...top.map(([word, value]) => createBar(word, value, top[0][1], "")));
  });
}

document.querySelectorAll("[data-bars]").forEach((chart) => {
  chart.append(...JSON.parse(chart.dataset.bars).map(([name, value]) => createBar(name, value, 100, "%")));
});
document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    byId("review").value = button.dataset.example;
    byId("form").requestSubmit();
  });
});
byId("form").addEventListener("submit", checkSentiment);
window.addEventListener("hashchange", showPage);
showPage();
showStats();
