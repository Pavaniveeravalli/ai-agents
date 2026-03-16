async function analyzeStartup() {

let data = {
    startup_name: document.getElementById("name").value,
    sector: document.getElementById("sector").value,
    stage: document.getElementById("stage").value,
    revenue: parseInt(document.getElementById("revenue").value),
    team_size: parseInt(document.getElementById("team").value),
    pitch_summary: document.getElementById("pitch").value
};

try {

    let response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    let result = await response.json();

    let resultBox = document.getElementById("result-box");
    resultBox.innerHTML = "";

    if(result.detail){
        resultBox.innerHTML = "<p style='color:red'>" + JSON.stringify(result.detail) + "</p>";
        return;
    }

    if(result.strengths){
        let strengthCard = document.createElement("div");
        strengthCard.className = "card";
        strengthCard.innerHTML =
        `<h3>Strength Signals</h3>
        <ul>${result.strengths.map(i => `<li>${i}</li>`).join("")}</ul>`;
        resultBox.appendChild(strengthCard);
    }

    if(result.risks){
        let riskCard = document.createElement("div");
        riskCard.className = "card risk";
        riskCard.innerHTML =
        `<h3>Risk Signals</h3>
        <ul>${result.risks.map(i => `<li>${i}</li>`).join("")}</ul>`;
        resultBox.appendChild(riskCard);
    }

    if(result.missing_info){
        let missingCard = document.createElement("div");
        missingCard.className = "card missing";
        missingCard.innerHTML =
        `<h3>Missing Information</h3>
        <ul>${result.missing_info.map(i => `<li>${i}</li>`).join("")}</ul>`;
        resultBox.appendChild(missingCard);
    }

    if(result.risk_level){
        let levelCard = document.createElement("div");
        levelCard.className = "card";
        levelCard.innerHTML =
        `<h3>Investor Risk Level</h3>
        <p><strong>${result.risk_level}</strong></p>`;
        resultBox.appendChild(levelCard);
    }

} catch (error) {
    console.error(error);
    alert("Failed to fetch. Check backend.");
}

}