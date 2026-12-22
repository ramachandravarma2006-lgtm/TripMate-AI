const form = document.getElementById("travelForm");
const resultDiv = document.getElementById("result");
const submitButton = form.querySelector('button[type="submit"]');

// Use the same origin when served by FastAPI (production & local),
// and fall back to localhost:8000 when opened via file:// or Live Server (5501).
const API_BASE =
    window.location.protocol === "file:" || window.location.port === "5501"
        ? "http://127.0.0.1:8000"
        : "";

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const trip = {
        source: document.getElementById("source").value,
        destination: document.getElementById("destination").value,
        days: Number(document.getElementById("days").value),
        budget: Number(document.getElementById("budget").value),
        travelers: Number(document.getElementById("travelers").value)
    };

    submitButton.disabled = true;
    resultDiv.innerHTML = `
        <div class="loading">
            <h2>✈️ Planning Your Trip...</h2>
            <p>Our four AI agents are working in parallel. This may take a few seconds.</p>
        </div>
    `;

    try {
        const response = await fetch(`${API_BASE}/plan-trip`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(trip)
        });

        if (!response.ok) {
            let message = "Server error: " + response.status;
            try {
                const errorData = await response.json();
                if (errorData && errorData.detail) {
                    message = errorData.detail;
                }
            } catch (_) {
                // Ignore non-JSON error responses
            }
            throw new Error(message);
        }

        const data = await response.json();

        function createCard(icon, title, content) {
            return `
                <section class="agent-card">
                    <h2>${icon} ${title}</h2>
                    <div class="agent-content">${formatText(content)}</div>
                </section>
            `;
        }
function formatText(value) {
    if (typeof value !== "string") {
        return "";
    }

    const html = marked.parse(value, {
        gfm: true,
        breaks: true
    });

    return DOMPurify.sanitize(html);
}

        resultDiv.innerHTML = `
            <div class="success-heading">
                <h1>🎉 Your Trip Plan is Ready!</h1>
                <p>${trip.source} → ${trip.destination}</p>
                <p>${trip.days} Days | ${trip.travelers} Travelers | Budget: ₹${trip.budget.toLocaleString("en-IN")}</p>
            </div>

            <div class="agent-grid">
                ${createCard("✈️", "Flight Agent", data.flight_details)}
                ${createCard("🏨", "Hotel Agent", data.hotel_details)}
                ${createCard("📍", "Itinerary Agent", data.itinerary)}
                ${createCard("💰", "Expense Agent", data.expense_report)}
            </div>
        `;

        resultDiv.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        resultDiv.innerHTML = `
            <div class="error-card">
                <h2>⚠️ Something went wrong</h2>
                <p>${error.message}</p>
                <p>Check whether your FastAPI backend is running.</p>
            </div>
        `;
    } finally {
        submitButton.disabled = false;
    }
});