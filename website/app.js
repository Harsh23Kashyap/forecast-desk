"use strict";
const $ = (id) => document.getElementById(id);
const policies = [
  "global",
  "omega_nearest",
  "paper_family",
  "alphabetical",
  "random_expected",
];
const labels = {
  global: "Global ranking",
  omega_nearest: "Spectral neighbours",
  paper_family: "Paper-family rule",
  alphabetical: "Alphabetical control",
  random_expected: "Random expectation",
};
const colors = {
  global: "#344e68",
  omega_nearest: "#9c481d",
  paper_family: "#3c641f",
  alphabetical: "#725b80",
  random_expected: "#606c75",
};
let data,
  budget = 3,
  policy = "omega_nearest",
  current,
  timer;
const number = (v) => Number(v).toFixed(6);
function svg(tag, attrs, text) {
  const e = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
}
function stop() {
  clearInterval(timer);
  timer = undefined;
  $("sweep").textContent = "Play budget sweep";
}
function render() {
  if (!data) return;
  const base = $("dataset").value;
  current = data.records.find(
    (r) => r.base === base && r.budget === budget && r.policy === policy,
  );
  const rows = policies.map((p) =>
    data.records.find(
      (r) => r.base === base && r.budget === budget && r.policy === p,
    ),
  );
  document
    .querySelectorAll("[data-budget]")
    .forEach((b) =>
      b.setAttribute(
        "aria-pressed",
        String(Number(b.dataset.budget) === budget),
      ),
    );
  document
    .querySelectorAll("[data-policy]")
    .forEach((b) =>
      b.setAttribute("aria-pressed", String(b.dataset.policy === policy)),
    );
  $("context").textContent =
    `${base} held out · supplied spectral score ${current.omega.toFixed(4)} · ${current.tasks.length} task${current.tasks.length === 1 ? "" : "s"} · ${budget} of 51 models`;
  const max = Math.max(...rows.map((r) => r.excess), 0.001) * 1.15;
  $("barPlot").replaceChildren();
  for (const tick of [0, max / 2, max]) {
    const x = 180 + (tick / max) * 420;
    $("barPlot").append(
      svg("line", {
        x1: x,
        x2: x,
        y1: 15,
        y2: 250,
        stroke: "#c2ced4",
        "stroke-dasharray": "3 5",
      }),
      svg(
        "text",
        {
          x,
          y: 277,
          "text-anchor": "middle",
          "font-size": 11,
          fill: "#4c606d",
        },
        tick.toFixed(3),
      ),
    );
  }
  rows.forEach((r, i) => {
    const y = 35 + i * 47;
    $("barPlot").append(
      svg(
        "text",
        { x: 0, y: y + 4, "font-size": 13, fill: "#172e3e" },
        labels[r.policy],
      ),
      svg("line", {
        x1: 180,
        x2: 180 + (r.excess / max) * 420,
        y1: y,
        y2: y,
        stroke: colors[r.policy],
        "stroke-width": r.policy === policy ? 7 : 3,
      }),
      svg("circle", {
        cx: 180 + (r.excess / max) * 420,
        cy: y,
        r: r.policy === policy ? 7 : 4,
        fill: colors[r.policy],
      }),
    );
  });
  $("barDesc").textContent = rows
    .map((r) => `${labels[r.policy]} excess ${number(r.excess)}`)
    .join(". ");
  const budgets = [1, 3, 5, 10],
    upper =
      Math.max(
        ...budgets.flatMap((k) =>
          policies.map((p) => data.summary.budgets[k][p].macro_excess),
        ),
      ) * 1.12;
  const x = (k) => 60 + ((k - 1) / 9) * 540,
    y = (v) => 235 - (v / upper) * 205;
  $("frontPlot").replaceChildren();
  for (const tick of [0, upper / 2, upper])
    $("frontPlot").append(
      svg("line", {
        x1: 60,
        x2: 600,
        y1: y(tick),
        y2: y(tick),
        stroke: "#c2ced4",
      }),
      svg(
        "text",
        {
          x: 50,
          y: y(tick) + 4,
          "text-anchor": "end",
          "font-size": 11,
          fill: "#4c606d",
        },
        tick.toFixed(3),
      ),
    );
  for (const k of budgets)
    $("frontPlot").append(
      svg(
        "text",
        {
          x: x(k),
          y: 268,
          "text-anchor": "middle",
          "font-size": 12,
          fill: "#172e3e",
        },
        String(k),
      ),
    );
  $("frontPlot").append(
    svg("line", {
      x1: x(budget),
      x2: x(budget),
      y1: 20,
      y2: 235,
      stroke: "#172e3e",
      "stroke-dasharray": "3 5",
    }),
  );
  for (const p of policies) {
    const points = budgets
      .map((k) => `${x(k)},${y(data.summary.budgets[k][p].macro_excess)}`)
      .join(" ");
    $("frontPlot").append(
      svg("polyline", {
        points,
        fill: "none",
        stroke: colors[p],
        "stroke-width": p === policy ? 4 : 2,
        "stroke-dasharray": p === "random_expected" ? "6 4" : "0",
      }),
    );
    for (const k of budgets)
      $("frontPlot").append(
        svg("circle", {
          cx: x(k),
          cy: y(data.summary.budgets[k][p].macro_excess),
          r: k === budget && p === policy ? 7 : 3,
          fill: colors[p],
        }),
      );
  }
  $("frontDesc").textContent = policies
    .map(
      (p) =>
        `${labels[p]}: ${budgets.map((k) => `${k} models ${number(data.summary.budgets[k][p].macro_excess)}`).join(", ")}`,
    )
    .join(". ");
  $("policy-title").textContent = labels[policy];
  $("excess").textContent = number(current.excess);
  $("selection-note").textContent =
    policy === "random_expected"
      ? "Expected opportunity across 100 fixed pseudorandom orderings. This is not one chosen shortlist."
      : `Training-only selection. All tasks from ${base} were withheld from ranking.`;
  $("models").replaceChildren();
  if (current.selected)
    for (const m of current.selected) {
      const li = document.createElement("li");
      li.textContent = `${m} · ${data.taxonomy[m]} · mean saved sMAPE ${number(current.tasks.reduce((sum, t) => sum + t.selected_errors[m], 0) / current.tasks.length)}`;
      $("models").append(li);
    }
  const global = rows[0].excess,
    diff = current.excess - global;
  $("comparison").textContent =
    policy === "global"
      ? "Reference: learned from all other base datasets."
      : Math.abs(diff) <= 1e-12
        ? "Ties global within numerical tolerance on this dataset."
        : `${diff < 0 ? "Lower" : "Higher"} than global by ${number(Math.abs(diff))} on this dataset.`;
  $("tasks").replaceChildren();
  for (const t of current.tasks) {
    const tr = document.createElement("tr");
    for (const value of [
      t.task,
      number(t.oracle),
      number(t.retained),
      number(t.retained - t.oracle),
    ]) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.append(td);
    }
    $("tasks").append(tr);
  }
  $("fold").textContent =
    policy === "omega_nearest"
      ? `Five training neighbours, in order: ${current.neighbours.join(", ")}. They exclude ${base}. Scores rank each model by its within-task error rank, averaged equally across tasks within a base and then across these five bases.`
      : policy === "paper_family"
        ? `Training global rank, restricted by the held-out spectral score: above 0.5 favours zero-shot; below 0.4 favours statistical and deep-learning; the middle uses the full pool. ${current.family_fallback} models required a global fallback to fill this budget.`
        : policy === "random_expected"
          ? "Model names are ordered by a fixed SHA-256 key for each of 100 seeds. The displayed value averages the best saved error retained by those subsets. No best seed is selected."
          : "Global uses equal-base training averages of within-task model ranks. Alphabetical uses fixed model-name order without learning. Neither uses this held-out dataset’s errors to build its shortlist.";
}
$("dataset").onchange = () => {
  stop();
  render();
};
for (const b of document.querySelectorAll("[data-budget]"))
  b.onclick = () => {
    stop();
    budget = Number(b.dataset.budget);
    render();
  };
