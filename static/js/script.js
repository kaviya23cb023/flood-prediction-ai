document.addEventListener('DOMContentLoaded', () => {

    const form = document.getElementById('prediction-form');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');

    const resultSection = document.getElementById('result-section');
    const riskLevelEl = document.getElementById('risk-level');
    const riskIndicatorEl = document.getElementById('risk-indicator');
    const explanationEl = document.getElementById('explanation');
    const recommendationEl = document.getElementById('recommendation');
    const locationDisplay = document.getElementById('location-display');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Get values
        const location = document.getElementById('location').value.trim();
        const rainfall = document.getElementById('rainfall').value;
        const flood_history = document.getElementById('flood_history').value;

        console.log("Submitting:", location, rainfall, flood_history);

        // 🔥 Validation
        if (!location) {
            alert("Please enter a location");
            return;
        }

        if (!rainfall || rainfall <= 0) {
            alert("Please enter a valid rainfall value");
            return;
        }

        if (!flood_history) {
            alert("Please select flood history");
            return;
        }

        // UI Loading State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        submitBtn.disabled = true;
        submitBtn.style.opacity = "0.7";

        // Hide previous result
        resultSection.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    location: location,
                    rainfall: rainfall,
                    flood_history: flood_history
                })
            });

            let data;

            try {
                data = await response.json();
            } catch (err) {
                throw new Error("Invalid server response");
            }

            if (!response.ok) {
                throw new Error(data.error || "Something went wrong");
            }

            // 🔥 Emoji-based Risk Display
            let emoji = "⚠️";

            if (data.risk_level === "Safe") emoji = "🟢";
            else if (data.risk_level === "Warning") emoji = "🟡";
            else if (data.risk_level === "High Risk") emoji = "🔴";

            // Update UI
            riskLevelEl.textContent = `${emoji} ${data.risk_level}`;
            riskIndicatorEl.textContent = data.risk_level;
            explanationEl.textContent = data.explanation;
            recommendationEl.textContent = data.recommendation;

            // Show location
            if (locationDisplay) {
                locationDisplay.textContent = `📍 ${data.location || location}`;
            }

            // Apply theme
            applyTheme(data.color?.toLowerCase());

            // Show result
            resultSection.classList.remove('hidden');

            // Scroll for mobile
            if (window.innerWidth <= 480) {
                setTimeout(() => {
                    resultSection.scrollIntoView({ behavior: 'smooth', block: 'end' });
                }, 100);
            }

        } catch (error) {
            console.error('Error:', error);
            alert(error.message || "Server connection failed");
        } finally {
            // Reset Button
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
            submitBtn.disabled = false;
            submitBtn.style.opacity = "1";
        }
    });

    function applyTheme(colorString) {
        resultSection.classList.remove('theme-safe', 'theme-warning', 'theme-high-risk');

        if (colorString === 'green') {
            resultSection.classList.add('theme-safe');
        } else if (colorString === 'yellow') {
            resultSection.classList.add('theme-warning');
        } else if (colorString === 'red') {
            resultSection.classList.add('theme-high-risk');
        }
    }
});