const state = {
  view: "all",
  query: "",
  tasks: [],
  stats: { total: 0, completed: 0, pending: 0 },
  editingTask: null,
  editingOriginalDue: null,
  searchTimer: null,
  refreshToken: 0,
};

const els = {};
let confirmResolve = null;

function $(selector) {
  return document.querySelector(selector);
}

function $$(selector) {
  return Array.from(document.querySelectorAll(selector));
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (character) => {
    const replacements = {
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    };
    return replacements[character];
  });
}

function capitalize(value) {
  const text = String(value ?? "");
  if (!text) return "";
  return text.charAt(0).toUpperCase() + text.slice(1);
}

function isBlankTitle(title) {
  return String(title ?? "").trim() === "";
}

function displayTitle(title) {
  const text = String(title ?? "");
  if (text === "") return "(empty title)";
  if (text.trim() === "") return "(spaces-only title)";
  return text;
}

function shortText(value, limit = 140) {
  const text = String(value ?? "").replace(/\s+/g, " ").trim();
  if (text.length <= limit) return text;
  return text.slice(0, limit - 3) + "...";
}

function formatDate(value, fallback = "No date") {
  if (!value) return fallback;
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(value));
  if (!match) return String(value);
  const year = Number(match[1]);
  const month = Number(match[2]);
  const day = Number(match[3]);
  const parsed = new Date(year, month - 1, day);
  if (
    Number.isNaN(parsed.getTime()) ||
    parsed.getFullYear() !== year ||
    parsed.getMonth() !== month - 1 ||
    parsed.getDate() !== day
  ) {
    return String(value);
  }
  return new Intl.DateTimeFormat(undefined, {
    month: "short",
    day: "numeric",
    year: "numeric",
  }).format(parsed);
}

function refreshIcons() {
  if (window.lucide && typeof window.lucide.createIcons === "function") {
    window.lucide.createIcons();
  }
}

function taskPath() {
  if (state.query) {
    return `/api/tasks/search?q=${encodeURIComponent(state.query)}`;
  }
  if (state.view === "completed" || state.view === "pending") {
    return `/api/tasks?status=${encodeURIComponent(state.view)}`;
  }
  return "/api/tasks";
}

async function api(path, options = {}) {
  const config = {
    method: options.method || "GET",
    headers: {},
  };
  if (options.body !== undefined) {
    config.body = options.body;
    config.headers["Content-Type"] = "application/json";
  }

  const response = await fetch(path, config);
  const contentType = response.headers.get("content-type") || "";
  let payload = null;

  if (contentType.includes("application/json")) {
    payload = await response.json();
  } else {
    const text = await response.text();
    payload = text ? { error: text } : null;
  }

  if (!response.ok) {
    throw new Error(payload && payload.error ? payload.error : `Request failed with status ${response.status}.`);
  }

  return payload;
}

function showToast(message, type = "info") {
  const iconMap = {
    success: "check-circle",
    error: "x-circle",
    warning: "alert-triangle",
    info: "info",
  };
  const toast = document.createElement("div");
  toast.className = `toast toast-${type}`;
  toast.innerHTML = `
    <i data-lucide="${iconMap[type] || "info"}"></i>
    <span></span>
    <button type="button" class="toast-close" aria-label="Dismiss notification">
      <i data-lucide="x"></i>
    </button>
  `;
  toast.querySelector("span").textContent = message;

  let removed = false;
  const remove = () => {
    if (removed) return;
    removed = true;
    toast.style.opacity = "0";
    toast.style.transform = "translateX(18px)";
    toast.style.transition = "opacity 0.18s ease, transform 0.18s ease";
    window.setTimeout(() => toast.remove(), 190);
  };

  toast.querySelector(".toast-close").addEventListener("click", remove);
  els.toastContainer.append(toast);
  refreshIcons();
  window.setTimeout(remove, 4200);
}

function openModal(modal) {
  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
  document.body.classList.add("modal-open");
  refreshIcons();
}

function closeModal(modal) {
  modal.classList.remove("open");
  modal.setAttribute("aria-hidden", "true");
  if (!document.querySelector(".modal.open")) {
    document.body.classList.remove("modal-open");
  }
}

function confirmDialog({ title, message, confirmLabel = "Confirm", cancelLabel = "Cancel", tone = "danger", icon = "alert-triangle" }) {
  return new Promise((resolve) => {
    confirmResolve = resolve;
    els.confirmTitle.textContent = title || "Are you sure?";
    els.confirmMessage.textContent = message || "";
    els.confirmOk.textContent = confirmLabel;
    els.confirmCancel.textContent = cancelLabel;
    els.confirmOk.className = tone === "warning" ? "btn btn-primary" : "btn btn-danger";
    els.confirmIcon.classList.toggle("warning", tone === "warning");
    els.confirmIcon.innerHTML = `<i data-lucide="${icon}"></i>`;
    openModal(els.confirmModal);
  });
}

