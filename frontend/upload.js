document.addEventListener("DOMContentLoaded", () => {
    console.log("UPLOAD.JS LOADED");

    const uploadBtn = document.getElementById("uploadBtn");
    const fileInput = document.getElementById("fileInput");
    const langInput = document.getElementById("languageInput");
    const loading = document.getElementById("loading");
    const resultCard = document.getElementById("resultCard");
    const rawOutput = document.getElementById("rawOutput");
    const parsedOutput = document.getElementById("parsedOutput");
    const endpointInfo = document.getElementById("endpointInfo");
    const reviewBox = document.getElementById("reviewBox");

    uploadBtn.addEventListener("click", async () => {
        if (!fileInput.files.length) {
            alert("Select a file first");
            return;
        }

        loading.classList.remove("hidden");
        resultCard.classList.add("hidden");

        const formData = new FormData();
        formData.append("file", fileInput.files[0]);
        if (langInput.value.trim() !== "") {
            formData.append("language", langInput.value.trim());
        }

        try {
            const resp = await fetch("http://127.0.0.1:8000/review", {
                method: "POST",
                body: formData,
            });

            const data = await resp.json();

            rawOutput.textContent = JSON.stringify(data.raw_review, null, 2);
            parsedOutput.textContent = JSON.stringify(data.parsed_review, null, 2);

            if (data.parsed_review) {
                reviewBox.innerHTML = formatReview(data.parsed_review);
            } else {
                reviewBox.innerHTML = "<p>No structured review available.</p>";
            }

            endpointInfo.textContent = "Backend endpoint: /review (POST)";
            resultCard.classList.remove("hidden");

        } catch (err) {
            rawOutput.textContent = "Error calling backend: " + err;
            parsedOutput.textContent = "";
            reviewBox.innerHTML = "";
        }

        loading.classList.add("hidden");
    });
});

function formatReview(review) {
    let html = "";

    if (review.summary) {
        html += `<h3>Summary</h3><p>${review.summary}</p>`;
    }

    if (review.issues && review.issues.length > 0) {
        html += "<h3>Issues</h3><ul>";
        review.issues.forEach(issue => {
            html += `
                <li>
                    <strong>${issue.type.toUpperCase()}</strong> 
                    (<em>${issue.location}</em>)<br>
                    ${issue.description}<br>
                    <span style="color:#8e44ad;">Suggestion: ${issue.suggestion}</span>
                </li>
            `;
        });
        html += "</ul>";
    }

    if (review.suggestions) {
        html += "<h3>General Suggestions</h3><ul>";
        review.suggestions.forEach(s => {
            html += `<li>${s}</li>`;
        });
        html += "</ul>";
    }

    if (review.score) {
        html += `
            <h3>Score</h3>
            <p>Readability: ${review.score.readability}</p>
            <p>Maintainability: ${review.score.maintainability}</p>
            <p>Performance: ${review.score.performance}</p>
        `;
    }

    return html;
}
