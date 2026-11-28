const local = document.querySelector("#local");
const cloud = document.querySelector("#cloud");
const grid = document.querySelector("#grid");
const label = document.querySelector("#pair");
const note = document.querySelector("#foot");

function draw(tables) {
  const title = local.value + " + " + cloud.value;
  const { columns, rows } = tables[title];
  const header = document.createElement("tr");
  for (const column of columns) {
    const th = document.createElement("th");
    th.scope = "col";
    th.textContent = column;
    header.append(th);
  }
  grid.tHead.replaceChildren(header);
  const body = rows.map(row => {
    const tr = document.createElement("tr");
    if (row[0] === "Ours") tr.className = "ours";
    if (row[0] === "All Cloud") tr.className = "reference-end";
    row.forEach((value, i) => {
      const cell = document.createElement(i === 0 ? "th" : "td");
      if (i === 0) cell.scope = "row";
      cell.textContent = value;
      tr.append(cell);
    });
    return tr;
  });
  grid.tBodies[0].replaceChildren(...body);
  label.textContent = title;
  note.textContent = "Cloud API charges in USD. MuSiQue uses four local passages and eight cloud passages." +
    (cloud.value === "LongCat-2.5" ? " † Recorded charges only. Some requests lack billing data." : "");
}

fetch("results.json").then(response => {
  if (!response.ok) throw Error("Could not load paper tables");
  return response.json();
}).then(tables => {
  draw(tables);
  for (const field of [local, cloud]) field.addEventListener("change", () => draw(tables));
}).catch(() => { label.textContent = "Please open the full paper tables using the link above."; });