function settleConfirm(value) {
  if (!confirmResolve) return;
  const resolve = confirmResolve;
  confirmResolve = null;
  closeModal(els.confirmModal);
  resolve(value);
}

function showEmptyState(title, text, showAddButton) {
  els.taskList.innerHTML = "";
  els.emptyState.classList.remove("hidden");
  els.emptyTitle.textContent = title;
  els.emptyText.textContent = text;
  els.emptyAddBtn.classList.toggle("hidden", !showAddButton);
  refreshIcons();
}

function renderStats() {
  els.statTotal.textContent = String(state.stats.total ?? 0);
  els.statCompleted.textContent = String(state.stats.completed ?? 0);
  els.statPending.textContent = String(state.stats.pending ?? 0);
  els.navCompleted.textContent = String(state.stats.completed ?? 0);
  els.navPending.textContent = String(state.stats.pending ?? 0);
}

function setActiveNav() {
  $$(".nav-item[data-view]").forEach((item) => {
    item.classList.toggle("active", item.dataset.view === state.view);
  });
}

function updateListHeading() {
  const count = state.tasks.length;
  const taskWord = count === 1 ? "task" : "tasks";
  els.taskCountPill.textContent = `${count} ${taskWord}`;

  if (state.query) {
    els.listTitle.textContent = "Search Results";
    els.listSubtitle.textContent = `Title matches for "${state.query}" reported by the backend.`;
    return;
  }

  if (state.view === "completed") {
    els.listTitle.textContent = "Completed Tasks";
    els.listSubtitle.textContent = "Tasks marked completed in the MiniTask backend.";
    return;
  }

  if (state.view === "pending") {
    els.listTitle.textContent = "Pending Tasks";
    els.listSubtitle.textContent = "Tasks still waiting to be completed.";
    return;
  }

  els.listTitle.textContent = "All Tasks";
  els.listSubtitle.textContent = "Tasks loaded from the existing MiniTask backend.";
}

function taskRowTemplate(task) {
  const statusValue = String(task.status || "pending");
  const completed = statusValue === "completed";
  const statusKey = completed ? "completed" : statusValue === "pending" ? "pending" : "other";
  const priorityValue = String(task.priority || "medium");
  const priorityKey = ["low", "medium", "high"].includes(priorityValue) ? priorityValue : "medium";
  const blankTitle = isBlankTitle(task.title);
  const description = shortText(task.description) || "No description";
  const dueText = task.due_date ? formatDate(task.due_date) : "No due date";

  return `
    <article class="task-row ${completed ? "is-completed" : ""}" data-task-id="${escapeHtml(task.id)}">
      <button
        type="button"
        class="task-toggle ${completed ? "done" : ""}"
        data-action="toggle"
        data-id="${escapeHtml(task.id)}"
        aria-label="${completed ? "Mark task pending" : "Mark task completed"}"
        title="${completed ? "Mark pending" : "Mark completed"}"
      >
        <i data-lucide="${completed ? "check" : "circle"}"></i>
      </button>

      <div class="task-main">
        <div class="task-title-row">
          <h3 class="task-title ${blankTitle ? "is-blank" : ""}">${escapeHtml(displayTitle(task.title))}</h3>
        </div>
        <p class="task-description">${escapeHtml(description)}</p>
        <div class="task-meta">
          <span><i data-lucide="hash"></i>${escapeHtml(task.id)}</span>
          <span><i data-lucide="calendar"></i>${escapeHtml(dueText)}</span>
          <span><i data-lucide="flag"></i>${escapeHtml(capitalize(priorityValue))} priority</span>
        </div>
      </div>

      <div class="task-badges">
        <span class="badge priority-${priorityKey}">${escapeHtml(capitalize(priorityValue))}</span>
        <span class="badge status-${statusKey}">${escapeHtml(capitalize(statusValue))}</span>
      </div>

      <div class="task-actions">
        <button type="button" class="icon-btn" data-action="view" data-id="${escapeHtml(task.id)}" aria-label="View task details" title="View details">
          <i data-lucide="eye"></i>
        </button>
        <button type="button" class="icon-btn" data-action="edit" data-id="${escapeHtml(task.id)}" aria-label="Edit task" title="Edit">
          <i data-lucide="pencil"></i>
        </button>
        <button type="button" class="icon-btn danger" data-action="delete" data-id="${escapeHtml(task.id)}" aria-label="Delete task" title="Delete">
          <i data-lucide="trash-2"></i>
        </button>
      </div>
    </article>
  `;
}

