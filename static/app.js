const form = document.getElementById("userForm");
const formTitle = document.getElementById("formTitle");
const formMessage = document.getElementById("formMessage");
const tableMessage = document.getElementById("tableMessage");
const usersTable = document.getElementById("usersTable");
const searchInput = document.getElementById("search");
const userIdInput = document.getElementById("userId");
const cancelEditButton = document.getElementById("cancelEdit");
const saveButton = document.getElementById("saveButton");
const showCreateButton = document.getElementById("showCreate");
const userCount = document.getElementById("userCount");

function escapeHtml(value) {
    const element = document.createElement("div");
    element.textContent = value;
    return element.innerHTML;
}

function setMessage(element, text, type = "") {
    element.textContent = text;
    element.className = `message ${type}`.trim();
}

async function apiRequest(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {}),
        },
    });

    const body = await response.json().catch(() => ({ detail: "An unexpected error occurred." }));
    if (!response.ok) {
        throw new Error(typeof body.detail === "string" ? body.detail : "The request failed.");
    }
    return body;
}

async function loadUsers(search = "") {
    try {
        setMessage(tableMessage, "Loading users...");
        const query = search ? `?search=${encodeURIComponent(search)}` : "";
        const users = await apiRequest(`/api/users${query}`);

        if (users.length === 0) {
            usersTable.innerHTML = "";
            userCount.textContent = "0";
            setMessage(tableMessage, "No users found.");
            return;
        }

        userCount.textContent = String(users.length);
        usersTable.innerHTML = users.map((user) => `
            <tr>
                <td><span class="id-text">#${user.id}</span></td>
                <td>
                    <div class="name-cell">
                        <span class="avatar">${escapeHtml(user.firstname.charAt(0).toUpperCase())}</span>
                        <strong>${escapeHtml(user.firstname)}</strong>
                    </div>
                </td>
                <td>${escapeHtml(user.lastname)}</td>
                <td><a class="email-link" href="mailto:${escapeHtml(user.emailid)}">${escapeHtml(user.emailid)}</a></td>
                <td>
                    <button class="action-button edit" type="button" data-action="edit" data-id="${user.id}">Edit</button>
                    <button class="action-button delete" type="button" data-action="delete" data-id="${user.id}">Delete</button>
                </td>
            </tr>
        `).join("");
        setMessage(tableMessage, `${users.length} user(s) displayed.`);
    } catch (error) {
        setMessage(tableMessage, error.message, "error");
    }
}

function resetForm() {
    form.reset();
    userIdInput.value = "";
    document.getElementById("password").placeholder = "";
    formTitle.textContent = "Create User";
    saveButton.textContent = "Create User";
    cancelEditButton.hidden = true;
    setMessage(formMessage, "");
}

async function editUser(userId) {
    try {
        const user = await apiRequest(`/api/users/${userId}`);
        userIdInput.value = user.id;
        document.getElementById("firstname").value = user.firstname;
        document.getElementById("lastname").value = user.lastname;
        document.getElementById("emailid").value = user.emailid;
        document.getElementById("password").value = "";
        document.getElementById("password").placeholder = "Enter a new password";
        formTitle.textContent = "Edit User";
        saveButton.textContent = "Update User";
        cancelEditButton.hidden = false;
        setMessage(formMessage, "");
        document.getElementById("firstname").focus();
    } catch (error) {
        setMessage(formMessage, error.message, "error");
    }
}

async function deleteUser(userId) {
    if (!window.confirm("Delete this user?")) {
        return;
    }

    try {
        await apiRequest(`/api/users/${userId}`, { method: "DELETE" });
        if (userIdInput.value === String(userId)) {
            resetForm();
        }
        setMessage(tableMessage, "User deleted.", "success");
        await loadUsers(searchInput.value.trim());
    } catch (error) {
        setMessage(tableMessage, error.message, "error");
    }
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const payload = {
        firstname: document.getElementById("firstname").value,
        lastname: document.getElementById("lastname").value,
        emailid: document.getElementById("emailid").value,
        password: document.getElementById("password").value,
    };
    const userId = userIdInput.value;

    try {
        saveButton.disabled = true;
        if (userId) {
            await apiRequest(`/api/users/${userId}`, {
                method: "PUT",
                body: JSON.stringify(payload),
            });
            setMessage(formMessage, "User updated.", "success");
        } else {
            await apiRequest("/api/users", {
                method: "POST",
                body: JSON.stringify(payload),
            });
            setMessage(formMessage, "User created.", "success");
        }
        resetForm();
        await loadUsers(searchInput.value.trim());
    } catch (error) {
        setMessage(formMessage, error.message, "error");
    } finally {
        saveButton.disabled = false;
    }
});

usersTable.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-action]");
    if (!button) {
        return;
    }

    const userId = Number(button.dataset.id);
    if (button.dataset.action === "edit") {
        editUser(userId);
    } else if (button.dataset.action === "delete") {
        deleteUser(userId);
    }
});

searchInput.addEventListener("input", () => {
    window.clearTimeout(searchInput.searchTimer);
    searchInput.searchTimer = window.setTimeout(
        () => loadUsers(searchInput.value.trim()),
        250,
    );
});

cancelEditButton.addEventListener("click", resetForm);
showCreateButton.addEventListener("click", () => {
    resetForm();
    document.getElementById("firstname").focus();
});

loadUsers();
