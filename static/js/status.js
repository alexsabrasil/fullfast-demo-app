async function checkHealth() {
    const element = document.getElementById("health");

    try {
        const response = await fetch("/health", {
            cache: "no-store"
        });

        const data = await response.json();

        element.textContent =
            response.ok && data.status === "healthy"
                ? "Healthy"
                : "Unhealthy";
    } catch {
        element.textContent = "Indisponível";
    }
}

checkHealth();
setInterval(checkHealth, 30000);
