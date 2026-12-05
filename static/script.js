// PROJECT SENTINEL - Main Dashboard Script

// API request helper
async function apiRequest(endpoint) {
    const response = await fetch(endpoint);

    if (!response.ok) {
        throw new Error("Server connection failed");
    }

    return await response.json();
}


// Update Dashboard
async function updateDashboard() {
    try {
        const data = await apiRequest("/api/status");

        // Resource Monitoring
        document.getElementById("cpuUsage").textContent =
            data.cpu + "%";

        document.getElementById("ramUsage").textContent =
            data.ram + "%";

        document.getElementById("diskUsage").textContent =
            data.disk + "%";

        // System Information
        document.getElementById("totalSystems").textContent =
            data.total_systems;

        document.getElementById("activeSystems").textContent =
            data.active_systems;

        document.getElementById("systemHealth").textContent =
            data.system_health + "%";

        // Threat Alerts
        const alerts = data.alerts || [];

        document.getElementById("threatAlerts").textContent =
            alerts.length;

        const alertBox = document.getElementById("alertDetails");

        if (alerts.length > 0) {
            alertBox.innerHTML = alerts
                .map(alert => `<div>⚠ ${alert}</div>`)
                .join("");
        } else {
            alertBox.textContent = "✓ All Systems Normal";
        }

        // System Status
        const statusElement = document.querySelector(".header .status");

        if (statusElement) {
            statusElement.textContent = "● " + data.status;
        }

        // Incident Information
        const threatBox = document.getElementById("threatDetails");

        if (data.incident) {
            threatBox.textContent =
                "⚠ " + data.incident.description;
        } else {
            threatBox.textContent =
                "✓ No active incidents reported";
        }

    } catch (error) {
        console.error("Dashboard Error:", error);

        const alertBox = document.getElementById("alertDetails");

        if (alertBox) {
            alertBox.textContent = "Unable to connect to server";
        }
    }
}


// Analyze Incident
async function analyzeIncident() {
    try {
        const data = await apiRequest("/api/analyze");

        document.getElementById("threatDetails").textContent =
            data.success ? data.analysis : data.message;

        loadHistory();

    } catch (error) {
        document.getElementById("threatDetails").textContent =
            "Analysis failed. Check server connection.";
    }
}


// Recovery Demonstration
async function recoverSystem() {
    try {
        const data = await apiRequest("/api/recover");

        document.getElementById("threatDetails").textContent =
            data.message;

        updateDashboard();
        loadHistory();

    } catch (error) {
        document.getElementById("threatDetails").textContent =
            "Recovery request failed.";
    }
}


// Verify Recovery
async function verifyRecovery() {
    try {
        const data = await apiRequest("/api/verify");

        document.getElementById("threatDetails").textContent =
            data.message;

        updateDashboard();
        loadHistory();

    } catch (error) {
        document.getElementById("threatDetails").textContent =
            "Verification failed.";
    }
}


// Load Activity History
async function loadHistory() {
    try {
        const history = await apiRequest("/api/history");

        const activityBox = document.getElementById("activity");

        if (!activityBox) return;

        activityBox.innerHTML = "<h3>Recent Activity</h3>";

        if (history.length === 0) {
            activityBox.innerHTML +=
                '<div class="alert">No activities recorded yet</div>';
            return;
        }

        history.forEach(item => {
            const entry = document.createElement("div");

            entry.className = "alert";
            entry.textContent =
                item.time + " - " + item.message;

            activityBox.appendChild(entry);
        });

    } catch (error) {
        console.error("History Error:", error);
    }
}


// Initialize Dashboard
document.addEventListener("DOMContentLoaded", function () {

    updateDashboard();
    loadHistory();

    // Refresh metrics every 3 seconds
    setInterval(updateDashboard, 3000);

});
