 const users = [
        
        { id: 1, name: "John", role: "Investor", company: "Angel Fund", interests: ["B2B SaaS", "AI"] },
        { id: 2, name: "Ravi", role: "Backend Developer", company: "TechLabs", interests: ["AI", "Fintech"] },
        { id: 3, name: "Sneha", role: "Founder", company: "HealthTechX", interests: ["HealthTech", "Startups"] },
        { id: 4, name: "Arjun", role: "Mentor", company: "Startup Hub", interests: ["GTM", "B2B SaaS"] },
        { id: 5, name: "Pavani", role: "Frontend Developer", company: "PitchMatter", interests: ["AI", "Startups"] }
    ];

    function renderUsers() {
        const sel1 = document.getElementById("user1");
        const sel2 = document.getElementById("user2");

        users.forEach(u => {
            const opt1 = document.createElement("option");
            opt1.value = u.id;
            opt1.textContent = u.name;
            sel1.appendChild(opt1);

            const opt2 = document.createElement("option");
            opt2.value = u.id;
            opt2.textContent = u.name;
            sel2.appendChild(opt2);
        });
    }

    // AI Style Intro Generator (Simulated AI logic)
    function generateIntro() {
        const user1Id = document.getElementById("user1").value;
        const user2Id = document.getElementById("user2").value;

        if (user1Id === user2Id) {
            alert("Select two different users");
            return;
        }

        const u1 = users.find(u => u.id == user1Id);
        const u2 = users.find(u => u.id == user2Id);

        const commonInterests = u1.interests.filter(i =>
            u2.interests.includes(i)
        );

        let aiReason;

        if (commonInterests.length > 0) {
            aiReason = `I noticed you both share a strong interest in ${commonInterests.join(", ")}, which could create meaningful collaboration opportunities.`;
        } else {
            aiReason = `Given your respective roles in ${u1.role} and ${u2.role}, there seems to be a strong potential for value exchange and strategic alignment.`;
        }

        const introMessage = 
`Hi ${u2.name},

I hope you're doing well.

I'd love to introduce you to ${u1.name}, who is currently working as a ${u1.role} at ${u1.company}. 

${aiReason}

I believe this connection could spark interesting conversations and possibly lead to impactful collaboration.

Warm regards,  
Warm Intro Agent 🤝`;

        document.getElementById("introMessage").innerText = introMessage;
    }

    renderUsers();