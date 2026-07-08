const input = document.getElementById("imageInput");
const preview = document.getElementById("preview");

input.addEventListener("change", () => {

    const file = input.files[0];

    preview.src = URL.createObjectURL(file);

    preview.style.display = "block";

});

document.getElementById("predictBtn").addEventListener("click", async () => {

    const file = input.files[0];

    if (!file) {
        alert("Please upload an MRI image first.");
        return;
    }

    const formData = new FormData();

    formData.append("image", file);

    document.getElementById("loading").style.display = "block";
    document.getElementById("result").style.display = "none";

    try {

        const response = await fetch("/predict_mri", {

            method: "POST",

            body: formData

        });

        const data = await response.json();

        document.getElementById("loading").style.display = "none";

        document.getElementById("result").style.display = "block";

        document.getElementById("prediction").innerHTML =
            data.prediction;

        document.getElementById("confidence").innerHTML =
            data.confidence + "%";
            document.getElementById("recommendation").innerHTML =
    data.recommendation;

    }

    catch(error){

        alert("Server Error");

    }

});