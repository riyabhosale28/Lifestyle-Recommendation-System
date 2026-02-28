document.getElementById("lifestyleForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const data = {
        age: Number(age.value),
        gender: Number(gender.value),
        occupation: Number(occupation.value),
        device: Number(device.value),
        phone: Number(phone.value),
        social: Number(social.value),
        apps: Number(apps.value),
        sleep: Number(sleep.value),
        caffeine: Number(caffeine.value),
        weekend: Number(weekend.value),
        productivity: Number(productivity.value)
    };

    const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("stressLevel").innerText =
        `Predicted Stress Level:  ${result.stress_level} (${result.stress_label})`;

    const list = document.getElementById("recommendations");
    list.innerHTML = "";

    result.recommendations.forEach(tip => {
        const li = document.createElement("li");
        li.innerText = tip;
        list.appendChild(li);
    });

    document.getElementById("result").style.display = "block";
});