function renderTasks() {
  if (!state.tasks.length) {
    if (state.query) {
      showEmptyState(
        "No matching tasks",
        `No tasks match "${state.query}". Search uses the backend's title matching.`,
        false
      );
    } else if (state.view === "completed") {
      showEmptyState("No completed tasks", "Tasks you mark completed will appear here.", false);
    } else if (state.view === "pending") {
      showEmptyState("No pending tasks", "Everything is completed. Enjoy the clear list.", false);
    } else {
      showEmptyState(
        "No tasks yet",
        "Create your first task to start tracking work in MiniTask.",
        true
      );
    }
    return;
  }

  els.emptyState.classList.add("hidden");
  els.taskList.innerHTML = state.tasks.map(taskRowTemplate).join("");
  refreshIcons();
}

async function refreshDashboard({ quiet = false } = {}) {
  const token = ++state.refreshToken;
  if (!quiet) {
    els.emptyState.classList.add("hidden");
    els.taskList.innerHTML = `
      <div class="loading-state">
        <span class="spinner"></span>
        Loading tasks...
      </div>
    `;
  }

  try {
    const [stats, taskPayload] = await Promise.all([
      api("/api/tasks/stats"),
      api(taskPath()),
    ]);

    if (token !== state.refreshToken) return;

    state.stats = stats || { total: 0, completed: 0, pending: 0 };
    state.tasks = Array.isArray(taskPayload && taskPayload.tasks) ? taskPayload.tasks : [];

    renderStats();
    setActiveNav();
    updateListHeading();
    renderTasks();
  } catch (error) {
    if (token !== state.refreshToken) return;
    showEmptyState("Could not load tasks", error.message, false);
    showToast(error.message, "error");
  }
}

function openSidebar() {
  els.appShell.classList.add("sidebar-open");
}

function closeSidebar() {
  els.appShell.classList.remove("sidebar-open");
}

function populateSelect(select, value, fallback) {
  select.querySelectorAll("option[data-dynamic]").forEach((option) => option.remove());
  const chosen = value || fallback;
  const exists = Array.from(select.options).some((option) => option.value === chosen);
  if (!exists) {
    const option = document.createElement("option");
    option.value = chosen;
    option.textContent = capitalize(chosen) || "Unknown";
    option.dataset.dynamic = "true";
    select.append(option);
  }
  select.value = chosen;
}

function updateTitleWarning() {
  els.titleWarning.classList.toggle("hidden", !isBlankTitle(els.taskTitle.value));
}

function openTaskModal(task = null) {
  state.editingTask = task;
  state.editingOriginalDue = task ? task.due_date : null;

  els.taskForm.reset();
  els.taskId.value = task ? String(task.id) : "";
  els.taskTitle.value = task ? task.title : "";
  els.taskDescription.value = task ? task.description : "";
  populateSelect(els.taskStatus, task ? task.status : "pending", "pending");
  populateSelect(els.taskPriority, task ? task.priority : "medium", "medium");

  const dueValue =
    task && task.due_date && /^\d{4}-\d{2}-\d{2}$/.test(String(task.due_date))
      ? String(task.due_date)
      : "";
  els.taskDueDate.value = dueValue;

  els.taskModalTitle.textContent = task ? "Edit Task" : "Add Task";
  els.taskSubmitBtn.textContent = task ? "Save Changes" : "Add Task";
  els.titleWarning.classList.add("hidden");

  if (task && task.due_date && !dueValue) {
    els.dueDateHint.textContent = `Existing due date "${task.due_date}" is not in date-picker format. Leaving this blank keeps it unchanged.`;
  } else if (task) {
    els.dueDateHint.textContent =
      "Leaving this blank keeps the current due date because the backend cannot clear it.";
  } else {
    els.dueDateHint.textContent =
      "Due date is optional. The date picker sends YYYY-MM-DD to the backend.";
  }

  openModal(els.taskModal);
  window.setTimeout(() => els.taskTitle.focus(), 60);
}

function closeTaskModal() {
  closeModal(els.taskModal);
}

