const API = "http://127.0.0.1:8000";

async function loadTasks() {
    const response = await fetch(`${API}/tasks`);
    const data = await response.json();

    const list = document.getElementById("taskList");
    list.innerHTML = "";

    // Progress Counter
    const completed = data.filter(
        task => task.status === "Completed"
    ).length;

    document.getElementById("progress").innerText =
        `Completed ${completed} of ${data.length} Tasks`;

    data.forEach(task => {

        const li = document.createElement("li");

        li.innerHTML = `
    <div class="task-info">
        ${task.task_name}
        <span class="${
            task.status === "Completed"
                ? "completed"
                : "pending"
        }">
            (${task.status})
        </span>
    </div>

    <div class="button-group">

        <button
            class="complete-btn"
            onclick="completeTask(${task.id})"
        >
            ✓ Complete
        </button>

        <button
            class="delete-btn"
            onclick="deleteTask(${task.id})"
        >
            🗑 Delete
        </button>

    </div>
`;
        list.appendChild(li);
    });
}

async function addTask() {
    const task = document.getElementById("taskInput").value;

    if (!task) return;

    await fetch(
        `${API}/tasks/${encodeURIComponent(task)}`,
        {
            method: "POST"
        }
    );

    document.getElementById("taskInput").value = "";

    loadTasks();
}

async function completeTask(id) {
    await fetch(`${API}/tasks/${id}`, {
        method: "PUT"
    });

    loadTasks();
}

async function deleteTask(id) {
    await fetch(`${API}/tasks/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}

loadTasks();