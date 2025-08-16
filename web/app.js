const feed = document.getElementById("feed");
const textInput = document.getElementById("textInput");
const form = document.getElementById("ingestForm");
const socket = io("/stream");
socket.on("connect", () => console.log("socket connected"));
socket.on("hello", (p) => console.log(p));
const MAX_POINTS = 60; let posCount = 0, negCount = 0;
const barChart = new Chart(document.getElementById("barChart"), {
  type: "bar", data: { labels: ["Positive", "Negative"], datasets: [{ label: "Count", data: [0,0] }] },
  options: { responsive: true, animation: false }
});
const lineChart = new Chart(document.getElementById("lineChart"), {
  type: "line", data: { labels: [], datasets: [{ label: "Positivity", data: [] }] },
  options: { responsive: true, animation: false, scales: { y: { min: 0, max: 1 } } }
});
socket.on("sentiment", (pkt) => {
  const { text, label, score, pos_score } = pkt;
  const when = new Date().toLocaleTimeString();
  const row = document.createElement("div"); row.className = "msg";
  row.innerHTML = `<div class="meta">${when} — ${label} (${(score*100).toFixed(1)}%)</div><div>${escapeHtml(text)}</div>`;
  feed.prepend(row);
  if ((label||'').toUpperCase().includes("NEG")) negCount++; else posCount++;
  barChart.data.datasets[0].data = [posCount, negCount]; barChart.update();
  lineChart.data.labels.push(when); lineChart.data.datasets[0].data.push(pos_score);
  if (lineChart.data.labels.length > MAX_POINTS) { lineChart.data.labels.shift(); lineChart.data.datasets[0].data.shift(); }
  lineChart.update();
});
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = textInput.value.trim(); if (!text) return;
  const res = await fetch("/ingest", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text }) });
  if (!res.ok) { const err = await res.json().catch(() => ({})); alert("Error: " + (err.error || res.statusText)); }
  textInput.value = "";
});
function escapeHtml(s){return s.replace(/[&<>"']/g,(c)=>({"&":"&amp;","<":"&lt;",">":"&gt;",""":"&quot;","'":"&#039;"}[c]))}