for (const b of document.querySelectorAll("[data-policy]"))
  b.style.borderBottom = `4px solid ${colors[b.dataset.policy]}`;
for (const b of document.querySelectorAll("[data-policy]"))
  b.onclick = () => {
    policy = b.dataset.policy;
    render();
  };
$("sweep").onclick = () => {
  if (timer) {
    stop();
    return;
  }
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
    budget = [1, 3, 5, 10][([1, 3, 5, 10].indexOf(budget) + 1) % 4];
    render();
    return;
  }
  let n = 0;
  budget = 1;
  render();
  $("sweep").textContent = "Pause budget sweep";
  timer = setInterval(() => {
    n++;
    budget = [1, 3, 5, 10][n];
    render();
    if (n === 3) stop();
  }, 1600);
};
document.addEventListener("visibilitychange", () => {
  if (document.hidden) stop();
});
new IntersectionObserver((entries) => {
  if (!entries[0].isIntersecting) stop();
}).observe($("budgets"));
try {
  $("note").value = localStorage.getItem("forecast-desk-note") || "";
} catch {
  $("saved").textContent =
    "Device storage unavailable; include your memo in a download.";
}
$("note").oninput = () => {
  try {
    localStorage.setItem("forecast-desk-note", $("note").value);
    $("saved").textContent = "Saved on this device.";
  } catch {
    $("saved").textContent =
      "Could not save locally. Download to keep your memo.";
  }
};
function save(name, content, type) {
  const u = URL.createObjectURL(new Blob([content], { type }));
  const a = document.createElement("a");
  a.href = u;
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(u), 1000);
}
$("json").onclick = () =>
  save(
    "forecast-desk-review.json",
    JSON.stringify(
      {
        source_revision: data.source_revision,
        endpoint:
          "Best saved error in shortlist; separate validation winner untested",
        selection: current,
        memo: $("note").value,
      },
      null,
      2,
    ),
    "application/json",
  );
