async function generate() {

const response = await fetch("http://127.0.0.1:8000/generate-outreach", {

method: "POST",

headers: {
"Content-Type": "application/json"
},

body: JSON.stringify({

startup_name: document.getElementById("startup").value,
product: document.getElementById("product").value,
target_industry: document.getElementById("industry").value,
target_role: document.getElementById("role").value,
goal: document.getElementById("goal").value

})

})

const data = await response.json()

document.getElementById("output").innerText =
"Subject:\n" + data.subject +
"\n\nEmail:\n" + data.email +
"\n\nLinkedIn Message:\n" + data.linkedin_message

}