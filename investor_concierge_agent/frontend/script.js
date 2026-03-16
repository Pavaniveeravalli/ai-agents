async function getInvestors(){

let data = {
startup: document.getElementById("startup").value,
industry: document.getElementById("industry").value,
stage: document.getElementById("stage").value,
location: document.getElementById("location").value
}

let res = await fetch("http://127.0.0.1:8000/investor-concierge",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify(data)
})

let result = await res.json()

let output = document.getElementById("output")

output.innerHTML = `<h2>Recommended Investor Clubs</h2>`

result.clubs.forEach(club => {

output.innerHTML += `
<div class="card">

<h3>${club.name}</h3>

<p><strong>Focus:</strong> ${club.focus}</p>

<p><strong>Location:</strong> ${club.location}</p>

<p><strong>Why Match:</strong> ${club.reason}</p>

<p><strong>Suggested Approach:</strong> ${club.approach}</p>

</div>
`
})

}