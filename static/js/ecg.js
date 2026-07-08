const form = document.getElementById("uploadForm");

form.addEventListener("submit", async function(e){

    e.preventDefault();

    const formData = new FormData(form);

    const response = await fetch("/predict_ecg",{

        method:"POST",

        body:formData

    });

    const data = await response.json();

    document.getElementById("result").innerHTML=`

    <h3>${data.prediction}</h3>

    <h4>${data.confidence}%</h4>

    <p>${data.recommendation}</p>

    `;
});