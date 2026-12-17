const userName = document.getElementById("userName");
const departmentLabel = document.getElementById("departmentLabel");
const documentList = document.getElementById("documentList");
const documentMessage = document.getElementById("documentMessage");

const uploadButton = document.getElementById("uploadButton");
const uploadArea = document.getElementById("uploadArea");
const fileInput = document.getElementById("fileInput");
const submitUpload = document.getElementById("submitUpload");
const cancelUpload = document.getElementById("cancelUpload");
const logoutButton = document.getElementById("logoutButton");

const adminDepartmentControl =
    document.getElementById("adminDepartmentControl");
const departmentSelector =
    document.getElementById("departmentSelector");

let currentDepartment = null;
let isAdmin = false;

function getApiBase() {
    return `/api/${currentDepartment.toLowerCase()}/files`;
}

async function loadDocuments() {
    try {
        const response = await fetch("/api/me");

        if (response.status === 401) {
            window.location.href = "/";
            return;
        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load account information.");
        }

        const user = data.user;

        userName.textContent = user.full_name;
        isAdmin = user.role === "it_admin";

        if (isAdmin) {
            adminDepartmentControl.style.display = "block";

            currentDepartment = "HR";
            departmentSelector.value = "HR";

        } else if (
            user.department_name === "HR" ||
            user.department_name === "Finance" ||
            user.department_name === "Operations" ||
            user.department_name === "Management" ||
            user.department_name === "IT"
        ) {
            currentDepartment = user.department_name;

        } else {
            departmentLabel.textContent =
                user.department_name + " Department";

            documentList.innerHTML = "";
            showMessage(
                "Document management for your department has not been configured yet."
            );

            uploadButton.style.display = "none";
            return;
        }

        updateDepartmentLabel();
        await fetchDocuments();

    } catch (error) {
        showMessage(error.message);
    }
}

function updateDepartmentLabel() {
    departmentLabel.textContent =
        "Viewing " + currentDepartment + " Department";
}

async function fetchDocuments() {
    documentList.innerHTML = `
        <tr><td colspan="2">Loading documents...</td></tr>
    `;

    try {
        const apiBase = getApiBase();
        const response = await fetch(apiBase);
        const data = await response.json();

        if (response.status === 401) {
            window.location.href = "/";
            return;
        }

        if (!response.ok) {
            throw new Error(data.message || "Unable to load documents.");
        }

        documentList.innerHTML = "";

        if (data.files.length === 0) {
            documentList.innerHTML = `
                <tr>
                    <td colspan="2">No documents available.</td>
                </tr>
            `;
            return;
        }

        data.files.forEach(file => {
            const row = document.createElement("tr");

            const nameCell = document.createElement("td");
            nameCell.textContent = file.name;

            const actionCell = document.createElement("td");
            const downloadLink = document.createElement("a");

            downloadLink.textContent = "Download";
            downloadLink.href =
                apiBase + "/" + encodeURIComponent(file.name);

            actionCell.appendChild(downloadLink);
            row.appendChild(nameCell);
            row.appendChild(actionCell);

            documentList.appendChild(row);
        });

    } catch (error) {
        showMessage(error.message);
    }
}

if (departmentSelector) {
    departmentSelector.addEventListener("change", async () => {
        currentDepartment = departmentSelector.value;
        updateDepartmentLabel();
        showMessage("");
        uploadArea.style.display = "none";
        fileInput.value = "";

        await fetchDocuments();
    });
}

uploadButton.addEventListener("click", () => {
    uploadArea.style.display = "block";
});

cancelUpload.addEventListener("click", () => {
    uploadArea.style.display = "none";
    fileInput.value = "";
});

submitUpload.addEventListener("click", async () => {
    const file = fileInput.files[0];

    if (!file) {
        showMessage("Please select a document first.");
        return;
    }

    if (file.size > 5 * 1024 * 1024) {
        showMessage("File size must not exceed 5 MB.");
        return;
    }

    const reader = new FileReader();

    reader.onload = async () => {
        const base64Content = reader.result.split(",")[1];

        submitUpload.disabled = true;
        submitUpload.textContent = "Uploading...";

        try {
            const response = await fetch(getApiBase(), {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    filename: file.name,
                    content: base64Content
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.message || "Upload failed.");
            }

            showMessage("Document uploaded successfully.");
            fileInput.value = "";
            uploadArea.style.display = "none";

            await fetchDocuments();

        } catch (error) {
            showMessage(error.message);
        } finally {
            submitUpload.disabled = false;
            submitUpload.textContent = "Upload";
        }
    };

    reader.onerror = () => {
        showMessage("Unable to read the selected file.");
    };

    reader.readAsDataURL(file);
});

function showMessage(message) {
    documentMessage.textContent = message;
}

logoutButton.addEventListener("click", async () => {
    await fetch("/api/logout", { method: "POST" });
    window.location.href = "/";
});

loadDocuments();
