const form = document.getElementById("chat-form");
const promptInput = document.getElementById("prompt");
const messages = document.getElementById("messages");
const citationsList = document.getElementById("citations");
const scenarioBar = document.getElementById("scenario-bar");

const scenarios = [
  {
    label: "Repeat yesterday's purchase",
    prompt: "I need to repeat yesterday’s approved purchase. Please place the same items for the same cost center."
  },
  {
    label: "Check approval status",
    prompt: "Where is my approval in the queue?"
  },
  {
    label: "Order in ServiceNow",
    prompt: "We use ServiceNow. Can we order there and track status without leaving?"
  },
  {
    label: "Help me choose",
    prompt: "I need a compliant option for new laptops. What should I pick?"
  },
  {
    label: "Punchout flow",
    prompt: "Explain the punchout flow and what EDI documents are exchanged."
  },
  {
    label: "Pay invoice as guest",
    prompt: "How do I pay an invoice as a guest?"
  }
];

const addMessage = (text, role) => {
  const div = document.createElement("div");
  div.className = `message ${role}`;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
};

const renderCitations = (citations) => {
  citationsList.innerHTML = "";
  citations.forEach((citation) => {
    const li = document.createElement("li");
    li.textContent = `[${citation.id}] ${citation.ref}`;
    citationsList.appendChild(li);
  });
};

const fetchResponse = async (prompt) => {
  const response = await fetch("http://127.0.0.1:8000/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt })
  });
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || "Request failed");
  }
  return response.json();
};

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const prompt = promptInput.value.trim();
  if (!prompt) return;
  addMessage(prompt, "user");
  try {
    const result = await fetchResponse(prompt);
    addMessage(result.response, "assistant");
    renderCitations(result.citations || []);
  } catch (error) {
    addMessage(`Error: ${error.message}`, "assistant");
    renderCitations([]);
  }
  promptInput.value = "";
});

const renderScenarios = () => {
  scenarios.forEach((scenario) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "scenario-chip";
    button.textContent = scenario.label;
    button.addEventListener("click", () => {
      promptInput.value = scenario.prompt;
      promptInput.focus();
    });
    scenarioBar.appendChild(button);
  });
};

renderScenarios();
