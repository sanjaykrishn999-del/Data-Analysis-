const state = { datasetPage: 1, datasetLimit: 25, datasetRows: [], activeConversation: null, charts: {} };

async function api(path, options) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error((await response.json().catch(() => ({error: response.statusText}))).error);
  return response.json();
}

function metric(label, value) {
  return `<div class="metric"><span>${label}</span><strong>${value}</strong></div>`;
}

function navigate(page) {
  document.querySelectorAll(".page").forEach(section => section.classList.remove("active"));
  document.querySelectorAll(".nav-item").forEach(button => button.classList.toggle("active", button.dataset.page === page));
  document.getElementById(page).classList.add("active");
  const titles = {overview:"Overview",dataset:"Dataset Explorer",quality:"Data Quality",preprocessing:"Preprocessing",eda:"Exploratory Analysis",churn:"Churn Analysis",ml:"Machine Learning",insights:"Business Insights",documentation:"Documentation",workspace:"Project Workspace"};
  document.getElementById("page-title").textContent = titles[page];
  if (page === "workspace") loadConversations();
}

document.querySelectorAll(".nav-item").forEach(button => button.addEventListener("click", () => navigate(button.dataset.page)));

document.getElementById("theme-toggle").addEventListener("click", () => document.body.classList.toggle("dark"));

async function loadOverview() {
  const [stats, churn, contract] = await Promise.all([
    api("/api/dataset/stats"),
    api("/api/distribution/Churn"),
    api("/api/distribution/Contract"),
  ]);
  document.getElementById("overview-metrics").innerHTML =
    metric("Total Customers", stats.row_count.toLocaleString()) +
    metric("Churned Customers", stats.churn_counts.Yes.toLocaleString()) +
    metric("Retained Customers", stats.churn_counts.No.toLocaleString()) +
    metric("Churn Rate", `${(stats.churn_counts.Yes / stats.row_count * 100).toFixed(2)}%`) +
    metric("Average Monthly Charges", `$${stats.average_monthly_charges}`) +
    metric("Average Tenure", `${stats.average_tenure} months`);

  renderPie("overview-churn-chart", Object.keys(churn.counts), Object.values(churn.counts), ["#36a2eb", "#ef6c00"]);
  renderBar("overview-contract-chart", Object.keys(contract.counts), Object.values(contract.counts), "#2563eb");
}

function renderBar(id, labels, values, color) {
  const canvas = document.getElementById(id);
  if (!canvas) return;
  if (state.charts[id]) state.charts[id].destroy();
  state.charts[id] = new Chart(canvas, {type:"bar", data:{labels,datasets:[{data:values,backgroundColor:color}]}, options:{responsive:true,plugins:{legend:{display:false}}}});
}

function renderPie(id, labels, values, colors) {
  const canvas = document.getElementById(id);
  if (!canvas) return;
  if (state.charts[id]) state.charts[id].destroy();
  state.charts[id] = new Chart(canvas, {type:"doughnut", data:{labels,datasets:[{data:values,backgroundColor:colors}]}, options:{responsive:true}});
}

async function loadDataset() {
  const data = await api(`/api/dataset/preview?page=${state.datasetPage}&limit=${state.datasetLimit}`);
  state.datasetRows = data.rows;
  const thead = document.querySelector("#dataset-table thead");
  const tbody = document.querySelector("#dataset-table tbody");
  if (!data.rows.length) { thead.innerHTML = ""; tbody.innerHTML = "<tr><td>No rows</td></tr>"; return; }
  thead.innerHTML = `<tr>${Object.keys(data.rows[0]).map(key => `<th data-key="${key}">${key}</th>`).join("")}</tr>`;
  tbody.innerHTML = data.rows.map(row => `<tr>${Object.values(row).map(value => `<td>${value ?? ""}</td>`).join("")}</tr>`).join("");
  document.getElementById("dataset-page").textContent = `Page ${data.page}`;
  document.querySelectorAll("#dataset-table th").forEach(th => th.onclick = () => {
    const key = th.dataset.key;
    state.datasetRows.sort((a,b) => String(a[key]).localeCompare(String(b[key]), undefined, {numeric:true}));
    tbody.innerHTML = state.datasetRows.map(row => `<tr>${Object.values(row).map(value => `<td>${value ?? ""}</td>`).join("")}</tr>`).join("");
  });
}

document.getElementById("dataset-search").addEventListener("input", event => {
  const term = event.target.value.toLowerCase();
  document.querySelectorAll("#dataset-table tbody tr").forEach(row => row.hidden = !row.textContent.toLowerCase().includes(term));
});
document.getElementById("dataset-limit").addEventListener("change", event => { state.datasetLimit = Number(event.target.value); state.datasetPage = 1; loadDataset(); });
document.getElementById("dataset-prev").addEventListener("click", () => { state.datasetPage = Math.max(1,state.datasetPage-1); loadDataset(); });
document.getElementById("dataset-next").addEventListener("click", () => { state.datasetPage += 1; loadDataset(); });

