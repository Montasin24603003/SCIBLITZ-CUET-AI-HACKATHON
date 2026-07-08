const form = document.getElementById("uploadForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const formData = new FormData(form);

    const response = await fetch("/predict_xray", {

        method: "POST",

        body: formData

    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `

        <div class="card mt-3 shadow">

            <div class="card-body">

                <h3>${data.prediction}</h3>

                <h5>Confidence: ${data.confidence}%</h5>

                <p>${data.recommendation}</p>

            </div>

        </div>

    `;

});