const quote = (s) => '"' + String(s).replaceAll('"', '""') + '"';
$("csv").onclick = () => {
  const rows = [
    [
      "task",
      "oracle_saved_smape",
      "retained_saved_smape",
      "excess",
      "policy",
      "budget",
    ],
    ...current.tasks.map((t) => [
      t.task,
      t.oracle,
      t.retained,
      t.retained - t.oracle,
      current.policy,
      current.budget,
    ]),
  ];
  save(
    "forecast-desk-tasks.csv",
    rows.map((r) => r.map(quote).join(",")).join("\n") + "\n",
    "text/csv",
  );
};
async function load() {
  $("retry").hidden = true;
  $("status").hidden = false;
  $("status").textContent = "Loading and verifying saved evidence…";
  $("work").hidden = true;
  try {
    const [r, p] = await Promise.all([
      fetch("data.json"),
      fetch("data-pin.json"),
    ]);
    if (!r.ok || !p.ok) throw Error("Saved evidence could not be loaded.");
    const bytes = await r.arrayBuffer(),
      pin = await p.json();
    const hash = Array.from(
      new Uint8Array(await crypto.subtle.digest("SHA-256", bytes)),
    )
      .map((v) => v.toString(16).padStart(2, "0"))
      .join("");
    if (hash !== pin.sha256) throw Error("Evidence checksum did not match.");
    data = JSON.parse(new TextDecoder().decode(bytes));
    if (data.records.length !== 540) throw Error("Incomplete study records.");
    $("dataset").replaceChildren();
    for (const base of [...new Set(data.records.map((r) => r.base))].sort())
      $("dataset").add(new Option(base.replaceAll("_", " "), base));
    render();
    $("status").hidden = true;
    $("work").hidden = false;
  } catch (e) {
    $("status").textContent =
      `${e.message} Retry to open the desk with verified evidence.`;
    $("retry").hidden = false;
  }
}
$("retry").onclick = load;
load();