async function loadQuality() {
  const quality = await api("/api/data-quality");
  document.getElementById("quality-metrics").innerHTML =
    metric("Source Rows", quality.source_rows) +
    metric("Duplicate Records", quality.duplicate_records) +
    metric("Blank TotalCharges", quality.blank_total_charges) +
    metric("Processed Rows", quality.processed_rows);
  document.getElementById("quality-details").textContent = JSON.stringify(quality, null, 2);
}

async function loadPreprocessing() {
  const data = await api("/api/preprocessing");
  document.getElementById("preprocessing-metrics").innerHTML =
    metric("Source Rows", data.source_rows) +
    metric("Output Rows", data.output_rows) +
    metric("Output Columns", data.output_columns) +
    metric("Blank Values Filled", data.missing_values.filled_zero_tenure_total_charges);
  document.getElementById("preprocessing-details").textContent = JSON.stringify(data, null, 2);
}

async function loadEDA() {
  const data = await api("/api/eda");
  document.getElementById("eda-chart-list").innerHTML = data.charts.map((chart,index) =>
    `<div class="card"><strong>${index+1}. ${chart.title}</strong><span>${chart.business_question}</span></div>`
  ).join("");
  document.getElementById("eda-observations").innerHTML = `<pre>${JSON.stringify({overall_churn_rate_percent:data.overall_churn_rate_percent, segmentation:data.segmentation},null,2)}</pre>`;
}

async function loadChurn() {
  const data = await api("/api/churn/stats");
  renderBar("contract-churn-chart", Object.keys(data.by_contract), Object.values(data.by_contract), "#ef6c00");
  renderBar("payment-churn-chart", Object.keys(data.by_payment_method), Object.values(data.by_payment_method), "#2563eb");
}

async function loadML() {
  const data = await api("/api/model/evaluation");
  document.querySelector("#model-table tbody").innerHTML = Object.entries(data.models).map(([name,metrics]) =>
    `<tr><td>${name}</td><td>${metrics.accuracy}</td><td>${metrics.precision}</td><td>${metrics.recall}</td><td>${metrics.f1_score}</td><td>${metrics.roc_auc}</td></tr>`
  ).join("");
}

document.getElementById("prediction-form").addEventListener("submit", async event => {
  event.preventDefault();
  const form = new FormData(event.target);
  const features = Object.fromEntries(form.entries());
  features.tenure = Number(features.tenure);
  features.MonthlyCharges = Number(features.MonthlyCharges);
  const result = await api("/api/model/predict", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({features})});
  document.getElementById("prediction-result").textContent = `Prediction: ${result.prediction} — churn probability ${result.churn_probability}`;
});

async function loadInsights() {
  const data = await api("/api/insights");
  document.getElementById("insight-metrics").innerHTML =
    metric("Overall Churn", `${data.overall_churn_rate_percent}%`) +
    metric("Best Model", data.best_model.name) +
    metric("Best ROC-AUC", data.best_model.roc_auc) +
    metric("EDA Charts", data.eda_chart_count);
  document.getElementById("insight-details").innerHTML =
    `<h3>Investigate</h3><ul>${data.risk_factors.map(item => `<li>${item}</li>`).join("")}</ul>` +
    `<h3>Recommendations</h3><ul>${data.recommendations.map(item => `<li>${item}</li>`).join("")}</ul>`;
}

async function loadConversations(search="") {
  const conversations = await api(`/api/conversations${search ? `?search=${encodeURIComponent(search)}` : ""}`);
  document.getElementById("conversation-items").innerHTML = conversations.map(item =>
    `<div class="conversation-item" data-id="${item.id}"><strong>${item.title}</strong><br><small>${item.milestone}</small></div>`
  ).join("");
  document.querySelectorAll(".conversation-item").forEach(item => item.onclick = () => openConversation(Number(item.dataset.id)));
}

async function openConversation(id) {
  state.activeConversation = id;
  const data = await api(`/api/conversations/${id}`);
  document.getElementById("chat-title").textContent = data.conversation.title;
  document.getElementById("chat-messages").innerHTML = data.messages.map(message =>
    `<div class="message ${message.role === "user" ? "user" : ""}"><small>${message.role}</small><div>${message.content}</div></div>`
  ).join("");
  document.getElementById("chat-messages").scrollTop = document.getElementById("chat-messages").scrollHeight;
}

document.getElementById("new-conversation").addEventListener("click", async () => {
  const title = prompt("Discussion title:");
  if (!title) return;
  const created = await api("/api/conversations", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({milestone:"General",title})});
  await loadConversations();
  openConversation(created.id);
});
document.getElementById("conversation-search").addEventListener("input", event => loadConversations(event.target.value));
document.getElementById("chat-form").addEventListener("submit", async event => {
  event.preventDefault();
  if (!state.activeConversation) { alert("Create or select a discussion first."); return; }
  const input = document.getElementById("chat-input");
  const content = input.value.trim();
  if (!content) return;
  await api(`/api/conversations/${state.activeConversation}/messages`, {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({role:"user",content})});
  input.value = "";
  openConversation(state.activeConversation);
});

Promise.all([loadOverview(), loadDataset(), loadQuality(), loadPreprocessing(), loadEDA(), loadChurn(), loadML(), loadInsights()])
  .catch(error => console.error(error));
