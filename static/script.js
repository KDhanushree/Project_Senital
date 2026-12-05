async function updateDashboard() {
    try {
        const response = await fetch("/api/status");
        const data = await response.json();

        document.getElementById("totalSystems").textContent =
            data.total_systems;

        document.getElementById("activeSystems").textContent =
            data.active_systems;

        document.getElementById("threatAlerts").textContent =
            data.incident ? "03" : "00";

        document.getElementById("systemHealth").textContent =
            data.system_health + "%";
            const threatBox = document.getElementById("threatDetails");

if (data.incident) {
    threatBox.innerHTML = `
        <div class="alert">
            ⚠ ${data.incident.title}
            <br>
            Severity: ${data.incident.severity}
        </div>
        <div class="alert">
            Cause: ${data.incident.cause || "Analysis pending"}
        </div>
    `;
} else {
    threatBox.innerHTML = `
        <div class="alert">✓ No active incidents</div>
    `;
}
        document.getElementById("cpuUsage").textContent =
            data.cpu + "%";    
        document.getElementById("ramUsage").textContent =
            data.ram + "%"; 
        document.getElementById("diskUsage").textContent =
            data.disk + "%";    
       

    } catch (error) {
        console.error("Backend connection failed:", error);
    }
}

updateDashboard();
setInterval(updateDashboard, 5000);
async function analyzeIncident() {
    const response = await fetch("/api/analyze");
    const data = await response.json();

    updateDashboard();

    alert(
        data.incident
        ? data.incident.cause
        : data.message
    );
}
async function recoverSystem() {
    const response = await fetch("/api/recover");
    const data = await response.json();

    if (!response.ok) {
        alert(data.message);
        return;
    }

    await updateDashboard();

    alert("Demo Recovery Completed!");
}
async function verifyRecovery() {
    const response = await fetch("/api/verify");
    const data = await response.json();

    await updateDashboard();
    alert(data.message);
}