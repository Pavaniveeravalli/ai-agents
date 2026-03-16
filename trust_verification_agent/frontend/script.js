document.getElementById("verifyBtn").addEventListener("click", async () => {
    const text = document.getElementById("textInput").value;
    if (!text) return alert("Enter some text!");

    const response = await fetch("http://127.0.0.1:8000/verify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text_to_verify: text })
    });

    const data = await response.json();
    document.getElementById("result").innerText = 
        `Credibility Score: ${data.credibility_score}\nReason: ${data.reason}\nConfidence Level: ${data.confidence_level}`;
});