function openDetailsModal(task) {
  const statusValue = String(task.status || "pending");
  const priorityValue = String(task.priority || "medium");

  els.detailsTitle.textContent = displayTitle(task.title);
  els.detailsBody.innerHTML = `
    <div class="detail-grid">
      <div class="detail-item">
        <span>Task ID</span>
        <strong>#${escapeHtml(task.id)}</strong>
      </div>
      <div class="detail-item">
        <span>Status</span>
        <strong>${escapeHtml(capitalize(statusValue))}</strong>
      </div>
      <div class="detail-item">
        <span>Priority</span>
        <strong>${escapeHtml(capitalize(priorityValue))}</strong>
      </div>
      <div class="detail-item">
        <span>Due date</span>
        <strong>${escapeHtml(task.due_date ? formatDate(task.due_date) : "No due date")}</strong>
      </div>
      <div class="detail-item">
        <span>Created</span>
        <strong>${escapeHtml(task.creation_date ? formatDate(task.creation_date, "Unknown") : "Unknown")}</strong>
      </div>
      <div class="detail-item">
        <span>Title</span>
        <strong>${escapeHtml(displayTitle(task.title))}</strong>
      </div>
    </div>
    <div class="detail-description">
      <span>Description</span>
      <p>${task.description ? escapeHtml(task.description) : "No description."}</p>
    </div>
  `;
  openModal(els.detailsModal);
}

async function toggleTaskStatus(task) {
  const endpoint = String(task.status) === "completed" ? "pending" : "complete";
  try {
    await api(`/api/tasks/${task.id}/${endpoint}`, { method: "POST" });
    showToast(
      endpoint === "complete"
        ? `Task #${task.id} marked completed.`
        : `Task #${task.id} marked pending.`,
      "success"
    );
    await refreshDashboard();
  } catch (error) {
    showToast(error.message, "error");
  }
}

async function deleteTask(task) {
  const confirmed = await confirmDialog({
    title: "Delete task?",
    message: `Delete "${displayTitle(task.title)}" (#${task.id})? This action cannot be undone.`,
    confirmLabel: "Delete task",
    cancelLabel: "Cancel",
    tone: "danger",
    icon: "trash-2",
  });

  if (!confirmed) return;

  try {
    await api(`/api/tasks/${task.id}`, { method: "DELETE" });
    showToast(`Task #${task.id} deleted.`, "success");
    await refreshDashboard();
  } catch (error) {
    showToast(error.message, "error");
  }
}

function applySearch() {
  state.query = els.searchInput.value.trim();
  els.searchClear.classList.toggle("hidden", !state.query);
  refreshDashboard();
}

