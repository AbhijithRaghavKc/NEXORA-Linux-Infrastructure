const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const username = document.getElementById("username").value.trim();
        const password = document.getElementById("password").value;

        const errorBox = document.getElementById("loginError");
        const loginButton = document.getElementById("loginButton");

        errorBox.textContent = "";
        loginButton.disabled = true;
        loginButton.textContent = "Signing in...";

        try {
            const response = await fetch("/api/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    username: username,
                    password: password
                })
            });

            const data = await response.json();

            if (!response.ok) {
                errorBox.textContent = data.message || "Login failed.";
                return;
            }

            window.location.href = "/dashboard";

        } catch (error) {
            errorBox.textContent = "Unable to connect to the server.";
        } finally {
            loginButton.disabled = false;
            loginButton.textContent = "Sign In";
        }
    });
}
// Dashboard functionality
const userName = document.getElementById("userName");

if (userName) {
    async function loadDashboard() {
        try {
            const response = await fetch("/api/me");

            if (response.status === 401) {
                window.location.href = "/";
                return;
            }

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.message || "Unable to load user details.");
            }

            document.getElementById("userName").textContent = data.user.full_name;
            document.getElementById("welcomeName").textContent = data.user.full_name;
            document.getElementById("userRole").textContent = data.user.role;
            document.getElementById("departmentName").textContent = data.user.department_name;
            document.getElementById("accountRole").textContent = data.user.role;

        } catch (error) {
            console.error("Dashboard error:", error);
        }
    }

    loadDashboard();

    // Logout functionality
    const logoutButton = document.getElementById("logoutButton");

    logoutButton.addEventListener("click", async function () {
        try {
            await fetch("/api/logout", {
                method: "POST"
            });

            window.location.href = "/";
        } catch (error) {
            console.error("Logout error:", error);
        }
    });
}