async function handleTaskSubmit(event) {
  event.preventDefault();

  const taskId = els.taskId.value ? Number(els.taskId.value) : null;
  const title = els.taskTitle.value;
  const blankTitle = isBlankTitle(title);

  if (blankTitle) {
    const confirmed = await confirmDialog({
      title: "Blank title",
      message:
        "The title is empty or contains only spaces. The existing MiniTask backend accepts this because of an intentional maintenance bug. Continue and preserve that behavior?",
      confirmLabel: taskId ? "Save anyway" : "Add anyway",
      cancelLabel: "Go back",
      tone: "warning",
      icon: "alert-triangle",
    });
    if (!confirmed) return;
  }

  const payload = {
    title,
    description: els.taskDescription.value,
    status: els.taskStatus.value || "pending",
    priority: els.taskPriority.value || "medium",
  };

  const dueValue = els.taskDueDate.value.trim();
  if (dueValue) {
    payload.due_date = dueValue;
  } else if (!taskId) {
    payload.due_date = null;
  }

  const previousLabel = els.taskSubmitBtn.textContent;
  els.taskSubmitBtn.disabled = true;
  els.taskSubmitBtn.textContent = "Saving...";

  try {
    if (taskId) {
      await api(`/api/tasks/${taskId}`, {
        method: "PUT",
        body: JSON.stringify(payload),
      });
      const keptDueDate = state.editingOriginalDue && !dueValue;
      closeTaskModal();
      showToast(
        keptDueDate
          ? `Task #${taskId} updated. The due date was kept because the backend cannot clear it.`
          : `Task #${taskId} updated.`,
        keptDueDate ? "warning" : "success"
      );
    } else {
      const result = await api("/api/tasks", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      closeTaskModal();
      const newId = result && result.task ? result.task.id : "new";
      showToast(
        blankTitle
          ? `Task #${newId} added. Blank title accepted by the backend (intentional bug).`
          : `Task #${newId} added.`,
        blankTitle ? "warning" : "success"
      );
    }

    await refreshDashboard();
  } catch (error) {
    showToast(error.message, "error");
  } finally {
    els.taskSubmitBtn.disabled = false;
    els.taskSubmitBtn.textContent = previousLabel;
  }
}

function bindEvents() {
  els.menuBtn.addEventListener("click", openSidebar);
  els.sidebarOverlay.addEventListener("click", closeSidebar);

  $$(".nav-item[data-view]").forEach((item) => {
    item.addEventListener("click", () => {
      state.view = item.dataset.view;
      state.query = "";
      els.searchInput.value = "";
      els.searchClear.classList.add("hidden");
      closeSidebar();
      refreshDashboard();
    });
  });

  [els.addTaskBtn, els.sidebarAddBtn, els.emptyAddBtn].forEach((button) => {
    button.addEventListener("click", () => openTaskModal());
  });

  els.searchForm.addEventListener("submit", (event) => {
    event.preventDefault();
    window.clearTimeout(state.searchTimer);
    applySearch();
  });

  els.searchInput.addEventListener("input", () => {
    els.searchClear.classList.toggle("hidden", !els.searchInput.value.trim());
    window.clearTimeout(state.searchTimer);
    state.searchTimer = window.setTimeout(applySearch, 320);
  });

  els.searchClear.addEventListener("click", () => {
    window.clearTimeout(state.searchTimer);
    els.searchInput.value = "";
    state.query = "";
    els.searchClear.classList.add("hidden");
    refreshDashboard();
    els.searchInput.focus();
  });

  els.taskList.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-action]");
    if (!button) return;

    const taskId = Number(button.dataset.id);
    const task = state.tasks.find((item) => Number(item.id) === taskId);
    if (!task) return;

    if (button.dataset.action === "toggle") {
      toggleTaskStatus(task);
    } else if (button.dataset.action === "view") {
      openDetailsModal(task);
    } else if (button.dataset.action === "edit") {
      openTaskModal(task);
    } else if (button.dataset.action === "delete") {
      deleteTask(task);
    }
  });

  els.taskForm.addEventListener("submit", handleTaskSubmit);
  els.taskTitle.addEventListener("input", updateTitleWarning);

  $$("[data-close-modal]").forEach((element) => {
    element.addEventListener("click", () => {
      const modal = element.closest(".modal");
      if (modal) closeModal(modal);
    });
  });

  els.confirmOk.addEventListener("click", () => settleConfirm(true));
  els.confirmCancel.addEventListener("click", () => settleConfirm(false));
  $$("[data-confirm-cancel]").forEach((element) => {
    element.addEventListener("click", () => settleConfirm(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (els.confirmModal.classList.contains("open")) {
      settleConfirm(false);
      return;
    }
    const openModalElement = document.querySelector(".modal.open");
    if (openModalElement) closeModal(openModalElement);
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 900) closeSidebar();
  });
}

function init() {
  els.appShell = $("#app-shell");
  els.sidebarOverlay = $("#sidebar-overlay");
  els.menuBtn = $("#menu-btn");
  els.addTaskBtn = $("#add-task-btn");
  els.sidebarAddBtn = $("#sidebar-add-btn");
  els.emptyAddBtn = $("#empty-add-btn");
  els.searchForm = $("#search-form");
  els.searchInput = $("#search-input");
  els.searchClear = $("#search-clear");
  els.statTotal = $("#stat-total");
  els.statCompleted = $("#stat-completed");
  els.statPending = $("#stat-pending");
  els.navCompleted = $("#nav-completed");
  els.navPending = $("#nav-pending");
  els.listTitle = $("#list-title");
  els.listSubtitle = $("#list-subtitle");
  els.taskCountPill = $("#task-count-pill");
  els.taskList = $("#task-list");
  els.emptyState = $("#empty-state");
  els.emptyTitle = $("#empty-title");
  els.emptyText = $("#empty-text");
  els.toastContainer = $("#toast-container");

  els.taskModal = $("#task-modal");
  els.taskModalTitle = $("#task-modal-title");
  els.taskForm = $("#task-form");
  els.taskId = $("#task-id");
  els.taskTitle = $("#task-title");
  els.taskDescription = $("#task-description");
  els.taskStatus = $("#task-status");
  els.taskPriority = $("#task-priority");
  els.taskDueDate = $("#task-due-date");
  els.taskSubmitBtn = $("#task-submit-btn");
  els.titleWarning = $("#title-warning");
  els.dueDateHint = $("#due-date-hint");

  els.detailsModal = $("#details-modal");
  els.detailsTitle = $("#details-title");
  els.detailsBody = $("#details-body");

  els.confirmModal = $("#confirm-modal");
  els.confirmTitle = $("#confirm-title");
  els.confirmMessage = $("#confirm-message");
  els.confirmIcon = $("#confirm-icon");
  els.confirmOk = $("#confirm-ok");
  els.confirmCancel = $("#confirm-cancel");

  bindEvents();
  refreshIcons();
  refreshDashboard();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", init);
} else {
  init();
}
